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
    python3 scripts/flywheel.py usage [--save]            # 扫本机会话：哪些 skill 被用过，哪些求解器任务没用

轮次目录放在仓库之外（默认 ~/.optimization-researchers/rounds/ 下），封存题和作答时的映射表都在里面，修订者不许打开。
判定规则（RULE）在开始之前写进 round.json；改规则只影响之后新开的轮次。

退出码：0 正常；1 判定为不能采用或检查没过；2 用法或文件有问题。
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import hashlib
import io
import json
import math
from pathlib import Path
import random
import re
import secrets
import shutil
import subprocess
import sys
import tarfile

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
QUEUE = REPO / "flywheel" / "queue.json"
CASES = REPO / "flywheel" / "cases.json"
RUNS = REPO / "scripts" / "answer_eval" / "runs"
PRIVATE = Path.home() / ".optimization-researchers"
SEALED = {"holdout.md", "fidelity.md", "10-claim-audit.md"}

KINDS = {   # 问题类型: (说明, 走哪条流水线)
    "harm": ("带 skill 反而答错，或不如不带", "start → step（盲测一轮）"),
    "gap": ("资料里有，回答里没用上", "start → step（盲测一轮）"),
    "evidence": ("缺出处，要先读文献", "scripts/workflows/team-increment.js（语料线走 DISTILL.md），过出处闸门即可保留"),
    "routing": ("该用的 skill 没被选中", "改 description 后跑 check_triggers.py，再用新会话试"),
    "capacity": ("写满了，或读不全", "scripts/skill_layout.py ensure"),
    "test": ("题目或评测本身有问题", "改题后先用旧版筛一遍"),
    "kit": ("流程或脚本", "改完跑 scripts/workflows/selftest.sh"),
}
STATES = ("open", "reproduced", "adopted", "rejected", "inconclusive", "not-reproduced", "saturated", "parked", "done")
LIVE = ("open", "reproduced", "inconclusive", "saturated")

# 每道目标题先答 1 份：旧版那份在修订之前就答，全对就说明题目分不出高下，不必动手修。过关后每版每题再各答 2 份。
# 阈值按 12 份写，题数不同时按比例折算。
# 模拟（4 个变体）：没有用的改动被采用约 1%–4%；通过率从 30% 提到 90% 的改动约 87% 会被采用，从 50% 提到 90% 约 68%。
BATCH = 9       # 每次最多起这么多个作答会话：中断时损失小，下一次 step 接着列剩下的
RULE = {
    "screen_replies": 3, "screen_fail": 2,          # 失误要在 3 份新回答里至少重现 2 次
    "second_replies": 2, "guard_replies": 2,
    "stop_new": 1 / 4,                              # 第一阶段候选通过不到这么多就停
    "adopt_new": 10 / 12, "adopt_lead": 4 / 12, "saturated_old": 9 / 12, "reject_lead": 2 / 12,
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
    live = [item for item in queue if item["state"] in LIVE]
    return sorted(live, key=lambda i: (bool(i.get("needs_user")), -priority(i), i["id"]))


def skill_folder(name: str) -> Path | None:
    found = [*REPO.glob(f"product/*/{name}/SKILL.md"), *REPO.glob(f"teams/{name}/SKILL.md")]
    return found[0].parent if len(found) == 1 else None


def show(items: list[dict]) -> None:
    for item in items:
        user = " · 等你定" if item.get("needs_user") else ""
        print(f"{item['id']}  [{item['kind']}] {item['skill']}：{item['title']}（{item['state']}，分数 {priority(item):.1f}{user}）")
        print(f"      下一步：{item['next']}")
        print(f"      流水线：{KINDS[item['kind']][1]}")


def installed_drift() -> tuple[list[str], list[str]]:
    """(没装的, 装了但和仓库不同的)。只比较仓库里跟踪、会随 skill 分发的 Markdown 和 JSON。"""
    home = Path.home() / ".claude" / "skills"
    absent, behind = [], []
    for skill in sorted([*REPO.glob("product/*/*/SKILL.md"), *REPO.glob("teams/*/SKILL.md")]):
        copy = home / skill.parent.name / "SKILL.md"
        if not copy.exists():
            absent.append(skill.parent.name)
        elif copy.read_bytes().replace(b"\r\n", b"\n") != skill.read_bytes().replace(b"\r\n", b"\n"):
            behind.append(skill.parent.name)
    return absent, behind


def status() -> int:
    from skill_layout import MAX_WORDS
    from answer_standard import budget_words
    queue, cases = load_queue(), load_cases()
    print("队列 · " + "，".join(f"{state} {n}" for state, n in Counter(i["state"] for i in queue).items()))
    show(ranked(queue)[:5])
    skills_by_class = defaultdict(set)
    for item in queue:
        if item.get("class") and item["state"] not in ("rejected", "not-reproduced"):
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
    tight = []
    for path in REPO.glob("product/*/*/SKILL.md"):
        text = path.read_text(encoding="utf-8")
        if re.search(r"^type: research-craft", text, re.M):
            tight.append((MAX_WORDS - budget_words(text), path.parent.name))
    near = [f"{name}（剩 {room}）" for room, name in sorted(tight) if room < 800]
    print(f"容量 · 核心剩余不足 800 词的成员：{'、'.join(near) or '无'}。改之前先跑 skill_layout.py ensure")
    absent, behind = installed_drift()
    print(f"本机 · ~/.claude/skills 没装 {len(absent)} 个，内容和仓库不同 {len(behind)} 个；采用的改动要重新安装才起作用")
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


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def start(issue_id: str, folder: Path | None, base: str) -> int:
    issue = next((i for i in load_queue() if i["id"] == issue_id), None)
    if issue is None or issue["kind"] not in ("harm", "gap"):
        raise ValueError(f"{issue_id} 不在队列里，或不是能盲测的类型（harm、gap）")
    skill = skill_folder(issue["skill"])
    if skill is None:
        raise ValueError(f"找不到唯一的 skill 文件夹：{issue['skill']}")
    today = dt.date.today().isoformat()
    folder = (folder or PRIVATE / "rounds" / f"{today}-{issue_id.lower()}").resolve()
    if folder.is_relative_to(REPO):
        raise ValueError("轮次目录要放在仓库之外：里面有封存题和匿名映射")
    if folder.exists() and any(folder.iterdir()):
        raise ValueError(f"目录不是空的：{folder}（要接着跑就用 step）")
    cases, questions = load_cases(), []
    for name in issue.get("cases", []):
        questions += [q | {"role": cases[name]["role"], "set": name} for q in set_questions(cases[name])]
    if not any(q["role"] == "dev" for q in questions):
        raise ValueError(f"{issue_id} 没有开发题：先把暴露失误的原题写进题库（role: dev）")
    ids = [q["id"] for q in questions]
    if len(ids) != len(set(ids)):
        raise ValueError("题目编号重复")
    base = commit_id(base)
    export(skill, base, folder / "arms" / "old")
    write_json(folder / "sealed" / "questions.json", questions)
    late = not any(q["role"] == "target" for q in questions)
    write_json(folder / "round.json", {
        "id": folder.name, "issue": issue_id, "skill": issue["skill"], "folder": skill.relative_to(REPO).as_posix(),
        "fault": issue["title"], "started": today, "base": base, "candidate": None, "salt": secrets.token_hex(8), "rule": RULE,
        "questions_sha256": file_hash(folder / "sealed" / "questions.json"),
    })
    print(f"已开始 {folder.name}：旧版 {base}，{len(questions)} 题，判定规则和题目哈希已写进 round.json"
          + ("。还没有目标题，失误重现之后由独立出题者来写" if late else ""))
    return step(folder)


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

    def adopt_targets(self, path: Path) -> None:
        """独立出题者写好的目标题：第一次看到时登记哈希，之后不许再变。"""
        new = read_json(path)
        if self.info.get("targets_sha256") is None:
            if self.info["candidate"]:
                raise ValueError("目标题必须在冻结候选之前写好")
            bad = [q.get("id") for q in new if not q.get("prompt") or not q.get("criteria") or q.get("id") in self.questions]
            if bad or len(new) < 3 or len({q["id"] for q in new}) != len(new):
                raise ValueError(f"targets.json 要有至少 3 题，每题有唯一编号、prompt 和 criteria（有问题的：{bad}）")
            self.info["targets_sha256"] = file_hash(path)
            write_json(self.dir / "round.json", self.info)
        elif self.info["targets_sha256"] != file_hash(path):
            raise ValueError("目标题在登记之后被改过。题目要改就重新开一轮")
        self.questions |= {q["id"]: q | {"role": "target", "set": None} for q in new}

    def role(self, role: str) -> list[str]:
        return [i for i, q in self.questions.items() if q["role"] == role]

    def jobs(self, phase: str) -> list[dict]:
        """一个阶段要作答的全部任务。编号由盐和内容算出，重跑不变，也看不出属于哪一版。"""
        targets, both = self.role("target"), ("old", "new")
        probe = [("old", q, 0) for q in targets]
        given = [("old", q, 0) for q in self.given]
        plan = {
            "screen": [(arm, q, r) for q in self.role("dev") for arm in ("old", "none") for r in range(self.rule["screen_replies"])]
                      + given,
            "probe": probe if self.late else [],
            "first": [("new", q, 0) for q in targets],
            "second": [(arm, q, 1 + r) for q in targets for arm in both for r in range(self.rule["second_replies"])]
                      + [(arm, q, r) for q in self.role("guard") for arm in both for r in range(self.rule["guard_replies"])],
        }[phase]
        return [{"code": hashlib.sha256(f"{self.info['salt']}|{arm}|{q}|{r}".encode()).hexdigest()[:8], "arm": arm, "question": q, "reply": r}
                for arm, q, r in plan]

    def answer(self, job: dict) -> Path:
        return self.dir / "answers" / f"{job['code']}.md"

    def verdicts(self, phase: str) -> dict[str, dict] | None:
        """两位评审的结论，按条合并；意见不同的条目以裁决为准。还没评完返回 None。"""
        if not self.jobs(phase):
            return {}
        files = [self.dir / "verdicts" / f"{phase}-{name}.json" for name in ("j1", "j2")]
        if not all(f.exists() for f in files):
            return None
        judged = [{v["code"]: v for v in read_json(f)["verdicts"]} for f in files]
        third = self.dir / "verdicts" / f"{phase}-adjudicator.json"
        rulings = {(r["code"], r["item"]): r for r in read_json(third)["rulings"]} if third.exists() else {}
        merged, open_items = {}, []
        for job in self.jobs(phase):
            code, wanted = job["code"], [c["id"] for c in self.questions[job["question"]]["criteria"]]
            if any(code not in side for side in judged):
                raise ValueError(f"{phase}：有评审漏了 {code}")
            sides = [{c["id"]: bool(c["pass"]) for c in side[code]["criteria"]} for side in judged]
            result = {}
            for item in wanted:
                if any(item not in side for side in sides):
                    raise ValueError(f"{phase}：{code} 缺判据 {item} 的结论")
                if sides[0][item] == sides[1][item]:
                    result[item] = sides[0][item]
                elif (code, item) in rulings:
                    result[item] = bool(rulings[code, item]["pass"])
                else:
                    open_items.append((code, item))
            # 决定性错误和「声称做过、其实没跑」：两位都指出，或者裁决人确认，才算数。
            flags = {}
            for kind in ("errors", "false_work"):
                raised = [bool([e for e in side[code].get(kind, []) if kind == "false_work" or e.get("changes_decision")]) for side in judged]
                if all(raised):
                    flags[kind] = True
                elif any(raised):
                    if (code, kind) in rulings:
                        flags[kind] = not rulings[code, kind]["pass"]
                    else:
                        open_items.append((code, kind))
                else:
                    flags[kind] = False
            merged[code] = {"criteria": result, "flags": flags}
        if open_items:
            write_json(self.dir / "verdicts" / f"{phase}-disputes.json",
                       [{"code": c, "item": i, "views": [side[c] for side in judged]} for c, i in open_items])
            raise Disputed(phase, open_items)
        return merged

    def tally(self, phases: tuple[str, ...], role: str) -> dict[str, dict[str, list[bool]]]:
        """{版本: {题目: [每份回答是否全部判据通过]}}"""
        out = defaultdict(lambda: defaultdict(list))
        for phase in phases:
            merged = self.verdicts(phase)
            for job in self.jobs(phase):
                if self.questions[job["question"]]["role"] == role:
                    out[job["arm"]][job["question"]].append(all(merged[job["code"]]["criteria"].values()))
        return out


class Disputed(Exception):
    def __init__(self, phase: str, items: list[tuple[str, str]]):
        super().__init__(f"{phase}：两位评审有 {len(items)} 处不一致，交第三位裁决")
        self.phase = phase


LOOKING = re.compile(r"^\s*(?:cd [^;&|]+(?:;|&&)\s*)?(?:cat|head|tail|sed -n|grep|rg|ls|find|wc|nl|awk|Get-Content|Get-ChildItem|Select-String)\b")


def commands_run(codes: list[str], days: int = 5) -> dict[str, list[str]]:
    """作答会话真正执行过的计算类命令，从本机会话记录里按任务编号找。用来核对「我算过 / 跑过」。
    只看文件的命令不列；路径里的版本名遮掉，免得评审从中看出是哪一版。"""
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
        text = path.read_text(encoding="utf-8", errors="replace")
        ran = found.setdefault(code, [])
        for line in text.splitlines():
            if '"tool_use"' not in line:
                continue
            try:
                content = (json.loads(line).get("message") or {}).get("content")
            except ValueError:
                continue
            for part in content if isinstance(content, list) else []:
                if isinstance(part, dict) and part.get("type") == "tool_use" and part.get("name") in ("Bash", "PowerShell"):
                    command = str((part.get("input") or {}).get("command", ""))
                    if not LOOKING.match(command):
                        ran.append(re.sub(r"arms([\\/]+)(?:old|new)", r"arms\1x", command)[:400])
    return found


def pack(rnd: Round, phase: str) -> dict:
    """给两位评审各一份打乱顺序的清单。清单里没有版本信息，映射只能由 round.json 里的盐算出。"""
    jobs = rnd.jobs(phase)
    ran = commands_run([job["code"] for job in jobs])
    for judge in (1, 2):
        groups = []
        for qid in dict.fromkeys(job["question"] for job in jobs):
            codes = [job["code"] for job in jobs if job["question"] == qid]
            random.Random(f"{rnd.info['salt']}-{phase}-{judge}-{qid}").shuffle(codes)
            question = rnd.questions[qid]
            groups.append({"question": question["prompt"], "criteria": question["criteria"], "replies": [
                {"code": code, "file": (rnd.dir / "answers" / f"{code}.md").as_posix(),
                 "commands_run": ran.get(code, ["(no session record found: do not judge claims of work for this reply)"])}
                for code in codes]})
        path = rnd.dir / "judge" / f"{phase}-j{judge}.json"
        write_json(path, groups)
    (rnd.dir / "verdicts").mkdir(exist_ok=True)
    return {"stage": "judge", "phase": phase, "codes": [job["code"] for job in jobs]}


def workflow(rnd: Round, args: dict, why: str) -> int:
    args = {"repo": REPO.as_posix(), "round": rnd.dir.as_posix(), "date": dt.date.today().isoformat(), "skill": rnd.info["skill"]} | args
    write_json(rnd.dir / "args.json", args)
    print(f"下一步：{why}")
    print(f"  Workflow scriptPath: {(REPO / 'scripts/workflows/team-improve.js').as_posix()}")
    print(f"  args: {json.dumps(args, ensure_ascii=False)}")
    print("  跑完再执行一次 step。")
    return 0


def due(rnd: Round, phase: str) -> int | None:
    """这个阶段还差什么；作答和评审都齐了返回 None。"""
    jobs = rnd.jobs(phase)
    waiting = [job for job in jobs if not rnd.answer(job).exists() or not rnd.answer(job).stat().st_size]
    if waiting:
        rest = f"，之后还剩 {len(waiting) - BATCH} 份" if len(waiting) > BATCH else ""
        for job in waiting:      # 题目从文件读，参数里只有路径：启动的人不用转抄题面
            ask = rnd.dir / "ask" / f"{job['code']}.md"
            ask.parent.mkdir(exist_ok=True)
            ask.write_text(rnd.questions[job["question"]]["prompt"] + "\n", encoding="utf-8")
        return workflow(rnd, {"stage": "answer", "phase": phase, "jobs": [
            {"code": job["code"], "skill": None if job["arm"] == "none" else f"arms/{job['arm']}/SKILL.md"}
            for job in waiting[:BATCH]]}, f"{phase} 阶段作答，这次 {len(waiting[:BATCH])} 份{rest}（这一阶段共 {len(jobs)} 份）")
    try:
        if rnd.verdicts(phase) is None:
            return workflow(rnd, pack(rnd, phase), f"{phase} 阶段盲评，两位评审加必要时的裁决人")
    except Disputed as dispute:
        args = pack(rnd, phase) | {"disputed": True}
        return workflow(rnd, args, str(dispute))
    return None


def passed(table: dict[str, list[bool]]) -> tuple[int, int]:
    return sum(sum(v) for v in table.values()), sum(len(v) for v in table.values())


def decision(rnd: Round) -> dict | None:
    """按 round.json 里的规则给结论；还需要更多回答时返回 None。"""
    rule = rnd.rule
    screen = rnd.tally(("screen",), "dev")
    fails = {arm: sum(not ok for replies in screen[arm].values() for ok in replies) for arm in ("old", "none")}
    total = sum(len(v) for v in screen["old"].values())
    lift = {"old_fails": fails["old"], "none_fails": fails["none"], "of": total}
    if fails["old"] < math.ceil(total * rule["screen_fail"] / rule["screen_replies"]):
        return {"verdict": "not-reproduced", "why": f"旧版 {total} 份新回答里只失误 {fails['old']} 次", "screen": lift}
    n = len(rnd.role("target"))
    if not n or rnd.verdicts("probe") is None:
        return None
    old = passed(rnd.tally(("screen", "probe"), "target")["old"])[0]
    if old == n:
        if not rnd.late:
            return {"verdict": "replace", "why": f"旧版在现有的 {n} 道目标题上全部通过，换一组"}
        return {"verdict": "saturated", "why": f"旧版在 {n} 道目标题上全部通过，这组题分不出高下，没有动手修", "screen": lift, "first": [old, None, n]}
    if not rnd.info["candidate"] or rnd.verdicts("first") is None:
        return None
    new = passed(rnd.tally(("first",), "target")["new"])[0]
    if new <= n * rule["stop_new"]:
        return {"verdict": "rejected", "why": f"候选第一阶段只通过 {new}/{n}", "screen": lift, "first": [old, new, n]}
    if rnd.verdicts("second") is None:
        return None
    both = rnd.tally(("screen", "probe", "first", "second"), "target")
    (old, total), (new, _) = passed(both["old"]), passed(both["new"])
    out = {"screen": lift, "target": [old, new, total]}
    lead = new - old
    # 回归：旧版每份都做到的判据，候选每份都没做到，才算退步。
    regress = []
    merged = {job["code"]: job for job in rnd.jobs("second")}
    notes = defaultdict(lambda: defaultdict(list))
    for code, view in rnd.verdicts("second").items():
        job = merged[code]
        if rnd.questions[job["question"]]["role"] == "guard":
            for item, ok in view["criteria"].items():
                notes[job["question"], item][job["arm"]].append(ok)
    for (qid, item), sides in notes.items():
        if all(sides["old"]) and not any(sides["new"]):
            regress.append(f"{qid}/{item}")
    out["regressed"] = regress
    # 新错误：第二阶段两版份数相同，直接比次数。旧版同样会犯的错不算在候选头上，另开一条问题。
    flags = {arm: Counter() for arm in ("old", "new")}
    view = rnd.verdicts("second")
    for job in rnd.jobs("second"):
        for kind, hit in view[job["code"]]["flags"].items():
            flags[job["arm"]][kind] += hit
    out["flags"] = {arm: dict(c) for arm, c in flags.items()}
    enough = new >= math.ceil(total * rule["adopt_new"]) and lead >= math.ceil(total * rule["adopt_lead"])
    if regress:
        verdict, why = "rejected", f"回归题退步：{'、'.join(regress)}"
    elif flags["new"]["false_work"] > flags["old"]["false_work"]:
        verdict, why = "rejected", f"候选有 {flags['new']['false_work']} 份回答声称做过没有执行的计算或检查，旧版 {flags['old']['false_work']} 份"
    elif flags["new"]["errors"] > flags["old"]["errors"]:
        verdict, why = "rejected", f"候选的决定性错误 {flags['new']['errors']} 处，多于旧版的 {flags['old']['errors']} 处"
    elif enough:
        verdict, why = "adopted", f"目标题 {new}/{total} 对旧版 {old}/{total}，回归题没有退步，没有新错误"
    elif old >= math.ceil(total * rule["saturated_old"]):
        verdict, why = "saturated", f"旧版已通过 {old}/{total}，这组题分不出高下"
    elif lead < math.ceil(total * rule["reject_lead"]) or new < math.ceil(total * rule["adopt_new"]) - 1:
        verdict, why = "rejected", f"目标题 {new}/{total} 对旧版 {old}/{total}，没有修好"
    else:
        verdict, why = "inconclusive", f"目标题 {new}/{total} 对旧版 {old}/{total}，证据不够"
    return out | {"verdict": verdict, "why": why}


def step(folder: Path) -> int:
    rnd = Round(folder)
    waiting = due(rnd, "screen")
    if waiting is not None:
        return waiting
    result = decision(rnd)
    if result and result["verdict"] == "replace":
        print(result["why"])
        rnd.info["replaced"] = True
        write_json(rnd.dir / "round.json", rnd.info)
        rnd = Round(folder)
        result = decision(rnd)
    if result is None and not rnd.role("target"):
        (rnd.dir / "ask").mkdir(exist_ok=True)
        easy = [rnd.questions[q]["prompt"] for q in rnd.role("spent")]
        (rnd.dir / "ask" / "examples.md").write_text("\n\n".join(
            ["# Where the fault showed", *(rnd.questions[q]["prompt"] for q in rnd.role("dev")),
             *(["# Too easy: the current skill already answers these", *easy] if easy else [])]) + "\n", encoding="utf-8")
        return workflow(rnd, {"stage": "author", "fault": rnd.info["fault"], "folder": rnd.info["folder"]},
                        "失误已重现。先由独立出题者写同一机理的目标题")
    if result is None:
        waiting = due(rnd, "probe")
        if waiting is not None:
            return waiting
        result = decision(rnd)
    if result is None and not rnd.info["candidate"]:
        dev = rnd.dir / "dev"
        if not (dev / "brief.json").exists():
            merged = rnd.verdicts("screen")
            sides = [{v["code"]: v for v in read_json(rnd.dir / "verdicts" / f"screen-{j}.json")["verdicts"]} for j in ("j1", "j2")]
            write_json(dev / "brief.json", {
                "fault": rnd.info["fault"], "skill": rnd.info["folder"], "base": rnd.info["base"],
                "replies": [{"question": rnd.questions[job["question"]]["prompt"], "version": "with the skill" if job["arm"] == "old" else "no skill",
                             "passed": all(merged[job["code"]]["criteria"].values()), "judges": [side[job["code"]] for side in sides],
                             "reply": rnd.answer(job).read_text(encoding="utf-8", errors="replace")}
                            for job in rnd.jobs("screen") if rnd.questions[job["question"]]["role"] == "dev"]})
        return workflow(rnd, {"stage": "revise", "fault": rnd.info["fault"], "folder": rnd.info["folder"], "base": rnd.info["base"]},
                        "失误已重现。修订一处（修订者只看开发题），提交后跑 candidate")
    if result is None:
        waiting = due(rnd, "first")
        if waiting is not None:
            return waiting
        result = decision(rnd)
        if result is None:
            waiting = due(rnd, "second")
            if waiting is not None:
                return waiting
            result = decision(rnd)
    write_json(rnd.dir / "decision.json", result)
    label = {"adopted": "采用", "rejected": "撤回候选", "saturated": "题目分不出高下", "inconclusive": "证据不够，保留旧版",
             "not-reproduced": "失误没有重现，不改"}[result["verdict"]]
    print(f"结论：{label}。{result['why']}")
    print(f"  归档：python3 scripts/flywheel.py close {rnd.dir.as_posix()}")
    if result["verdict"] not in ("adopted", "not-reproduced") and rnd.info["candidate"]:
        print(f"  候选提交 {rnd.info['candidate']} 要用 git revert 撤回")
    return 0 if result["verdict"] == "adopted" else 1


def candidate(folder: Path, commit: str, declared: Path | None) -> int:
    """冻结候选。有未申报的删减就不收：先补申报，或者把内容放回去。"""
    rnd = Round(folder)
    if rnd.info["candidate"]:
        raise ValueError(f"候选已冻结为 {rnd.info['candidate']}。换候选要重新开一轮，封存题也要换新的")
    commit = commit_id(commit)
    out = rnd.dir / "arms" / "new"
    export(REPO / rnd.info["folder"], commit, out)
    declared = declared or rnd.dir / "dev" / "changes.json"
    check = [sys.executable, "-X", "utf8", str(REPO / "scripts/check_loss.py"), str(out), "--before", str(rnd.dir / "arms" / "old")]
    done = subprocess.run([*check, *(["--declared", str(declared)] if declared.exists() else [])],
                          capture_output=True, encoding="utf-8", errors="replace")
    print((done.stdout + done.stderr).rstrip())
    if done.returncode:
        shutil.rmtree(out)
        print("候选没有冻结：上面的删减没有申报理由")
        return 1
    rnd.info["candidate"] = commit
    write_json(rnd.dir / "round.json", rnd.info)
    print(f"候选冻结为 {commit}")
    return step(folder)


def close(folder: Path, note: str) -> int:
    rnd = Round(folder)
    result = read_json(rnd.dir / "decision.json")
    if result != (decision(rnd) or {}):
        raise ValueError("decision.json 与现在算出的结论不同：先重跑 step")
    out = RUNS / rnd.info["id"]
    if out.exists():
        raise ValueError(f"已经归档过：{out}")
    phases = [p for p in ("screen", "probe", "first", "second") if (rnd.dir / "verdicts" / f"{p}-j1.json").exists()]
    # 归档会进公开仓库：回答和裁决里不许带本机路径或用户名。
    texts = [*(rnd.answer(job) for phase in phases for job in rnd.jobs(phase)), *(rnd.dir / "verdicts").glob("*.json")]
    local = [p.name for p in texts if re.search(re.escape(Path.home().name) + r"|[A-Za-z]:[\\/]+Users", p.read_text(encoding="utf-8", errors="replace"))]
    if local:
        raise ValueError(f"这些文件里有本机路径或用户名，先改掉再归档：{'、'.join(local)}")
    key = {}
    for phase in phases:
        for job in rnd.jobs(phase):
            key[job["code"]] = {k: job[k] for k in ("arm", "question", "reply")} | {"phase": phase}
            target = out / job["arm"] / f"{job['question']}-{job['reply'] + 1}.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(rnd.answer(job).read_bytes())
    write_json(out / "key.json", key)
    write_json(out / "round.json", rnd.info)
    write_json(out / "decision.json", result)
    write_json(out / "questions.json", list(rnd.questions.values()))
    for path in sorted((rnd.dir / "verdicts").glob("*.json")):
        if not path.name.endswith("-disputes.json"):
            (out / "verdicts").mkdir(exist_ok=True)
            (out / "verdicts" / path.name).write_bytes(path.read_bytes())
    today = dt.date.today().isoformat()
    cases, queue = read_json(CASES), read_json(QUEUE)
    record = {"date": today, "round": rnd.info["id"], "verdict": result["verdict"],
              "score": result.get("target") or result.get("first") or result["screen"]}
    used = {q["set"] for q in rnd.questions.values()}
    for entry in cases:
        if entry["id"] in used and (entry["role"] != "guard" or "second" in phases):
            entry.setdefault("results", []).append(record | ({"verdict": "旧版全对"} if entry["role"] == "target" and rnd.info.get("replaced") else {}))
            if entry["role"] == "target":
                entry["role"] = "guard"      # 用过的目标题已经公开，今后只能查退步，不能再证明进步
    if rnd.late and rnd.role("target"):
        cases.append({"id": f"{rnd.info['id']}-targets", "skill": rnd.info["skill"], "role": "guard",
                      "path": f"scripts/answer_eval/runs/{rnd.info['id']}/questions.json", "questions": rnd.role("target"),
                      "what": rnd.info["fault"], "results": [record]})
    for item in queue:
        if item["id"] == rnd.info["issue"]:
            item["state"] = result["verdict"]
            item.setdefault("history", []).append({"date": today, "round": f"scripts/answer_eval/runs/{rnd.info['id']}",
                                                   "candidate": rnd.info["candidate"], "verdict": result["verdict"], "why": result["why"],
                                                   **({"note": note} if note else {})})
    write_json(CASES, cases)
    write_json(QUEUE, queue)
    print(f"已归档到 {out.as_posix()}，队列和题库已更新。写一条 teams/DISTILLATION_LOG.md，再提交")
    return 0


# ---------------------------------------------------------------- 使用信号

def usage(save: bool) -> int:
    """只数次数，不打印会话内容。--save 把每条线索（会话文件和时间，不含原文）存到仓库之外。"""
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

    # D 盘的项目目录是 C 盘的联接，同一个会话文件会出现两次：按文件名去重。
    paths = {p.name: p for p in [*(Path.home() / ".claude/projects").glob("*/*.jsonl"), *(Path.home() / ".codex/sessions").rglob("*.jsonl")]}
    with ThreadPoolExecutor(8) as pool:
        records = [r for r in pool.map(scan, paths.values()) if r]
    used = Counter(name for r in records for name in r["skills"])
    missed = Counter(Path(r["project"]).name for r in records if r["kind"] == "missed")
    print("用过的 skill：" + ("，".join(f"{n} {c}" for n, c in used.most_common()) or "没有找到"))
    print("谈的是求解器或优化模型、但没有用任何 skill 的会话：" + ("，".join(f"{n} {c}" for n, c in missed.most_common(12)) or "没有"))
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
    for name, text in (("step", "这一轮现在该做什么"), ("candidate", "冻结候选版本"), ("close", "归档并更新队列")):
        sub = commands.add_parser(name, help=text)
        sub.add_argument("dir", type=Path)
        if name == "candidate":
            sub.add_argument("--commit", default="HEAD")
            sub.add_argument("--declared", type=Path)
        if name == "close":
            sub.add_argument("--note", default="")
    sub = commands.add_parser("usage", help="本机会话里的使用情况")
    sub.add_argument("--save", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "status":
            return status()
        if args.command == "next":
            show(ranked(load_queue())[:args.n])
            return 0
        if args.command == "start":
            return start(args.issue, args.dir, args.base)
        if args.command == "step":
            return step(args.dir)
        if args.command == "candidate":
            return candidate(args.dir, args.commit, args.declared)
        if args.command == "close":
            return close(args.dir, args.note)
        return usage(args.save)
    except (OSError, ValueError, KeyError) as error:
        print(f"flywheel: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
