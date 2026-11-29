#!/usr/bin/env python3
"""
各 skill 的触发词不许撞车：同一句点名被两个 skill 认领时，Claude Code 选中哪一个说不准（2026-11-29 的评审发现
"DFO team"、"nonlinear team"、"ask the team"、"convene the roundtable" 各被两三个 skill 认领）。

做法：读每个 SKILL.md 的 front matter description，找触发句——英文 "Triggers:" / "triggers (" 起、到引号外的第一个
句号为止；中文「触发词：」「触发：」起、到引号外的第一个「。」为止——取其中每个引号里的短语（"…"、“…”、「…」），
规整（不分大小写、空白合并、去掉首尾标点）后比较。同一短语出现在两个不同 name 的 skill 里 → ✗。
触发句以外的引号（例如「Not for "<team> roundtable"」、「点名「DFO team」时由 optimization-lead 先问」）不算触发词。

用法:
    python3 scripts/check_triggers.py [路径 …]        默认：product teams .claude/skills（仓库根目录下）
    python3 scripts/check_triggers.py --installed     查 ~/.claude/skills 里装好的副本
    python3 scripts/check_triggers.py --list          另列出每个 skill 的触发短语
退出码：有撞车 1；路径不存在 2；否则 0。没有触发句的 skill 只提示（—），不判错。
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT = ["product", "teams", ".claude/skills"]
TRIGGER_START = re.compile(r"(?:\bTriggers?\b|\btriggers?\b)\s*(?::|\()|触发词?\s*[:：]")
QUOTES = {'"': '"', "“": "”", "「": "」"}


def description(text: str) -> str:
    m = re.match(r"---[ \t]*\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return ""
    fm = m.group(1)
    block = re.search(r"^description:[ \t]*[|>][-+]?[ \t]*\r?\n((?:[ \t]+.*(?:\r?\n|$)|[ \t]*\r?\n)+)", fm, re.M)
    if block:
        return " ".join(line.strip() for line in block.group(1).splitlines()).strip()
    inline = re.search(r"^description:[ \t]*(.+)$", fm, re.M)
    return inline.group(1).strip().strip("'\"") if inline else ""


def name_of(text: str, path: Path) -> str:
    m = re.search(r"^name:[ \t]*(\S+)", text, re.M)
    return m.group(1).strip("'\"") if m else path.parent.name


def trigger_phrases(desc: str) -> list[str]:
    """触发句里的引号短语；一个描述可以有几处触发句（英文一处、中文一处）。"""
    out = []
    for start in TRIGGER_START.finditer(desc):
        i, close, cur = start.end(), None, []
        while i < len(desc):
            ch = desc[i]
            if close:
                if ch == close:
                    out.append("".join(cur))
                    close, cur = None, []
                else:
                    cur.append(ch)
            elif ch in QUOTES:
                close = QUOTES[ch]
            elif ch == "。" or (ch == "." and (i + 1 == len(desc) or desc[i + 1].isspace())):
                break
            i += 1
    return out


def norm(phrase: str) -> str:
    p = re.sub(r"\s+", " ", phrase.replace("　", " ")).strip().casefold()
    return p.strip(" .,;:!?，。；：！？…")


def scan(paths: list[Path]) -> list[Path]:
    files = []
    for p in paths:
        if p.is_file() and p.name == "SKILL.md":
            files.append(p)
        elif p.is_dir():
            files += sorted(x for x in p.rglob("SKILL.md") if "/private/" not in x.as_posix()
                            and "/references/" not in x.as_posix())
    return files


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    ap = argparse.ArgumentParser(description="各 skill 的触发词不许撞车", formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*", help="SKILL.md 或目录（默认 product teams .claude/skills）")
    ap.add_argument("--installed", action="store_true", help="查 ~/.claude/skills 里装好的副本")
    ap.add_argument("--list", action="store_true", help="列出每个 skill 的触发短语")
    a = ap.parse_args()
    if a.installed:
        targets = [Path.home() / ".claude/skills"]
    elif a.paths:
        targets = [Path(p) for p in a.paths]
    else:
        targets = [ROOT / d for d in DEFAULT]
    missing = [t for t in targets if not t.exists()]
    if missing and (a.paths or a.installed):
        for t in missing:
            print(f"❌ no such path: {t}")
        sys.exit(2)
    targets = [t for t in targets if t.exists()]
    owners: dict[str, dict[str, str]] = {}
    no_trigger, n_skills = [], 0
    for f in scan(targets):
        text = f.read_text(encoding="utf-8", errors="replace")
        desc = description(text)
        if not desc:
            continue
        n_skills += 1
        skill = name_of(text, f)
        phrases = trigger_phrases(desc)
        if not phrases:
            no_trigger.append(skill)
        if a.list:
            print(f"  {skill}: " + (", ".join(phrases) or "—"))
        for ph in phrases:
            k = norm(ph)
            if k:
                owners.setdefault(k, {}).setdefault(skill, ph)
    clashes = {k: v for k, v in owners.items() if len(v) > 1}
    for k, v in sorted(clashes.items()):
        print(f"  ✗ \"{k}\" is claimed by {len(v)} skills: {', '.join(sorted(v))}")
    if no_trigger:
        print(f"  — no trigger sentence: {', '.join(sorted(set(no_trigger)))}")
    mark = "❌" if clashes else "✅"
    print(f"{mark} {n_skills} skills, {len(owners)} trigger phrases" + (f", {len(clashes)} claimed twice" if clashes else
                                                                          ", each claimed by one skill"))
    sys.exit(1 if clashes else 0)


if __name__ == "__main__":
    main()
