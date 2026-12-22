#!/usr/bin/env python3
"""技能飞轮：从一个真实失误开始，修一处，盲测，按事先写好的规则采用或撤回，再把题目留作回归。

协议见 flywheel/README.md。本脚本只做确定性的部分（排队、冻结版本、匿名打包、判定、归档），需要模型的部分由
scripts/workflows/team-improve.js 完成。一轮的状态全部来自磁盘上的文件：会话中断或被压缩后，再跑一次 step 就能接上。

用法（从仓库根运行；Windows 用 python -X utf8）:
    python3 scripts/flywheel.py status                    # 队列、回归题、容量、已安装副本的总览
    python3 scripts/flywheel.py next [-n 5]               # 下一步修什么，以及走哪条流水线
    python3 scripts/flywheel.py start <问题编号> --dir <轮次目录> [--base <提交>]
    python3 scripts/flywheel.py step <轮次目录>            # 现在该做什么；需要跑工作流时把参数写进 args.json
    python3 scripts/flywheel.py candidate <轮次目录> --commit <提交> [--declared <申报.json>]
    python3 scripts/flywheel.py close <轮次目录> [--note <一句话>]   # 归档到 scripts/answer_eval/runs/，更新队列和题库
    python3 scripts/flywheel.py scan [skill ...] [-n 7]      # 没有新信号时：查哪几个 skill 的话和自己的出处矛盾
    python3 scripts/flywheel.py scan --collect <目录>        # 把核实过的矛盾写进队列
    python3 scripts/flywheel.py usage [--projects] [--save]   # 扫本机会话：哪些 skill 被用过，多少求解器会话没用

轮次目录放在仓库之外（默认 ~/.optimization-researchers/rounds/ 下），封存题和作答时的映射表都在里面，修订者只能打开其中的 dev/。
判定用的数值（RULE）在开始之前写进 round.json。本脚本在一轮中途改过时，step 会说明并记进 round.json。

退出码：0 正常；1 判定为不能采用或检查没过；2 用法或文件有问题。
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import hashlib
import io
import itertools
import json
import math
from pathlib import Path
import random
import re
import secrets
import subprocess
import sys
import tarfile

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
QUEUE = REPO / "flywheel" / "queue.json"
CASES = REPO / "flywheel" / "cases.json"
SCANNED = REPO / "flywheel" / "scanned.json"
RUNS = REPO / "scripts" / "answer_eval" / "runs"
PRIVATE = Path.home() / ".optimization-researchers"
LOCAL_USER = re.compile(r"[\\/]" + re.escape(Path.home().name) + r"(?![\w-])|[A-Za-z]:[\\/]+Users")     # 本机路径，不许进公开仓库
SEALED = {"holdout.md", "fidelity.md", "10-claim-audit.md"}
SHARE = 135_000     # 自查时一位读者能逐句对完的正文，按字符数。更长的 skill 分给几位

KINDS = {   # 问题类型: (说明, 走哪条流水线)
    "harm": ("带 skill 反而答错，或不如不带", "start → step（盲测一轮）"),
    "gap": ("资料里有，回答里没用上", "start → step（盲测一轮）"),
    "wrong": ("正文自相矛盾，或和自己引的出处不符", "start → step（对着出处修一处，独立复核，不盲测）"),
    "evidence": ("缺出处，要先读文献", "成员有论文卡片：scripts/workflows/team-increment.js；没有：手册的 T3；语料：DISTILL.md。过出处闸门即可保留"),
    "routing": ("该用的 skill 没被选中，或装的版本旧", "改完跑 check_triggers.py，再用新会话试"),
    "capacity": ("写满了，或读不全", "成员跑 scripts/skill_layout.py ensure；圆桌要人来分配"),
    "test": ("题目或评测本身有问题", "改题后先用旧版筛一遍"),
    "kit": ("流程或脚本", "改完跑 PYTHONUTF8=1 bash scripts/workflows/selftest.sh"),
}
STATES = ("open", "adopted", "parked", "done")

# 每道目标题先答 1 份：旧版那份在修订之前就答，对了四分之三以上就说明题太容易，换一次题，还是这样就不动手修。之后每版每题各再答 2 份。
# 阈值按 4 题 12 份写，题数不同时按比例折算。
BATCH = 9       # 每次最多起这么多个作答会话：中断时损失小，下一次 step 接着列剩下的
PHASES = ("screen", "probe", "first", "second", "recheck")
RULE = {
    "screen_replies": 3, "screen_fail": 2,          # 失误要在 3 份新回答里至少重现 2 次；修好的版本在原题上不能还是这样
    "second_replies": 2, "guard_replies": 2, "recheck_replies": 2,
    "easy_old": 3 / 4,                              # 旧版首份回答对了这么多，这组题就太容易
    "stop_new": 1 / 4,                              # 候选首份回答最多只对这么多就停
    "adopt_new": 10 / 12, "adopt_lead": 4 / 12, "saturated_old": 9 / 12, "reject_lead": 2 / 12,
    "veto_margin": 2,                               # 经确认的新错误比旧版多到这么多份才否决：各十几份回答，差一份是偶然
    "park_after": 2,                                # 同一条问题失败这么多次就搁置
    "guard_questions": 4,                           # 回归题每圈抽这么多道：题库越来越大，每圈的花费不能跟着涨
}


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def git(*args: str) -> bytes:
    done = subprocess.run(["git", *args], cwd=REPO, capture_output=True)
    if done.returncode:
        raise ValueError(done.stderr.decode("utf-8", "replace").strip() or f"git {args[0]} 失败")
    return done.stdout


def commit_id(name: str) -> str:
    return git("rev-parse", "--short=10", f"{name}^{{commit}}").decode().strip()


# ---------------------------------------------------------------- 队列与题库

def load_queue() -> list[dict]:
    queue = read_json(QUEUE)
    seen = set()
    for item in queue:
        missing = [k for k in ("id", "skill", "kind", "title", "evidence", "next", "state", "impact", "reach", "cost") if k not in item]
        if missing or item["id"] in seen or item["kind"] not in KINDS or item["state"] not in STATES:
            raise ValueError(f"queue.json 里 {item.get('id')} 有问题：缺 {missing}，或编号重复、kind / state 不认识")
        if not all(item[k] in (1, 2, 3) for k in ("impact", "reach", "cost")):
            raise ValueError(f"queue.json 里 {item['id']}：impact、reach、cost 只能是 1、2、3")
        seen.add(item["id"])
    return queue


def load_cases() -> dict[str, dict]:
    sets = {entry["id"]: entry for entry in read_json(CASES)}
    for entry in sets.values():
        if entry["role"] not in ("dev", "target", "guard"):
            raise ValueError(f"cases.json 里 {entry['id']} 的 role 应为 dev、target 或 guard")
    return sets


def set_questions(entry: dict) -> list[dict]:
    """一组题：每题有 prompt 和逐条判据。答题者只看 prompt。"""
    wanted = entry.get("questions")
    found = {q["id"]: q for q in read_json(REPO / entry["path"])}
    chosen = [found[i] for i in wanted] if wanted else list(found.values())
    for question in chosen:
        if not question.get("criteria"):
            raise ValueError(f"{entry['path']} 的 {question['id']} 没有 criteria，不能用于判定")
    return chosen


def priority(item: dict) -> float:
    return item["impact"] * item["reach"] / item["cost"] * (2 if item["kind"] == "harm" else 1)


def ranked(queue: list[dict]) -> list[dict]:
    live = [item for item in queue if item["state"] == "open"]
    return sorted(live, key=lambda i: (bool(i.get("needs_user")), -priority(i), i["id"]))


def skill_folder(name: str) -> Path | None:
    found = [*REPO.glob(f"product/*/{name}/SKILL.md"), *REPO.glob(f"teams/{name}/SKILL.md")]
    return found[0].parent if len(found) == 1 else None


def show(items: list[dict]) -> None:
    for item in items:
        tried = f"，试过 {len(item['history'])} 次" if item.get("history") else ""
        user = " · 等你定" if item.get("needs_user") else ""
        print(f"{item['id']}  [{item['kind']}] {item['skill']}：{item['title']}（分数 {priority(item):.1f}{tried}{user}）")
        print(f"      下一步：{item['next']}")
        blind = item["kind"] in ("harm", "gap")
        route = "先备开发题，见 flywheel/README.md「加一道开发题」" if blind and not item.get("cases") else KINDS[item["kind"]][1]
        print(f"      流水线：{item.get('route', route)}")


def installed_drift(home: Path | None = None) -> tuple[list[str], list[str]]:
    """(没装的, 装了但不是现在这一版的)。安装会改写跨队链接，所以和 skills.py 装出来的样子比，不和仓库原文比。"""
    import skills
    home, everyone = home or Path.home() / ".claude" / "skills", skills.catalog(REPO)
    return sorted(everyone.keys() - set(skills.installed(everyone, home))), skills.outdated(REPO, everyone, home)


def status() -> int:
    from skill_layout import MAX_WORDS
    from answer_standard import budget_words
    queue, cases = load_queue(), load_cases()
    names = {"open": "待办", "adopted": "已采用", "parked": "搁置", "done": "已完成"}
    print("队列 · " + "，".join(f"{names[state]} {n}" for state, n in Counter(i["state"] for i in queue).items()))
    show(ranked(queue)[:5])
    skills_by_class = defaultdict(set)
    for item in queue:
        if item.get("class"):
            skills_by_class[item["class"]].add(item["skill"])
    shared = {c: s for c, s in skills_by_class.items() if len(s) > 1}
    if shared:
        print("\n同一类失误出现在多个 skill：改共用的来源，不要逐个改")
        for name, skills in shared.items():
            print(f"  {name}：{', '.join(sorted(skills))}")
    covered = {entry["skill"] for entry in cases.values()}
    everyone = {p.parent.name for p in REPO.glob("product/*/*/SKILL.md")} | {p.parent.name for p in REPO.glob("teams/*/SKILL.md")}
    print(f"\n题库 · {len(cases)} 组 {sum(len(set_questions(e)) for e in cases.values())} 题，"
          f"覆盖 {len(covered & everyone)}/{len(everyone)} 个 skill")
    done = read_json(SCANNED) if SCANNED.exists() else {}
    partly = sum(bool(done[n].get("unread")) for n in everyone & done.keys())
    print(f"自查 · {len(everyone & done.keys())}/{len(everyone)} 个 skill 和自己的出处对过" + (f"，其中 {partly} 个还有没对到的条目" if partly else ""))
    tight = []
    for path in REPO.glob("product/*/*/SKILL.md"):
        text = path.read_text(encoding="utf-8")
        if re.search(r"^type: research-craft", text, re.M):
            tight.append((MAX_WORDS - budget_words(text), path.parent.name))
    near = [f"{name}（剩 {room}）" for room, name in sorted(tight) if room < 800]
    print(f"容量 · 核心剩余不足 800 词的成员：{'、'.join(near) or '无'}。改之前先跑 skill_layout.py ensure")
    absent, behind = installed_drift()
    print(f"本机 · ~/.claude/skills 没装 {len(absent)} 个，不是最新 {len(behind)} 个"
          + ("；采用的改动装了才起作用：python3 scripts/skills.py --install all" if absent or behind else ""))
    return 0


# ---------------------------------------------------------------- 一轮

def export(folder: Path, commit: str, out: Path) -> None:
    """按提交导出一个 skill 文件夹，去掉封存件和私有材料。"""
    relative = folder.relative_to(REPO).as_posix()
    archive = tarfile.open(fileobj=io.BytesIO(git("archive", "--format=tar", commit, relative)))
    for member in filter(tarfile.TarInfo.isfile, archive.getmembers()):
        path = Path(member.name).relative_to(relative)
        if path.name.lower() not in SEALED and not {"private", "txt"} & set(path.parts):
            target = out / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.extractfile(member).read())


def tree(commit: str, folder: str) -> str:
    return git("rev-parse", f"{commit}:{folder}").decode().strip()


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def start(issue_id: str, folder: Path | None, base: str, options: dict) -> int:
    queue = load_queue()
    issue = next((i for i in queue if i["id"] == issue_id), None)
    if issue is None or issue["kind"] not in ("harm", "gap", "wrong"):
        raise ValueError(f"{issue_id} 不在队列里，或这一类不走 start（harm、gap、wrong 才走）")
    if issue["state"] != "open":
        raise ValueError(f"{issue_id} 的状态是 {issue['state']}。要重做，先在 queue.json 里改回 open")
    skill = skill_folder(issue["skill"])
    if skill is None:
        raise ValueError(f"{issue['skill']} 不是单个 skill。改共用来源时，把 skill 换成一个有代表性的，见 flywheel/README.md「局限」")
    today = dt.date.today().isoformat()
    folder = (folder or PRIVATE / "rounds" / f"{today}-{issue_id.lower()}").resolve()
    if folder.is_relative_to(REPO):
        raise ValueError("轮次目录要放在仓库之外：里面有封存题和匿名映射")
    if folder.exists() and any(folder.iterdir()):
        raise ValueError(f"目录不是空的：{folder}（要接着跑就用 step）")
    cases, salt = load_cases(), secrets.token_hex(8)
    # 这个 skill 用过的题都是回归题的来源，不用在队列里逐个登记。轮流从每一组里抽，抽够为止。
    names = dict.fromkeys([*issue.get("cases", []), *(n for n, c in cases.items() if c["role"] == "guard" and c["skill"] == issue["skill"])])
    chosen = [q | {"role": cases[n]["role"], "set": n} for n in names for q in set_questions(cases[n])]
    asked = {q["prompt"] for q in chosen if q["role"] != "guard"}
    pool = defaultdict(list)
    for q in chosen:
        if q["role"] == "guard" and q["prompt"] not in asked:
            asked.add(q["prompt"])
            pool[q["set"]].append(q)
    for group in pool.values():
        random.Random(f"{salt}-guards").shuffle(group)
    guards = [q for turn in itertools.zip_longest(*pool.values()) for q in turn if q]
    chosen = [q for q in chosen if q["role"] != "guard"] + guards[:RULE["guard_questions"]]
    together = [issue]
    if issue["kind"] == "wrong":        # 对错由出处定，不用考回答。同一个 skill 的这类错各有各的出处，一起修
        chosen = []
        together += [i for i in queue if i["kind"] == "wrong" and i["skill"] == issue["skill"] and i["state"] == "open" and i is not issue]
    elif not any(q["role"] == "dev" for q in chosen):
        raise ValueError(f"{issue_id} 还没有开发题。先按 flywheel/README.md「加一道开发题」把暴露失误的原题写进题库，并列进这条问题的 cases")
    repeated = {i for i, n in Counter(q["id"] for q in chosen).items() if n > 1}
    questions = [q | {"id": f"{q['set']}.{q['id']}" if q["id"] in repeated else q["id"]} for q in chosen]
    base = commit_id(base)
    write_json(folder / "round.json", {
        "id": folder.name, "issue": issue_id, "issues": [i["id"] for i in together], "skill": issue["skill"], "folder": skill.relative_to(REPO).as_posix(),
        "fault": issue["title"] if issue["kind"] != "wrong" else
                 f"{len(together)} statement(s) that their own sources contradict, listed under evidence in the brief: {', '.join(i['id'] for i in together)}",
        "kind": issue["kind"], "evidence": [{"id": i["id"], "title": i["title"], "places": i["evidence"], "fix": i["next"]} for i in together]
                                           if issue["kind"] == "wrong" else issue["evidence"],
        "started": today, "base": base, "candidate": None, "salt": salt, "rule": RULE,
        "options": options, "tools": [[today, file_hash(Path(__file__))]], "attempts": issue.get("history", []),
    })
    write_json(folder / "sealed" / "questions.json", questions)
    info = read_json(folder / "round.json") | {"questions_sha256": file_hash(folder / "sealed" / "questions.json")}
    write_json(folder / "round.json", info)
    rnd = Round(folder)
    export(skill, base, rnd.dir / rnd.arm("old"))
    if issue["kind"] == "wrong":
        print(f"已开始 {folder.name}：旧版 {base}，对着出处修 {len(together)} 处（{'、'.join(i['id'] for i in together)}），不出题")
        return step(folder)
    print(f"已开始 {folder.name}：旧版 {base}，{len(questions)} 题，判定数值和题目哈希已写进 round.json"
          + ("" if rnd.given else "。还没有目标题，失误重现之后由独立出题者来写")
          + (f"。回归题抽 {len(rnd.role('guard'))} 道，共有 {len(guards)} 道" if guards else "。这个 skill 还没有回归题，这一轮查不出别处退步"))
    return step(folder)


class Disputed(Exception):
    """两位评审不一致，或者有一位指出了错误：都要第三位来定。"""


class Unusable(Exception):
    """评审文件缺了或写坏了。judges 是要重评的编号。"""

    def __init__(self, judges: list[int], why: str):
        super().__init__(why)
        self.judges = judges


class Round:
    def __init__(self, folder: Path):
        self.dir = folder.resolve()
        self.info = read_json(self.dir / "round.json")
        self.rule = self.info["rule"]
        if file_hash(self.dir / "sealed" / "questions.json") != self.info["questions_sha256"]:
            raise ValueError("封存题在开始之后被改过。题目要改就重新开一轮")
        self.questions = {q["id"]: q for q in read_json(self.dir / "sealed" / "questions.json")}
        self.given = self.role("target")             # 开始时就有的目标题
        if self.info.get("replaced"):                # 旧版全对，换过一次：原来那组这一轮不再用
            self.questions |= {i: self.questions[i] | {"role": "spent"} for i in self.given}
        self.late = not self.role("target")          # 目标题是这一轮里现出的
        written = self.dir / "sealed" / "targets.json"
        if self.late and written.exists():
            self.adopt_targets(written)

    def save(self) -> None:
        write_json(self.dir / "round.json", self.info)

    def adopt_targets(self, path: Path) -> None:
        """独立出题者写好的目标题：第一次看到时登记哈希，之后不许再变。编号加上轮次名，不会和别的题撞。"""
        new = read_json(path)
        if self.info.get("targets_sha256") is None:
            if self.info["candidate"]:
                raise ValueError("目标题必须在冻结候选之前写好")
            bad = [q.get("id") for q in new if not q.get("id") or not q.get("prompt") or not q.get("criteria")]
            if bad or len(new) < 4 or len({q["id"] for q in new}) != len(new):
                raise ValueError(f"targets.json 要有至少 4 题，每题有唯一编号、prompt 和 criteria（有问题的：{bad}）")
            self.info["targets_sha256"] = file_hash(path)
            self.save()
        elif self.info["targets_sha256"] != file_hash(path):
            raise ValueError("目标题在登记之后被改过。题目要改就重新开一轮")
        for q in new:
            name = f"{self.info['id']}.{q['id']}"
            self.questions[name] = q | {"id": name, "role": "target", "set": None}

    def role(self, role: str) -> list[str]:
        return [i for i, q in self.questions.items() if q["role"] == role]

    def arm(self, arm: str) -> str:
        """版本所在的目录。名字里看不出是哪一版：作答的会话会看到这个路径。"""
        return "skills/" + hashlib.sha256(f"{self.info['salt']}|{arm}".encode()).hexdigest()[:6]

    def jobs(self, phase: str) -> list[dict]:
        """一个阶段要作答的全部任务。编号由盐和内容算出，重跑不变，也看不出属于哪一版。"""
        targets, guards, both = self.role("target"), self.role("guard"), ("old", "new")
        plan = {
            "screen": [(arm, q, r) for q in self.role("dev") for arm in ("old", "none") for r in range(self.rule["screen_replies"])]
                      + [("old", q, 0) for q in self.given],
            "probe": [("old", q, 0) for q in targets] if self.late else [],
            "first": [("new", q, 0) for q in targets],
            "second": [(arm, q, 1 + r) for q in targets for arm in both for r in range(self.rule["second_replies"])]
                      + [(arm, q, r) for q in guards for arm in both for r in range(self.rule["guard_replies"])]
                      + [("new", q, r) for q in self.role("dev") for r in range(self.rule["screen_replies"])],
            "recheck": [(arm, q, self.rule["guard_replies"] + r) for q in self.info.get("recheck", []) for arm in both
                        for r in range(self.rule["recheck_replies"])],
        }[phase]
        return [{"code": hashlib.sha256(f"{self.info['salt']}|{arm}|{q}|{r}".encode()).hexdigest()[:8], "arm": arm, "question": q, "reply": r}
                for arm, q, r in plan]

    def judged(self, phase: str) -> list[dict]:
        """一包里要评的回答。旧版的首份目标题回答在修订之前就评过一次，这里和候选的首份放在一起重评，两版才由同一双眼睛看。"""
        first = [job for p in ("screen", "probe") for job in self.jobs(p) if self.questions[job["question"]]["role"] == "target"]
        return [*(first if phase == "first" else []), *self.jobs(phase)]

    def answer(self, job: dict) -> Path:
        return self.dir / "answers" / f"{job['code']}.md"

    def noticed(self, code: str) -> str:
        """作答会话顺手记下的：skill 里哪几句互相矛盾，或和它自己引的原文不符。"""
        path = self.dir / "noticed" / f"{code}.md"
        return path.read_text(encoding="utf-8", errors="replace").strip() if path.exists() else ""

    def judge_files(self, phase: str) -> list[dict]:
        """两位评审的原始结论。文件缺、写坏或漏条时说明是哪一位，坏文件改名留着。"""
        wanted = {job["code"]: {c["id"] for c in self.questions[job["question"]]["criteria"]} for job in self.judged(phase)}
        sides, again, why = [], [], []
        for judge in (1, 2):
            path = self.dir / "verdicts" / f"{phase}-j{judge}.json"
            if not path.exists():
                again.append(judge)
                continue
            try:
                side = {v["code"]: v for v in read_json(path)["verdicts"]}
                for code, items in wanted.items():
                    marks = {c["id"]: c["pass"] for c in side[code]["criteria"]}
                    if not items <= marks.keys() or not all(isinstance(marks[i], bool) for i in items):
                        raise ValueError(f"{code} 的判据不全，或 pass 不是 true / false")
                    if not all(isinstance(side[code][k], list) for k in ("errors", "false_work")):
                        raise ValueError(f"{code} 缺 errors 或 false_work")
                sides.append(side)
            except (ValueError, KeyError, TypeError) as error:
                n = len(list(path.parent.glob(f"{path.stem}.bad-*"))) + 1
                path.rename(path.with_name(f"{path.stem}.bad-{n}"))
                again.append(judge)
                why.append(f"评审 {judge} 的文件不能用（{error}），已改名留底")
        if again:
            raise Unusable(again, "；".join(why))
        return sides

    def verdicts(self, phase: str) -> dict[str, dict]:
        """两位评审按条合并。意见不同的判据、任何一位指出的错误，都以第三位的裁决为准。"""
        if not self.judged(phase):
            return {}
        sides = self.judge_files(phase)
        rulings = {}
        for path in sorted((self.dir / "verdicts").glob(f"{phase}-adjudicator*.json")):
            rulings |= {(r["code"], r["item"]): bool(r["pass"]) for r in read_json(path)["rulings"]}
        merged, open_items = {}, []
        for job in self.judged(phase):
            code = job["code"]
            views = [side[code] for side in sides]
            marks = [{c["id"]: c["pass"] for c in view["criteria"]} for view in views]
            result, flags = {}, {}
            for item in (c["id"] for c in self.questions[job["question"]]["criteria"]):
                if marks[0][item] == marks[1][item]:
                    result[item] = marks[0][item]
                elif (code, item) in rulings:
                    result[item] = rulings[code, item]
                else:
                    open_items.append((code, item, [next(c for c in view["criteria"] if c["id"] == item) for view in views]))
            for kind, claims in (("errors", [[e for e in view["errors"] if e.get("changes_decision")] for view in views]),
                                 ("false_work", [view["false_work"] for view in views])):
                flags[kind] = any(claims) and not rulings.get((code, kind), False)
                if any(claims) and (code, kind) not in rulings:
                    open_items.append((code, kind, claims))
            merged[code] = {"criteria": result, "flags": flags}
        if open_items:
            write_json(self.dir / "verdicts" / f"{phase}-disputes.json",
                       [{"code": code, "item": item, "views": views} for code, item, views in sorted(open_items, key=lambda x: x[:2])])
            raise Disputed(f"{len(open_items)} 处要第三位来定")
        return merged

    def tally(self, phases: tuple[str, ...], role: str) -> dict[str, dict[str, list[bool]]]:
        """{版本: {题目: [每份回答是否全部判据通过]}}"""
        out = defaultdict(lambda: defaultdict(list))
        for phase in phases:
            merged = self.verdicts(phase)
            for job in self.judged(phase):
                if self.questions[job["question"]]["role"] == role:
                    out[job["arm"]][job["question"]].append(all(merged[job["code"]]["criteria"].values()))
        return out


LOCAL = re.compile(r"(?:[A-Za-z]:[\\/]|/[a-z]/|~/)[^\s\"';|&)]*|\bskills[\\/][^\s\"';|&)]*")
VIEW = {"cd", "cat", "head", "tail", "sed", "grep", "rg", "ls", "find", "wc", "nl", "awk", "sort", "uniq", "cut", "echo", "tr", "xargs", "pwd",
        "get-content", "get-childitem", "select-string"}


def only_looks(command: str) -> bool:
    """整条命令是不是只在看文件。写文件、here-doc 或任何一段不在 VIEW 里，都算可能在计算。"""
    if re.search(r"<<|>(?!&|\s*/dev/null)|\bBEGIN\b|\bpython|\bnode\b", command):
        return False
    words = [part.split() for part in re.split(r"[;|\n]+|&&", command)]
    return all(w[0].lower() in VIEW for w in words if w)


def session_work(codes: list[str], days: int = 5) -> dict[str, dict]:
    """作答会话真正做过的事，从本机会话记录里按任务编号找，用来核对「我算过」「我跑过」。
    路径全部遮掉，免得评审从中看出用没用 skill、是哪一版。"""
    newest = (dt.datetime.now() - dt.timedelta(days=days)).timestamp()
    found = {}
    for path in (Path.home() / ".claude" / "projects").glob("*/*/subagents/**/agent-*.jsonl"):
        if path.stat().st_mtime < newest:
            continue
        # 只认作答提示里的编号标记；评审会话也会提到这些编号，但没有这个标记。
        with path.open("rb") as file:
            head = re.search(rb"ANSWER-JOB ([0-9a-f]{8})", file.read(60_000))
        code = head[1].decode() if head else ""
        if code not in codes:
            continue
        work = found.setdefault(code, {"commands_run": [], "files_looked_at": 0})
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if '"tool_use"' not in line:
                continue
            try:
                content = (json.loads(line).get("message") or {}).get("content")
            except ValueError:
                continue
            for part in content if isinstance(content, list) else []:
                if not isinstance(part, dict) or part.get("type") != "tool_use":
                    continue
                command = str((part.get("input") or {}).get("command", ""))
                if part.get("name") in ("Read", "Grep", "Glob") or (command and only_looks(command)):
                    work["files_looked_at"] += 1
                elif command:
                    work["commands_run"].append(LOCAL.sub("<path>", command)[:600])
    return found


def pack(rnd: Round, phase: str) -> list[str]:
    """给两位评审各一份打乱顺序的清单，返回排过序的编号。编号是哈希，排序后看不出原来的顺序。"""
    jobs = rnd.judged(phase)
    work = session_work([job["code"] for job in jobs])
    for judge in (1, 2):
        groups = []
        for qid in dict.fromkeys(job["question"] for job in jobs):
            codes = [job["code"] for job in jobs if job["question"] == qid]
            random.Random(f"{rnd.info['salt']}-{phase}-{judge}-{qid}").shuffle(codes)
            question = rnd.questions[qid]
            groups.append({"question": question["prompt"], "criteria": question["criteria"], "replies": [
                {"code": code, "file": (rnd.dir / "answers" / f"{code}.md").as_posix(),
                 **work.get(code, {"commands_run": "no session record found: report no false_work for this reply"})} for code in codes]})
        write_json(rnd.dir / "judge" / f"{phase}-j{judge}.json", groups)
    (rnd.dir / "verdicts").mkdir(exist_ok=True)
    rnd.info.setdefault("no_record", {})[phase] = sum(job["code"] not in work for job in jobs)
    rnd.save()
    return sorted(job["code"] for job in jobs)


def workflow(rnd: Round, args: dict, why: str, after: str = "跑完再执行一次 step。") -> int:
    options = {k: v for k, v in rnd.info.get("options", {}).items() if args["stage"] == ("judge" if k == "judge_model" else "answer")}
    args = {"repo": REPO.as_posix(), "round": rnd.dir.as_posix(), "date": dt.date.today().isoformat(), "skill": rnd.info["skill"]} | options | args
    write_json(rnd.dir / "args.json", args)
    print(f"下一步：{why}")
    print(f"  Workflow scriptPath: {(REPO / 'scripts/workflows/team-improve.js').as_posix()}")
    print(f"  args: {json.dumps(args, ensure_ascii=False)}")
    print(f"  {after}")
    return 0


def due(rnd: Round, phase: str) -> int | None:
    """这个阶段还差什么；作答和评审都齐了返回 None。"""
    jobs = rnd.jobs(phase)
    if not jobs:
        return None
    asks = rnd.dir / "ask"
    waiting = []
    for job in jobs:
        # 题目从文件读，参数里只有路径：启动的人不用转抄题面。答完就删，修订开始时目录里没有任何封存题。
        ask = asks / f"{job['code']}.md"
        if rnd.answer(job).exists() and rnd.answer(job).stat().st_size:
            ask.unlink(missing_ok=True)
        else:
            waiting.append(job)
            asks.mkdir(exist_ok=True)
            ask.write_text(rnd.questions[job["question"]]["prompt"] + "\n", encoding="utf-8")
    if waiting:
        rest = f"，之后还剩 {len(waiting) - BATCH} 份" if len(waiting) > BATCH else ""
        return workflow(rnd, {"stage": "answer", "phase": phase, "jobs": [
            {"code": job["code"], "skill": None if job["arm"] == "none" else f"{rnd.arm(job['arm'])}/SKILL.md"}
            for job in sorted(waiting, key=lambda j: j["code"])[:BATCH]]}, f"{phase} 阶段作答，这次 {len(waiting[:BATCH])} 份{rest}（这一阶段共 {len(jobs)} 份）")
    try:
        rnd.verdicts(phase)
    except Unusable as missing:
        note = f"。{missing}" if str(missing) else ""
        return workflow(rnd, {"stage": "judge", "phase": phase, "codes": pack(rnd, phase), "judges": missing.judges}, f"{phase} 阶段盲评{note}")
    except Disputed as dispute:
        done = len(list((rnd.dir / "verdicts").glob(f"{phase}-adjudicator*.json")))
        return workflow(rnd, {"stage": "judge", "phase": phase, "codes": pack(rnd, phase), "judges": [], "ruling": done + 1},
                        f"{phase} 阶段裁决，{dispute}")
    return None


def passed(table: dict[str, list[bool]]) -> tuple[int, int]:
    return sum(sum(v) for v in table.values()), sum(len(v) for v in table.values())


def guard_items(rnd: Round, phases: tuple[str, ...]) -> dict[tuple[str, str], dict[str, list[bool]]]:
    notes = defaultdict(lambda: defaultdict(list))
    for phase in phases:
        merged = rnd.verdicts(phase)
        for job in rnd.jobs(phase):
            if rnd.questions[job["question"]]["role"] == "guard":
                for item, ok in merged[job["code"]]["criteria"].items():
                    notes[job["question"], item][job["arm"]].append(ok)
    return notes


def decision(rnd: Round, done: list[str]) -> dict | None:
    """按 round.json 里的规则给结论，只看已经评完的阶段。还需要更多回答时返回 None。"""
    rule = rnd.rule
    if rnd.info.get("kind") == "wrong":
        return {"verdict": "adopted", "why": "和出处对过，独立复核和闸门都过了"} if rnd.info["candidate"] else None
    dev = rnd.tally(("screen",), "dev")
    fails = {arm: sum(not ok for replies in dev[arm].values() for ok in replies) for arm in ("old", "none")}
    asked = sum(len(v) for v in dev["old"].values())
    often = math.ceil(asked * rule["screen_fail"] / rule["screen_replies"])
    out = {"screen": {"old_fails": fails["old"], "none_fails": fails["none"], "of": asked}}

    def end(verdict: str, why: str) -> dict:
        return out | {"verdict": verdict, "why": why}

    if fails["old"] < often:
        return end("not-reproduced", f"旧版 {asked} 份新回答里只失误 {fails['old']} 次")
    n = len(rnd.role("target"))
    if not n or (rnd.late and "probe" not in done):
        return None
    old = passed(rnd.tally(("probe" if rnd.late else "screen",), "target")["old"])[0]
    if old >= n * rule["easy_old"]:
        if not rnd.late:
            return {"verdict": "replace", "why": f"旧版在现有的目标题上已经通过 {old}/{n}，太容易，换一组"}
        return end("saturated", f"旧版在新出的目标题上通过 {old}/{n}，分不出高下，没有动手修")
    if "first" not in done:
        return None
    first = rnd.tally(("first",), "target")
    old, new = passed(first["old"])[0], passed(first["new"])[0]
    out["target"] = [old, new, n]
    if new <= n * rule["stop_new"]:
        return end("rejected", f"候选第一阶段只通过 {new}/{n}")
    if "second" not in done:
        return None
    both = rnd.tally(("first", "second"), "target")
    (old, total), (new, _) = passed(both["old"]), passed(both["new"])
    out["target"], lead = [old, new, total], new - old
    # 回归：旧版每份都做到、候选每份都没做到的判据，先各补两份再定。判据多了，偶然凑成这样的不少。
    suspect = [key for key, sides in guard_items(rnd, ("second",)).items() if all(sides["old"]) and not any(sides["new"])]
    if suspect and "recheck" not in done:
        return {"verdict": "recheck", "questions": sorted({q for q, _ in suspect})}
    phases = tuple(p for p in ("second", "recheck") if p in done)
    regressed = [f"{q}/{i}" for (q, i), sides in guard_items(rnd, phases).items()
                 if (q, i) in suspect and sum(sides["old"]) >= len(sides["old"]) - 1 and sum(sides["new"]) <= 1]
    # 新错误：两版在目标题和回归题上的份数相同，直接比次数。旧版同样会犯的错不算在候选头上，另开一条问题。
    flags = {arm: Counter() for arm in ("old", "new")}
    for phase in ("first", *phases):
        merged = rnd.verdicts(phase)
        for job in rnd.judged(phase):
            if rnd.questions[job["question"]]["role"] in ("target", "guard"):
                flags[job["arm"]].update({kind: int(hit) for kind, hit in merged[job["code"]]["flags"].items()})
    again = sum(not ok for replies in rnd.tally(("second",), "dev")["new"].values() for ok in replies)
    out |= {"regressed": regressed, "flags": {arm: dict(c) for arm, c in flags.items()}, "dev_fails": again, "no_record": rnd.info.get("no_record", {})}
    worse = {kind: flags["new"][kind] - flags["old"][kind] for kind in ("errors", "false_work")}
    if regressed:
        return end("rejected", f"回归题退步：{'、'.join(regressed)}")
    if worse["false_work"] >= rule["veto_margin"]:
        return end("rejected", f"候选有 {flags['new']['false_work']} 份回答声称做过没有执行的计算，旧版 {flags['old']['false_work']} 份")
    if worse["errors"] >= rule["veto_margin"]:
        return end("rejected", f"候选有 {flags['new']['errors']} 份回答含会改变决定的错误，旧版 {flags['old']['errors']} 份")
    if again >= often:
        return end("rejected", f"候选在暴露失误的原题上仍然 {again}/{asked} 份出错")
    if new >= math.ceil(total * rule["adopt_new"]) and lead >= math.ceil(total * rule["adopt_lead"]):
        guards = "回归题没有退步" if rnd.role("guard") else "没有回归题可查"
        return end("adopted", f"目标题 {new}/{total} 对旧版 {old}/{total}，{guards}，新错误不比旧版多")
    if lead < math.ceil(total * rule["reject_lead"]) and old < math.ceil(total * rule["saturated_old"]) or lead < 0:
        return end("rejected", f"目标题 {new}/{total} 对旧版 {old}/{total}，没有修好")
    if old >= math.ceil(total * rule["saturated_old"]):
        return end("saturated", f"旧版已通过 {old}/{total}，这组题分不出高下")
    if new < math.ceil(total * rule["adopt_new"]) - 1:
        return end("rejected", f"目标题 {new}/{total} 对旧版 {old}/{total}，没有修好")
    return end("inconclusive", f"目标题 {new}/{total} 对旧版 {old}/{total}，证据不够")


def before(rnd: Round, phase: str) -> int | None:
    """进入一个阶段之前必须先有的东西：目标题、候选版本。"""
    if phase == "probe" and not rnd.role("target") and rnd.info.get("kind") != "wrong":
        easy = [rnd.questions[q]["prompt"] for q in rnd.role("spent")]
        (rnd.dir / "ask").mkdir(exist_ok=True)
        (rnd.dir / "ask" / "examples.md").write_text("\n\n".join(
            ["# Where the fault showed", *(rnd.questions[q]["prompt"] for q in rnd.role("dev")),
             *(["# Too easy: the current skill already answers these", *easy] if easy else [])]) + "\n", encoding="utf-8")
        return workflow(rnd, {"stage": "author", "fault": rnd.info["fault"], "folder": rnd.info["folder"]},
                        "失误已重现。由独立出题者写同一机理的目标题")
    if phase == "first" and not rnd.info["candidate"]:
        folder, call = rnd.info["folder"], f"python3 scripts/flywheel.py candidate {rnd.dir.as_posix()}"
        if tree("HEAD", folder) != tree(rnd.info["base"], folder):
            print(f"{folder} 在旧版之后有新提交。那就是候选的话，执行：{call}")
            return 0
        if git("status", "--porcelain", "--", folder).strip():
            print(f"注意：{folder} 有没提交的改动。修订已经跑完的话，不用再起工作流：看差异，提交，再执行 {call}")
        (rnd.dir / "ask" / "examples.md").unlink(missing_ok=True)
        merged = rnd.verdicts("screen")
        sides = rnd.judge_files("screen") if merged else []
        write_json(rnd.dir / "dev" / "brief.json", {
            "fault": rnd.info["fault"], "evidence": rnd.info.get("evidence", []), "skill": folder, "base": rnd.info["base"], "earlier_attempts": rnd.info.get("attempts", []),
            "replies": [{"question": rnd.questions[job["question"]]["prompt"], "version": "with the skill" if job["arm"] == "old" else "no skill",
                         "passed": all(merged[job["code"]]["criteria"].values()), "judges": [side[job["code"]] for side in sides],
                         "reply": rnd.answer(job).read_text(encoding="utf-8", errors="replace"), "noticed_in_the_skill": rnd.noticed(job["code"])}
                        for job in rnd.jobs("screen") if rnd.questions[job["question"]]["role"] == "dev"]})
        texts = full_texts(folder)
        return workflow(rnd, {"stage": "revise", "fault": rnd.info["fault"], "folder": folder, "base": rnd.info["base"], **({"texts": texts} if texts else {})},
                        "失误已重现，目标题也考住了旧版。修订一处" if merged else "对着出处修订一处", f"跑完看一遍差异，提交 {folder}，再执行：{call}")
    return None


def step(folder: Path) -> int:
    rnd = Round(folder)
    now = file_hash(Path(__file__))
    if rnd.info.setdefault("tools", [])[-1:] and rnd.info["tools"][-1][1] != now:
        print("注意：flywheel.py 在这一轮开始之后改过，已记进 round.json")
        rnd.info["tools"].append([dt.date.today().isoformat(), now])
        rnd.save()
    done, result = [], None
    for phase in PHASES:
        waiting = before(rnd, phase)
        if waiting is None:
            waiting = due(rnd, phase)
        if waiting is not None:
            return waiting
        done.append(phase)
        result = decision(rnd, done)
        if result and result["verdict"] in ("replace", "recheck"):
            print(result.get("why") or f"疑似退步，补答后再定：{'、'.join(result['questions'])}")
            rnd.info |= {"replaced": True} if result["verdict"] == "replace" else {"recheck": result["questions"]}
            rnd.save()
            rnd, result = Round(folder), None
        if result:
            break
    write_json(rnd.dir / "decision.json", result)
    label = {"adopted": "采用", "rejected": "撤回候选", "saturated": "题目分不出高下", "inconclusive": "证据不够，保留旧版",
             "not-reproduced": "失误没有重现，不改"}[result["verdict"]]
    print(f"结论：{label}。{result['why']}")
    if result["verdict"] != "adopted" and rnd.info["candidate"]:
        print(f"  先撤回候选：git revert {rnd.info['candidate']}")
    print(f"  归档：python3 scripts/flywheel.py close {rnd.dir.as_posix()}"
          + ("。修订者在 open_points 里说不成立的条目，加 --refuted <编号>" if rnd.info.get("kind") == "wrong" else ""))
    return 0 if result["verdict"] == "adopted" else 1


def full_texts(folder: str) -> list[str]:
    """本机哪几个 worktree 里有这位成员的论文全文（git 忽略，别的地方看不到）。只写进 args.json，不进归档。"""
    trees = [Path(line[9:]) for line in git("worktree", "list", "--porcelain").decode("utf-8", "replace").splitlines() if line.startswith("worktree ")]
    found = [t / folder / "references/sources/papers/txt" for t in trees]
    best = max(found, key=lambda p: len(list(p.glob("*.txt"))), default=None)       # 同一批全文常有几份副本，取最全的
    return [best.as_posix()] if best and any(best.glob("*.txt")) else []


def gates(folder: str) -> list[str]:
    """候选必须过的确定性闸门，由脚本跑，不听写手的报告。返回没过的。"""
    path, text = REPO / folder, (REPO / folder / "SKILL.md").read_text(encoding="utf-8")
    wanted = [["check_links.py", folder], ["answer_standard.py", "--check", folder]]
    if re.search(r"^type: research-craft", text, re.M):
        wanted.append(["quality_check.py", f"{folder}/SKILL.md"])
    if (path / "references/research/cards").is_dir():
        wanted.append(["check_citations.py", folder])
    if (path / "layout.json").exists():
        wanted.append(["skill_layout.py", "check", "--member", folder])
    if folder.startswith("teams/"):
        wanted.append(["distill_check.py", folder, "--strict-stale"])
    failed = []
    for name, *rest in wanted:
        run = subprocess.run([sys.executable, "-X", "utf8", str(REPO / "scripts" / name), *rest], cwd=REPO, capture_output=True, encoding="utf-8", errors="replace")
        if run.returncode:
            failed.append(f"{name}：{(run.stdout + run.stderr).strip().splitlines()[-1][:200]}")
    return failed


def losses(folder: str, base: str, declared: Path) -> tuple[bool, str]:
    """修订丢了什么，对比旧版提交。工作区就是候选（调用前核对过），申报里的路径按仓库解析。"""
    run = subprocess.run([sys.executable, "-X", "utf8", str(REPO / "scripts/check_loss.py"), str(REPO / folder), "--base", base,
                          *(["--declared", str(declared)] if declared.exists() else [])], capture_output=True, encoding="utf-8", errors="replace")
    return run.returncode != 0, (run.stdout + run.stderr).rstrip()


def candidate(folder: Path, commit: str, declared: Path | None) -> int:
    """冻结候选。没有改动、没提交完、闸门没过或有未申报的删减，都不收。"""
    rnd = Round(folder)
    if rnd.info["candidate"]:
        raise ValueError(f"候选已冻结为 {rnd.info['candidate']}。换候选要重新开一轮，封存题也要换新的")
    skill, base, commit = rnd.info["folder"], rnd.info["base"], commit_id(commit)
    if tree(commit, skill) == tree(base, skill):
        raise ValueError(f"{commit} 里的 {skill} 和旧版一样。先提交修订")
    if git("status", "--porcelain", "--", skill).strip() or tree("HEAD", skill) != tree(commit, skill):
        raise ValueError(f"{skill} 有没提交的改动，或 HEAD 上的内容不是 {commit}。提交后再冻结")
    changes = git("log", "--format=%h %s", f"{base}..{commit}", "--", skill).decode("utf-8", "replace").strip().splitlines()
    if len(changes) > 1:
        print(f"注意：旧版之后有 {len(changes)} 个提交改过这个 skill，会一起测、一起采用：\n  " + "\n  ".join(changes))
    failed = gates(skill)
    if failed:
        print("候选没有冻结，闸门没过：\n  " + "\n  ".join(failed))
        return 1
    lost, report = losses(skill, base, declared or rnd.dir / "dev" / "changes.json")
    print(report)
    if lost:
        print("候选没有冻结：上面的删减没有申报，或理由站不住")
        return 1
    export(REPO / skill, commit, rnd.dir / rnd.arm("new"))
    rnd.info["candidate"] = commit
    rnd.save()
    print(f"候选冻结为 {commit}")
    return step(folder)


def close(folder: Path, note: str, refuted: list[str] = ()) -> int:
    rnd = Round(folder)
    issues, cases, queue = rnd.info.get("issues", [rnd.info["issue"]]), read_json(CASES), read_json(QUEUE)
    if set(refuted) - set(issues):
        raise ValueError(f"--refuted 里有这一轮没有的编号：{'、'.join(sorted(set(refuted) - set(issues)))}。这一轮是 {'、'.join(issues)}")
    if rnd.info.get("kind") == "wrong" and not rnd.info["candidate"] and set(refuted) == set(issues):
        write_json(rnd.dir / "decision.json", {"verdict": "refuted", "why": "核对出处后没有一条成立，skill 没有改"})
    done = [p for p in PHASES if not rnd.jobs(p) or (rnd.dir / "verdicts" / f"{p}-j1.json").exists()]
    done = done[:next((i for i, p in enumerate(PHASES) if i >= len(done) or done[i] != p), len(PHASES))]
    result = read_json(rnd.dir / "decision.json")
    if result["verdict"] != "refuted" and result != decision(rnd, done):
        raise ValueError("decision.json 与现在算出的结论不同：先重跑 step")
    skill, new = rnd.info["folder"], rnd.info["candidate"]
    if new and tree("HEAD", skill) != tree(new if result["verdict"] == "adopted" else rnd.info["base"], skill):
        raise ValueError(f"HEAD 上的 {skill} 不是{'候选' if result['verdict'] == 'adopted' else '旧版'}："
                         + ("把候选提交放回分支再归档" if result["verdict"] == "adopted" else f"先 git revert {new}"))
    out = RUNS / rnd.info["id"]
    if out.exists():
        raise ValueError(f"已经归档过：{out}")
    phases = [p for p in done if rnd.jobs(p)]
    # 归档会进公开仓库：回答和裁决里不许带本机路径或用户名。
    texts = [*(rnd.answer(job) for phase in phases for job in rnd.jobs(phase)), *(rnd.dir / "verdicts").glob("*.json"), *(rnd.dir / "noticed").glob("*.md"),
             *(rnd.dir / "dev").glob("changes.json")]
    local = [p.name for p in texts if LOCAL_USER.search(p.read_text(encoding="utf-8", errors="replace"))]
    if local:
        raise ValueError(f"这些文件里有本机路径或用户名，先改掉再归档：{'、'.join(local)}")
    key = {}
    for phase in phases:
        for job in rnd.jobs(phase):
            key[job["code"]] = {k: job[k] for k in ("arm", "question", "reply")} | {"phase": phase}
            target = out / job["arm"] / f"{job['question']}-{job['reply'] + 1}.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(rnd.answer(job).read_bytes())
    for name, value in (("key", key), ("round", rnd.info), ("decision", result), ("questions", list(rnd.questions.values()))):
        write_json(out / f"{name}.json", value)
    for path in [*sorted((rnd.dir / "verdicts").glob("*.json")), rnd.dir / "dev" / "changes.json"]:
        if path.exists() and not path.name.endswith("-disputes.json"):
            (out / "verdicts").mkdir(exist_ok=True)
            (out / ("verdicts" if path.parent.name == "verdicts" else "") / path.name).write_bytes(path.read_bytes())
    noticed = {code: rnd.noticed(code) for code in key if rnd.noticed(code)}
    if noticed:
        (out / "noticed.md").write_text("\n\n".join(f"## {key[c]['arm']} · {key[c]['question']}\n\n{text}" for c, text in noticed.items()) + "\n",
                                        encoding="utf-8", newline="\n")
    today = dt.date.today().isoformat()
    scores = defaultdict(lambda: defaultdict(list))         # {题组: {版本: [每份回答对不对]}}
    for phase in phases:
        merged = rnd.verdicts(phase)
        for job in rnd.jobs(phase):
            scores[rnd.questions[job["question"]]["set"]][job["arm"]].append(all(merged[job["code"]]["criteria"].values()))

    def record(name) -> dict:
        return {"date": today, "round": rnd.info["id"], "verdict": result["verdict"],
                "passed": {arm: f"{sum(v)}/{len(v)}" for arm, v in scores[name].items()}}

    for entry in cases:
        if entry["id"] in scores:
            entry.setdefault("results", []).append(record(entry["id"]))
            if entry["role"] == "target":
                entry["role"] = "guard"      # 用过的目标题已经公开，今后只能查退步，不能再证明进步
    if rnd.late and rnd.role("target"):
        path = out / "questions.json"
        cases.append({"id": f"{rnd.info['id']}-targets", "skill": rnd.info["skill"], "role": "guard",
                      "path": (path.relative_to(REPO) if path.is_relative_to(REPO) else path).as_posix(), "questions": rnd.role("target"),
                      "what": rnd.info["fault"], "results": [record(None)]})
    for item in queue:
        if item["id"] in refuted:
            item["state"] = "parked"
            item.setdefault("history", []).append({"date": today, "round": f"scripts/answer_eval/runs/{rnd.info['id']}", "verdict": "refuted",
                                                   "why": "修的时候核对出处，这一条不成立"})
        elif item["id"] in rnd.info.get("issues", [rnd.info["issue"]]):
            item.setdefault("history", []).append({"date": today, "round": f"scripts/answer_eval/runs/{rnd.info['id']}", "candidate": new,
                                                   "verdict": result["verdict"], "why": result["why"], **({"note": note} if note else {})})
            tries = sum(h["verdict"] in ("rejected", "not-reproduced") for h in item["history"])
            narrow = result["verdict"] == "saturated" and rnd.info.get("replaced")      # 两组同机理的题都太容易：失误只在原题上出现
            item["state"] = "adopted" if result["verdict"] == "adopted" else "parked" if narrow or tries >= rnd.rule["park_after"] else "open"
    write_json(CASES, cases)
    write_json(QUEUE, queue)
    print(f"已归档到 {out.as_posix()}，队列和题库已更新。写一条 teams/DISTILLATION_LOG.md，再提交")
    if noticed:
        print(f"{len(noticed)} 个作答会话在 skill 里发现了自相矛盾的地方，见归档里的 noticed.md。核对后写进 queue.json")
    return 0


# ---------------------------------------------------------------- 信号

def shares(folder: Path) -> list[list[str]]:
    """正文太长的 skill 怎么分给几位读者。研究笔记、卡片和来源清单是拿来对照的，不算正文。"""
    size = {p.relative_to(folder).as_posix(): len(p.read_text(encoding="utf-8")) for p in folder.rglob("*.md")
            if not {"research", "sources", "private"} & set(p.relative_to(folder).parts) and p.name.lower() not in SEALED}
    parts = [["SKILL.md"]]
    for name in sorted(size.keys() - {"SKILL.md"}, key=lambda n: ("/" in n.removeprefix("references/"), n)):      # 顶层的小文件跟着 SKILL.md，成组的分文件连在一起
        if sum(size[n] for n in parts[-1]) + size[name] > SHARE:
            parts.append([])
        parts[-1].append(name)
    return parts


def scan(names: list[str], most: int) -> int:
    """挑还没查过、或查过之后又改了的 skill，打印要启动的工作流。"""
    done = read_json(SCANNED) if SCANNED.exists() else {}
    folders = {p.parent.name: p.parent.relative_to(REPO).as_posix() for p in [*REPO.glob("product/*/*/SKILL.md"), *REPO.glob("teams/*/SKILL.md")]}
    trees = {}
    for n, f in folders.items():
        try:
            trees[n] = tree("HEAD", f)
        except ValueError:
            print(f"{n}：还没提交，先不查")
    folders = {n: folders[n] for n in trees}
    unknown = [n for n in names if n not in folders]
    if unknown:
        raise ValueError(f"没有这些 skill：{'、'.join(unknown)}")
    size = lambda n: sum(p.stat().st_size for p in (REPO / folders[n]).rglob("*.md"))
    # 没查过的先查，字多的在前。改过的和上次没读完的也要再查。
    due = names or sorted((n for n in folders if done.get(n, {}).get("tree") != trees[n] or done[n].get("unread")), key=lambda n: (n in done, -size(n)))
    if not due:
        print("所有 skill 在现在的版本上都查过了")
        return 0
    out = PRIVATE / "scans" / dt.datetime.now().strftime("%Y-%m-%d-%H%M%S")
    out.mkdir(parents=True, exist_ok=True)
    args = {"repo": REPO.as_posix(), "round": out.as_posix(), "date": dt.date.today().isoformat(), "skill": "scan", "stage": "scan",
            "folders": [folders[n] for n in due[:most]]}
    split = {folders[n]: parts for n in due[:most] if len(parts := shares(REPO / folders[n])) > 1}
    if split:
        args["shares"] = split
    left = {folders[n]: done[n]["unread"] for n in due[:most] if done.get(n, {}).get("unread")}
    if left:
        args["unread"] = left
    write_json(out / "args.json", args)
    write_json(out / "trees.json", {folders[n]: trees[n] for n in due[:most]})
    print(f"下一步：查 {len(args['folders'])} 个 skill，之后还剩 {max(0, len(due) - most)} 个")
    print(f"  Workflow scriptPath: {(REPO / 'scripts/workflows/team-improve.js').as_posix()}")
    print(f"  args: {json.dumps(args, ensure_ascii=False)}")
    print(f"  跑完执行：python3 scripts/flywheel.py scan --collect {out.as_posix()}")
    return 0


def collect(folder: Path) -> int:
    """核实过的矛盾每条进队列，查过的 skill 记下当时的版本。"""
    queue, done, today = load_queue(), read_json(SCANNED) if SCANNED.exists() else {}, dt.date.today().isoformat()
    number, added = max(int(i["id"][2:]) for i in queue), []
    known = {e for i in queue for e in i["evidence"]}
    trees = read_json(folder / "trees.json")
    for path in read_json(folder / "args.json")["folders"]:
        name = path.rsplit("/", 1)[-1]
        report = folder / f"{name}.json"
        if not report.exists():
            print(f"{name}：没有结果，下次再查")
            continue
        if skill_folder(name) != REPO / path:
            print(f"{name}：扫描之后移走或删掉了，跳过")
            continue
        try:
            content = read_json(report)
            confirmed, unread = [f for f in content["findings"] if f.get("confirmed")], [str(u) for u in content.get("unread") or []]
            if any(not f.keys() >= {"title", "where", "says", "against", "source_says", "fix", "changes_advice"} for f in confirmed):
                raise ValueError("条目缺字段")
            if LOCAL_USER.search(json.dumps([confirmed, unread], ensure_ascii=False).replace("\\\\", "/")):
                raise ValueError("里面有本机路径")
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            print(f"{report.name} 不能用（{error}），没有收。改好后再收一次，或下次再查")
            continue
        done[name] = {"date": today, "tree": trees[path], "found": len(confirmed)} | ({"unread": unread} if unread else {})
        if unread:
            print(f"{name}：还有 {len(unread)} 项没对到，记在 scanned.json，下次从这些开始")
        for f in confirmed:
            evidence = [f"{path}/{f['where']}：{f['says']}", f"{f['against']}：{f['source_says']}"]
            if evidence[0] in known:
                continue
            number += 1
            added.append({"id": f"F-{number:03d}", "skill": name, "kind": "wrong", "title": f["title"], "evidence": evidence, "next": f["fix"],
                          "state": "open", "impact": 2 if f["changes_advice"] else 1, "reach": 1, "cost": 1})
    write_json(QUEUE, queue + added)
    write_json(SCANNED, done)
    show(added)
    print(f"{len(added)} 条进了队列。先看一遍标题和出处，再 start")
    return 0


def usage(projects: bool, save: bool) -> int:
    """只数次数，不打印会话内容，默认也不打印项目名。--save 把每条线索（会话文件、项目、用过的 skill 和时间）存到仓库之外。"""
    names = sorted({p.parent.name for p in [*REPO.glob("product/*/*/SKILL.md"), *REPO.glob("teams/*/SKILL.md")]})
    either = "|".join(map(re.escape, names)).encode()
    touched = re.compile(rb"skills[\\/]+(" + either + rb")[\\/]+SKILL\.md|\"name\":\"Skill\",\"input\":\{\"skill\":\"(" + either + rb")\"")
    solver = re.compile("simplex|barrier|presolve|branch-and|KKT|solver|MILP|求解器|单纯形|内点法|优化模型".encode(), re.I)
    folder = re.compile(rb'"cwd"\s*:\s*"([^"]+)"')

    def scan(path: Path):
        with path.open("rb") as file:
            head = file.read(100_000)
            found = folder.search(head)
            cwd = re.sub(r"[\\/]+", "/", found[1].decode("utf-8", "replace")) if found else ""
            # 建库、评测和脚本起的会话不算使用，读到文件头就够了。
            if not cwd or "Optimization-Researchers" in cwd or "/Temp/" in cwd or b'"source":"exec"' in head or b'"subagent"' in head[:4000]:
                return None
            text = head + file.read()
        about = text.count(b"Optimization-Researchers")      # 从上级目录启动的建库会话：全程都在说这个仓库
        if about > 20 and about * 200_000 > len(text):
            return None
        hits = sorted({(m[1] or m[2]).decode() for m in touched.finditer(text)})
        if hits or len(solver.findall(text[:400_000])) > 40:
            return {"file": path.as_posix(), "project": cwd, "skills": hits, "kind": "used" if hits else "missed",
                    "modified": dt.datetime.fromtimestamp(path.stat().st_mtime).isoformat(timespec="minutes")}
        return None

    # 同一个会话文件可能从两个项目目录看到（目录联接）：按文件名去重。
    paths = {p.name: p for p in [*(Path.home() / ".claude/projects").glob("*/*.jsonl"), *(Path.home() / ".codex/sessions").rglob("*.jsonl")]}
    with ThreadPoolExecutor(8) as pool:
        records = [r for r in pool.map(scan, paths.values()) if r]
    used = Counter(name for r in records for name in r["skills"])
    missed = Counter(Path(r["project"]).name for r in records if r["kind"] == "missed")
    print("用过的 skill：" + ("，".join(f"{n} {c}" for n, c in used.most_common()) or "没有找到"))
    print(f"谈的是求解器或优化模型、但没有用任何 skill 的会话：{sum(missed.values())} 个")
    if projects:
        print("  " + "，".join(f"{n} {c}" for n, c in missed.most_common()))
    if save:
        path = PRIVATE / "usage" / "signals.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
        print(f"已写入 {path}（仓库之外）。改写成不含私有信息的题目之后，才能进题库")
    return 0


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status", help="总览")
    sub = commands.add_parser("next", help="下一步修什么")
    sub.add_argument("-n", type=int, default=5)
    sub = commands.add_parser("start", help="开始一轮")
    sub.add_argument("issue")
    sub.add_argument("--dir", type=Path)
    sub.add_argument("--base", default="HEAD")
    sub.add_argument("--model", help="作答用的模型（默认：会话的模型）。各版都用同一个")
    sub.add_argument("--effort", default="high", help="作答的推理强度（默认 high）")
    sub.add_argument("--judge-model", help="第二位评审换一个模型，减少共同盲点")
    for name, text in (("step", "这一轮现在该做什么"), ("candidate", "冻结候选版本"), ("close", "归档并更新队列")):
        sub = commands.add_parser(name, help=text)
        sub.add_argument("dir", type=Path)
        if name == "candidate":
            sub.add_argument("--commit", default="HEAD")
            sub.add_argument("--declared", type=Path)
        if name == "close":
            sub.add_argument("--note", default="")
            sub.add_argument("--refuted", nargs="*", default=[], help="修的时候发现不成立的条目")
    sub = commands.add_parser("scan", help="查 skill 的话和自己的出处有没有矛盾")
    sub.add_argument("skills", nargs="*")
    sub.add_argument("-n", type=int, default=7, help="一次查几个（默认 7）")
    sub.add_argument("--collect", type=Path, help="把这个目录里核实过的结果写进队列")
    sub = commands.add_parser("usage", help="本机会话里的使用情况")
    sub.add_argument("--projects", action="store_true", help="列出项目名（不要抄进公开文件）")
    sub.add_argument("--save", action="store_true", help="把线索存到 ~/.optimization-researchers/usage/")
    args = parser.parse_args()
    try:
        if args.command == "status":
            return status()
        if args.command == "next":
            queue = ranked(load_queue())
            show(queue[:args.n])
            wrong = defaultdict(list)
            for item in queue:
                if item["kind"] == "wrong":
                    wrong[item["skill"]].append(item["id"])
            ready = [i["id"] for i in queue if i["kind"] in ("harm", "gap") and i.get("cases")] + [
                ids[0] + (f"（连同 {'、'.join(ids[1:])}，一轮修完）" if ids[1:] else "") for ids in wrong.values()]
            print(f"现在就能 start 的：{'、'.join(ready)}" if ready else "没有现在就能 start 的：先 scan，或给最前面的一条备开发题")
            return 0
        if args.command == "start":
            options = {"model": args.model, "effort": args.effort, "judge_model": args.judge_model}
            return start(args.issue, args.dir, args.base, {k: v for k, v in options.items() if v})
        if args.command == "step":
            return step(args.dir)
        if args.command == "candidate":
            return candidate(args.dir, args.commit, args.declared)
        if args.command == "close":
            return close(args.dir, args.note, args.refuted)
        if args.command == "scan":
            return collect(args.collect) if args.collect else scan(args.skills, args.n)
        return usage(args.projects, args.save)
    except (OSError, ValueError, KeyError) as error:
        print(f"flywheel: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
