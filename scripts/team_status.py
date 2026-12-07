#!/usr/bin/env python3
"""
研究团队（多位研究者的研究Skill + 圆桌）的进度与覆盖统计。

读 <团队目录>/team.json（没有时自动找成员目录：含 references/research/ 或 SKILL.md 带 type: research-craft 的子目录），
对每位成员报告流水线走到了哪一步，并输出深读的精确覆盖表（与 DEEP-READING.md / README 诚实边界里的表同格式）。

进度列:
    base      SKILL.md 是否存在 + quality_check.py 结果（如 12/12）
    notes     references/research/01–06 调研笔记有几份
    works     publications/works.json 条目数（Scholar 行 / 去重后的研究作品；书的开放部分 B### 另计）
    index     papers/INDEX.md 的研究作品行数 · 其中有开放全文（txt）的 · 索引是否完整（= 去重后的研究作品数，✓/✗）
    cards     卡片批次文件数 · 卡片数 · 摘录数 · INDEX 里还没读的行（Read 列为 —，不含 skip）
    synth     07 / 08 / 09 / technique-catalog 是否存在
    stage     推断的当前阶段（T0 骨架 → T1 基础Skill → T3.1 发表列表 → T3.2 全文 → T3.5 卡片 → T3.6 汇总；
              汇总后 SKILL.md 超过 --max-words 时提示迁移布局或移出记录，布局取代 T3.7。
              词数不算 Answer Standard 一节，与 answer_standard.py --words 的第一列相同）
    next      下一步该跑什么（团队层：T2 看圆桌里还有没有标 T2 的 TODO；T3.8 看 DEEP-READING.md 的覆盖表是否等于 --coverage）

覆盖表（--coverage）:
    Scholar rows · Distinct works indexed · Open full text · Read in full · Read in part · Abstract only ·
    Metadata only (incl. unreadable) · Skipped · Book material carded · Quotes verified
    B### 行（书的开放部分：目录、勘误、增补、书评、前言）只计入 Book material 列，不计入研究作品各列。
    T### 行（演讲录像，acquire_talks.py 取字幕）也不计入研究作品各列：团队里有 T 行时，覆盖表在 Book material 之后
    多一列 Talks carded（读过全文或部分的 / T 行数），五列摘要多一列 Talks carded，进度表的 Works 一格多写
    「+ N talks」，--json 多 talk_rows、talks_carded、talk_unread 三个键；没有 T 行时输出与以前逐字节相同。
    还没读的 T 行计入 unread（未读行）。

五列摘要（--coverage --short）: 团队 README 诚实边界里的那张小表，每格都由上面的全表相加，不用手算:
    Researcher（team.json 的 surname）· Works indexed · Read in full / in part ·
    Abstract or metadata only (incl. unreadable) = Abstract only + Metadata only · Skipped
    没有 Total 行；README 与 DEEP-READING.md 的数字因此永远一致。

客座（team.json 的 guests：别队的单个成员坐进本队，见 new_team.py「客座」）:
    进度表、覆盖表、五列摘要都只算本队成员（客座的数字在他 home 队的 DEEP-READING.md 里，不在两个团队里各算一次）。
    有客座时默认输出的最后（覆盖表之后）多一节 Guests：每位一行 slug · home · 进度（T0 scaffold / T1 base skill /
    cards present；解析不了时 not resolvable: <原因>）· 在 product/<home>/DEEP-READING.md 里读（解析得了的才写这一句）；--json 多一个 guests 列表
    [{slug, home, stage}]。home 队到团队目录绝对路径的上级里找（new_team.teams_root，不跟随链接；在团队目录里跑
    team_status.py . 也对）。
    guests 形状不对时不崩：不是列表就一项不列，slug 不是字符串的项不列，其余每一项照列（形状问题、home 是本队、
    slug 也是本队成员都写成 not resolvable 的原因；home 缺或不是字符串时那一行不写 home，--json 里 home 为 null）；
    stderr 提示 team_check.py 的 team.json 一项会报的那几句。
    没有 guests 时输出与以前逐字节相同。没有 team.json 时的目录推断找不到客座。

选座资料（--cards）:
    圆桌主持人选座时只读每位入座者的 ## Roundtable Card（本队成员、guests 的客座、guest_teams 整队入座的各队成员）。
    每张卡一行：词数（按空白分词，标题行不算）、是否超过模板的约 350 词目标（只提示，不判错），最后一行是这张圆桌
    选座时要读的总词数。卡片缺失的写 missing。2026-11-29 的评审：30 张卡里 25 张超过 350 词，理事会入围卡合计约 1.1 万词。

用法:
    python3 team_status.py <团队目录> [--coverage [--short]] [--cards] [--json] [--no-quality] [--max-words N]

示例:
    python3 scripts/team_status.py product/dfo-team
    python3 scripts/team_status.py product/dfo-team --coverage      # 可直接贴进 DEEP-READING.md 的 Coverage 表
    python3 scripts/team_status.py product/dfo-team --coverage --short   # 可直接贴进团队 README 诚实边界的五列摘要

输出:
    默认 markdown（进度表；加 --coverage 只输出覆盖表），--json 输出全部字段。
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from talk_markers import is_talk_id  # noqa: E402  T### 行（演讲录像）另计
READ_LEVELS = ("carded", "skimmed", "abstract", "metadata", "unreadable")

try:  # 字数预算不算 Answer Standard 一节（answer_standard.py 统一写入的标准块；2026-11-20）
    from answer_standard import budget_words
except ImportError:  # kit 单独拷走、没有 answer_standard.py 时整篇都算
    def budget_words(text: str) -> int:
        return len(text.split())


def load_members(team: Path) -> tuple[dict, list[dict]]:
    cfg_path = team / "team.json"
    if cfg_path.exists():
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        return cfg, cfg.get("members") or []
    members = []
    for d in sorted(p for p in team.iterdir() if p.is_dir()):
        skill = d / "SKILL.md"
        research = (d / "references" / "research").is_dir()
        typed = skill.exists() and re.search(r"^type:\s*research-craft", skill.read_text(encoding="utf-8", errors="replace")[:3000], re.M)
        if research or typed:
            members.append({"slug": d.name, "name": d.name})
    return {"team": team.name}, members


def index_rows(path: Path) -> list[dict]:
    """INDEX.md（acquire_fulltexts.py 的 12 列格式）→ 行字典列表。"""
    rows = []
    if not path.exists():
        return rows
    header = None
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if not cells:
            continue
        if cells[0] == "#":
            header = cells
            continue
        if header and len(cells) == len(header) and not set(cells[0]) <= {"-"}:
            rows.append(dict(zip(header, cells)))
    return rows


def quality(skill: Path) -> str:
    if not skill.exists():
        return "—"
    try:  # 子进程强制 UTF-8：Windows 控制台默认 cp1252 时 quality_check.py 打印 ✅ 会报错，这里就只剩 "?"
        out = subprocess.run([sys.executable, str(HERE / "quality_check.py"), str(skill)],
                             capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120,
                             env={**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}).stdout or ""
    except (OSError, subprocess.TimeoutExpired):
        return "?"
    m = re.findall(r"(\d+)\s*/\s*(\d+)\s*通过", out)
    return f"{m[-1][0]}/{m[-1][1]}" if m else "?"


def member_status(team: Path, m: dict, with_quality: bool, max_words: int = 13000) -> dict:
    sk = team / m["slug"]
    research = sk / "references" / "research"
    papers = sk / "references" / "sources" / "papers"
    works_path = sk / "references" / "sources" / "publications" / "works.json"
    works = json.loads(works_path.read_text(encoding="utf-8")).get("works", []) if works_path.exists() else []
    rows = index_rows(papers / "INDEX.md")
    digests = sorted((research / "cards").glob("*.digest.json")) if (research / "cards").is_dir() else []
    cards = quotes = 0
    for dj in digests:
        data = json.loads(dj.read_text(encoding="utf-8"))
        cards += len(data)
        quotes += sum(len(c.get("quotes") or []) for c in data)

    work_rows = [r for r in rows if not r.get("ID", "").startswith("B") and not is_talk_id(r.get("ID", ""))]
    talk_rows = [r for r in rows if is_talk_id(r.get("ID", "")) and r.get("Role") != "skip"]
    distinct = [w for w in works if not w.get("dup_of")]
    skill_words = budget_words((sk / "SKILL.md").read_text(encoding="utf-8")) if (sk / "SKILL.md").exists() else 0
    book_rows = [r for r in rows if r.get("ID", "").startswith("B")]
    active = [r for r in work_rows if r.get("Role") != "skip"]
    read = {k: sum(1 for r in active if r.get("Read") == k) for k in READ_LEVELS}
    st = {
        "slug": m["slug"], "name": m.get("name") or m["slug"], "surname": m.get("surname") or "",
        "skill": (sk / "SKILL.md").exists(),
        "quality": quality(sk / "SKILL.md") if with_quality else "",
        "notes": sum(1 for p in research.glob("0[1-6]-*.md")) if research.is_dir() else 0,
        "scholar_rows": sum(1 for w in works if str(w.get("id", "")).startswith("S")),
        "works": len(works), "works_distinct": len(distinct),
        "works_distinct_research": sum(1 for w in distinct if not str(w.get("id", "")).startswith("B")
                                       and not is_talk_id(w.get("id", ""))),
        "book_items": sum(1 for w in distinct if str(w.get("id", "")).startswith("B")),
        "index_exists": (papers / "INDEX.md").exists(), "skill_words": skill_words,
        "indexed": len(work_rows), "full_text": sum(1 for r in work_rows if r.get("Full text") == "txt"),
        # acquire_fulltexts.py 被 HTTP 429 打断、没查完的行（不是 no-oa）：重跑它就重试
        "ratelimited": sum(1 for r in work_rows if r.get("Full text") == "ratelimited"),
        "read_full": read["carded"], "read_part": read["skimmed"], "abstract": read["abstract"],
        "metadata": read["metadata"] + read["unreadable"], "unreadable": read["unreadable"],
        "skipped": sum(1 for r in work_rows if r.get("Role") == "skip"),
        "unread": sum(1 for r in active if r.get("Read") not in READ_LEVELS),
        "book_rows": len(book_rows), "book_carded": sum(1 for r in book_rows if r.get("Read") in ("carded", "skimmed")),
        "batches": len(digests), "cards": cards, "quotes": quotes,
        "has_07": (research / "07-paper-cards.md").exists(), "has_08": (research / "08-deep-reading-synthesis.md").exists(),
        "has_09": (research / "09-evidence-ledger.md").exists(),
        "has_catalog": (sk / "references" / "technique-catalog.md").exists(),
    }
    if talk_rows or any(is_talk_id(w.get("id", "")) for w in distinct):  # 有演讲录像时才多这几个键（没有时 --json 不变）
        st["talk_rows"] = len(talk_rows)
        st["talks_carded"] = sum(1 for r in talk_rows if r.get("Read") in ("carded", "skimmed"))
        st["talk_unread"] = sum(1 for r in talk_rows if r.get("Read") not in READ_LEVELS)
        st["unread"] += st["talk_unread"]
    st["index_complete"] = st["index_exists"] and st["indexed"] == st["works_distinct_research"]
    st["over_budget"] = st["has_08"] and skill_words > max_words
    if st["has_08"]:
        stage = f"T3.6 synthesized ({skill_words} words"
        if st["over_budget"]:
            if (sk / "layout.json").exists():
                action = "move records out per references/skill-layout.md"
            else:
                action = f"run `python3 scripts/skill_layout.py migrate --member {shlex.quote(sk.as_posix())}`"
            st["next"] = f"{action} (layout replaces T3.7)"
            stage += f" > {max_words}: {action}"
        stage += ")"
    elif st["cards"]:
        stage = f"T3.5 reading ({st['unread']} rows unread)" if st["unread"] else "T3.5 carded"
    elif st["full_text"] or st["index_exists"]:
        stage = f"T3.2 full texts ({st['full_text']} open)"
    elif st["works"]:
        stage = "T3.1 harvested"
    elif st["skill"]:
        stage = "T1 base skill"
    else:
        stage = "T0 scaffold"
    if st["ratelimited"]:
        stage += f" · ⏳ {st['ratelimited']} rate-limited (HTTP 429)"
    if not st["skill"] and stage != "T0 scaffold":
        stage += " · ⚠️ no SKILL.md (T1 missing)"
    st["stage"] = stage
    return st


def yn(b: bool) -> str:
    return "✓" if b else "·"


def team_layer_done(team: Path, cfg: dict) -> bool:
    """T2 做完：圆桌 SKILL.md 存在，且没有标给 T2（team-layer.js）的 [TODO 项。"""
    rt = team / str(cfg.get("roundtable") or "") / "SKILL.md"
    if not cfg.get("roundtable") or not rt.exists():
        return False
    return not re.search(r"\[TODO[^\]]*\(T2\)", rt.read_text(encoding="utf-8"))


def integrated(team: Path, sts: list[dict]) -> bool:
    """T3.8 做完：DEEP-READING.md 里原样有 --coverage 的整张表。"""
    dr = team / "DEEP-READING.md"
    return dr.exists() and coverage_md(sts) in dr.read_text(encoding="utf-8")


def next_step(s: dict, t2: bool, t38: bool) -> str:
    step = _next_step(s, t2, t38)
    if s.get("ratelimited"):  # 被限流、没查完的作品先重查：它们也许有开放全文
        return f"acquire_fulltexts.py again ({s['ratelimited']} rate-limited; it retries them, one member at a time), then {step}"
    return step


def _next_step(s: dict, t2: bool, t38: bool) -> str:
    stage = s["stage"]
    if stage.startswith("T0"):
        return "team-base-skills.js (T1)"
    if stage.startswith("T1"):
        return "team-layer.js with all members (T2)" if not t2 else "base tier done; deep tier: team-harvest.js (T3.1)"
    if stage.startswith("T3.1"):
        return "validate_works.py, then acquire_fulltexts.py (T3.2)"
    if stage.startswith("T3.2"):
        return "team-chase.js (T3.3), then plan_reading_batches.py --out-dir <scratch> (T3.4)"
    if s["has_08"]:
        if s["over_budget"]:
            return s["next"]
        return "done; T4 team-increment.js when new material appears" if t38 else "team-integrate.js with all members (T3.8)"
    if s["unread"]:
        return "plan_reading_batches.py --out-dir <scratch>, then team-read.js (next round)"
    return "team-synthesize.js (T3.6)"


def _new_team():
    """new_team（resolve_guests 读 home 队的 team.json）：只有带客座的团队才用到，按需导入。"""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import new_team
    return new_team


def guest_status(team: Path, cfg: dict) -> list[dict]:
    """team.json 的 guests：每位一项 {slug, home, stage}。stage 是他在 home 队走到哪（new_team.guest_stage），
    解析不了时是 "not resolvable: <原因>"（new_team.guest_reasons；形状不对的项也按它报的原因）。home 不是字符串时
    记为 None。客座的流水线在 home 队跑，这里只报，不算进本队的表。home 队到团队目录绝对路径的上级里找
    （new_team.teams_root：不跟随链接；在团队目录里跑 team_status.py . 也对）。
    本脚本不跑 load_config：guests 形状不对时不崩（new_team.guest_entries：slug 不是字符串的项不列，guests 不是列表时
    一项不列，其余每一项照列），在 stderr 提示 load_config 的那几句。"""
    new_team = _new_team()
    for e in new_team.guest_shape_errors(cfg):
        print(f"⚠️ {(team / 'team.json').as_posix()}: {e}（team_check.py 的 team.json 一项会判 ✗；Guests 照列 slug 是字符串"
              f"的每一项，解析不了的写原因，其余不列）", file=sys.stderr)
    root = new_team.teams_root(team)
    resolved = {g["slug"]: g for g in new_team.resolve_guests(cfg, root)[0]}
    why = new_team.guest_reasons(cfg, root)
    out = []
    for g in new_team.guest_entries(cfg):
        slug, home = g["slug"], g.get("home")
        stage = new_team.guest_stage(resolved[slug]) if slug in resolved else \
            f"not resolvable: {why.get(slug, 'see team_check.py')}"
        out.append({"slug": slug, "home": home if isinstance(home, str) else None, "stage": stage})
    return out


def guests_md(team: Path, guests: list[dict]) -> str:
    """默认输出最后的 Guests 一节（覆盖表之后）。home 不能当文件夹名（缺、不是字符串、带 ..）的项不写 home；
    解析不了的项不写 "read in"（那队的 DEEP-READING.md 不一定在，home 也可能就是本队）。"""
    new_team = _new_team()
    out = ["## Guests", "",
           "Seated from other teams; their pipeline (T1, T3, T4) runs in the home team and their coverage is not counted here."]
    for g in guests:
        home = g["home"]
        line = f"- {g['slug']}"
        if isinstance(home, str) and new_team.SAFE_SLUG_RE.match(home) and ".." not in home:
            line += f" · home {home}"
        line += f" · {g['stage']}"
        if not g["stage"].startswith("not resolvable"):
            line += f" · read in {new_team.display(new_team.teams_root(team) / home / 'DEEP-READING.md')}"
        out.append(line)
    return "\n".join(out)


def progress_md(team: str, sts: list[dict], t2: bool = False, t38: bool = False) -> str:
    out = [f"## {team} · progress", "",
           "| Member | Stage | Base skill | Notes 01–06 | Works (Scholar / distinct) | Indexed · txt | Batches · cards · quotes | Unread rows | 07 · 08 · 09 · catalog | Next |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for s in sts:
        base = (s["quality"] or "✓") if s["skill"] else "—"
        works = f"{s['scholar_rows']} / {s['works_distinct_research']}" + (f" + {s['book_items']} book item{'' if s['book_items'] == 1 else 's'}" if s["book_items"] else "")
        if s.get("talk_rows"):
            works += f" + {s['talk_rows']} talk{'' if s['talk_rows'] == 1 else 's'}"
        idx = f"{s['indexed']} {'✓' if s['index_complete'] else '✗'} · {s['full_text']}" if s["index_exists"] else "— · —"
        out.append(f"| {s['name']} | {s['stage']} | {base} | {s['notes']}/6 | {works} | "
                   f"{idx} | {s['batches']} · {s['cards']} · {s['quotes']} | {s['unread']} | "
                   f"{yn(s['has_07'])} {yn(s['has_08'])} {yn(s['has_09'])} {yn(s['has_catalog'])} | {s['next']} |")
    out += ["", "Indexed ✓ = INDEX.md has one row per distinct research work of works.json (the T3.2 gate); book items (B###) are "
            "listed in INDEX.md too but counted apart. "
            f"Team layer (T2): {'✓' if t2 else '·'} · coverage in DEEP-READING.md matches --coverage (T3.8): {'✓' if t38 else '·'}"]
    return "\n".join(out)


COV_COLS = [("scholar_rows", "Scholar rows"), ("indexed", "Distinct works indexed"), ("full_text", "Open full text"),
            ("read_full", "Read in full"), ("read_part", "Read in part"), ("abstract", "Abstract only"),
            ("metadata", "Metadata only (incl. unreadable)"), ("skipped", "Skipped (not the author's / non-research)"),
            ("book_carded", "Book material carded"), ("quotes", "Quotes verified")]


def cov_cols(sts: list[dict]) -> list[tuple[str, str]]:
    """覆盖表的列：团队里有演讲录像（T 行）时在 Book material 之后多一列 Talks carded（读过的 / 行数）。"""
    if not any(s.get("talk_rows") for s in sts):
        return COV_COLS
    i = [k for k, _ in COV_COLS].index("book_carded") + 1
    return COV_COLS[:i] + [("talks_cell", "Talks carded")] + COV_COLS[i:]


def talks_cell(s: dict) -> str:
    return f"{s.get('talks_carded', 0)} / {s.get('talk_rows', 0)}"


def coverage_md(sts: list[dict]) -> str:
    cols = cov_cols(sts)
    for s in sts:
        s["talks_cell"] = talks_cell(s)
    tot = {"talks_carded": sum(s.get("talks_carded", 0) for s in sts), "talk_rows": sum(s.get("talk_rows", 0) for s in sts)}
    out = ["| Researcher | " + " | ".join(t for _, t in cols) + " |", "|---" * (len(cols) + 1) + "|"]
    for s in sts:
        out.append(f"| {s['name']} | " + " | ".join(str(s[k]) for k, _ in cols) + " |")
    out.append("| **Total** | " + " | ".join(talks_cell(tot) if k == "talks_cell" else str(sum(s[k] for s in sts))
                                           for k, _ in cols) + " |")
    for s in sts:
        s.pop("talks_cell", None)
    unread = sum(s["unread"] for s in sts)
    if unread:
        out.append("")
        out.append(f"⚠️ {unread} indexed works have no card yet (Read column empty); the table is not final.")
    return "\n".join(out)


SHORT_COLS = [("Works indexed", lambda s: str(s["indexed"])),
              ("Read in full / in part", lambda s: f"{s['read_full']} / {s['read_part']}"),
              ("Abstract or metadata only (incl. unreadable)", lambda s: str(s["abstract"] + s["metadata"])),
              ("Skipped (not the author's, or not research)", lambda s: str(s["skipped"]))]


def coverage_short_md(sts: list[dict]) -> str:
    """团队 README 的五列摘要：每格由 coverage_md 的全表相加得到（姓用 team.json 的 surname）。"""
    cols = SHORT_COLS + ([("Talks carded", talks_cell)] if any(s.get("talk_rows") for s in sts) else [])
    out = ["| Researcher | " + " | ".join(t for t, _ in cols) + " |", "|---" * (len(cols) + 1) + "|"]
    for s in sts:
        out.append(f"| {s['surname'] or s['name']} | " + " | ".join(f(s) for _, f in cols) + " |")
    unread = sum(s["unread"] for s in sts)
    if unread:
        out.append("")
        out.append(f"⚠️ {unread} indexed works have no card yet (Read column empty); the table is not final.")
    return "\n".join(out)


CARD_TARGET = 350  # 模板与 team-layer.js 的卡片目标（约 350 词）


def card_words(skill: Path) -> int | None:
    """SKILL.md 里 ## Roundtable Card 一节的词数（标题行不算，到下一个 ## 为止）；没有这一节 → None。"""
    if not skill.exists():
        return None
    m = re.search(r"^## Roundtable Card[^\n]*\n(.*?)(?=^## |\Z)", skill.read_text(encoding="utf-8"), re.M | re.S)
    return len(m.group(1).split()) if m else None


def seat_dirs(team: Path, cfg: dict, members: list[dict]) -> list[tuple[str, Path]]:
    """圆桌选座时读卡的每个座位：本队成员、guests 的客座、guest_teams 各队的成员（同级团队目录里找）。"""
    root = team.resolve().parent
    seats = [(m["slug"], team / m["slug"]) for m in members]
    for g in cfg.get("guests") or []:
        if isinstance(g, dict) and isinstance(g.get("slug"), str) and isinstance(g.get("home"), str):
            seats.append((f"{g['slug']} (guest, {g['home']})", root / g["home"] / g["slug"]))
    for gt in cfg.get("guest_teams") or []:
        tj = root / str(gt) / "team.json"
        try:
            gm = json.loads(tj.read_text(encoding="utf-8")).get("members") or []
        except (OSError, ValueError):
            seats.append((f"{gt} (team.json unreadable)", root / str(gt) / "-"))
            continue
        seats += [(f"{m['slug']} ({gt})", root / str(gt) / m["slug"]) for m in gm if isinstance(m, dict) and m.get("slug")]
    return seats


def cards_md(team: Path, cfg: dict, members: list[dict]) -> str:
    rows, total, over, missing = [], 0, 0, 0
    for label, d in seat_dirs(team, cfg, members):
        n = card_words(d / "SKILL.md")
        if n is None:
            missing += 1
            rows.append(f"| {label} | missing | |")
            continue
        total += n
        over += n > CARD_TARGET
        rows.append(f"| {label} | {n} | {'over ' + str(CARD_TARGET) if n > CARD_TARGET else ''} |")
    head = ["| Seat | Roundtable Card words | |", "|---|---|---|"]
    tail = (f"\n{len(rows)} seats · {total} words of Roundtable Cards to read for seating · {over} over the "
            f"~{CARD_TARGET}-word target" + (f" · {missing} without a card" if missing else ""))
    return "\n".join(head + rows) + tail


def main():
    for _s in (sys.stdout, sys.stderr):  # Windows: the console / redirected output defaults to cp1252; the table prints ✓
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="研究团队进度与深读覆盖统计")
    ap.add_argument("team_dir")
    ap.add_argument("--coverage", action="store_true", help="只输出覆盖表（markdown）")
    ap.add_argument("--short", action="store_true", help="与 --coverage 一起用：团队 README 的五列摘要（由全表相加）")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--cards", action="store_true", help="只输出选座资料：每位入座者 Roundtable Card 的词数与总量")
    ap.add_argument("--no-quality", action="store_true", help="不跑 quality_check.py（更快）")
    ap.add_argument("--max-words", type=int, default=13000, help="汇总后 SKILL.md（不算 Answer Standard 一节）超过这个词数就提示迁移布局或移出记录（默认 13000）")
    a = ap.parse_args()
    if a.short and not a.coverage:
        ap.error("--short goes with --coverage")
    team = Path(a.team_dir)
    if not team.is_dir():
        sys.exit(f"❌ 不是目录：{team}")
    cfg, members = load_members(team)
    if not members:
        sys.exit(f"❌ {team} 里没有找到成员（缺 team.json，也没有含 references/research/ 的子目录）")
    if a.cards:
        print(cards_md(team, cfg, members))
        return
    sts = [member_status(team, m, not (a.no_quality or a.coverage or a.json), a.max_words) for m in members]
    t2, t38 = team_layer_done(team, cfg), integrated(team, sts)
    for s in sts:
        s["next"] = next_step(s, t2, t38)
    guests = guest_status(team, cfg) if "guests" in cfg and (a.json or not a.coverage) else []  # 覆盖表只算成员
    if a.json:
        out = {"team": cfg.get("team", team.name), "team_layer_done": t2, "integrated": t38, "members": sts}
        if guests:
            out["guests"] = guests
        print(json.dumps(out, ensure_ascii=False, indent=1))
    elif a.coverage:
        print(coverage_short_md(sts) if a.short else coverage_md(sts))
    else:
        print(progress_md(cfg.get("title") or cfg.get("team") or team.name, sts, t2, t38))
        print()
        print(coverage_md(sts))
        if guests:  # 客座一节放在最后：进度表与覆盖表照旧挨着（没有客座时输出逐字节不变）
            print()
            print(guests_md(team, guests))


if __name__ == "__main__":
    main()
