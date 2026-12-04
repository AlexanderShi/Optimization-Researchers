#!/usr/bin/env python3
"""
找一位研究者的演讲录像候选（研究Skill · 深读档 talk 清单的第一步；要联网，不花 token）。

论文有 Scholar / DBLP 的完整列表（works.json），演讲没有。本脚本用 yt-dlp 的 YouTube 搜索按几种问法搜姓名，
合并去重，标出标题里有没有他的姓、是否已在 works.json 登记、是否太短，输出候选清单。它不判断讲者是谁：
搜索结果里混着别人讲他的方法、同名的人和课程录像，登记成 T 行之前要逐条核对（标题、描述、频道、活动页）——
team-increment.js 的 find agent（args.find 含 "talks"）或操作者做这一步，见 references/research-team-playbook.md。

YouTube 之外的录像库（Simons Institute、IPAM、Fields、BIRS、ICERM、SLMath、INFORMS / SIAM / ISMP 的大会报告、
口述史项目、播客网站）大多也在 YouTube 上有频道；不在的，用 --query 加关键词，或由 agent 在那些网站上找。

用法:
    python3 find_talks.py <skill目录> [--name "Full Name"] [--query "额外问法"]... [--per-query 25]
                          [--min-minutes 5] [--out <scratch>/talks-<slug>.json]
默认问法: "<姓名>"、<姓名> talk、<姓名> lecture、<姓名> interview、<姓名> seminar、<姓名> keynote
姓名默认取 works.json 的 researcher（没有时用团队 team.json 里这位成员的 name）。

输出: 每个候选一行（视频 ID · 时长 · 频道 · 标题 · 命中几种问法 · 标记），--out 时另写 JSON
      {"researcher", "date", "queries", "candidates": [{id, url, title, channel, duration, description, hits,
       family_in_title, registered, short}]}
标记: registered = 视频 ID 已在 works.json 的 urls 里；name = 标题里有他的姓；short = 不到 --min-minutes 分钟。
排序: 没登记的在前，标题有姓的在前，命中问法多的在前。
退出码: 0 正常；1 找不到 yt-dlp 或 works.json；3 有问法的搜索失败（其余照常输出）。
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import acquire_talks as at  # noqa: E402  ytdlp_cmd()、run()（selftest 换掉 run，不联网）

YT_ID_RE = re.compile(r"(?:youtube\.com/(?:watch\?(?:.*&)?v=|shorts/|live/|embed/)|youtu\.be/)([A-Za-z0-9_-]{11})")
SUFFIX = re.compile(r"^(jr|sr|ii|iii|iv)\.?$", re.I)


def fold(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s or "") if not unicodedata.combining(c)).lower()


def family(name: str) -> str:
    words = [w for w in name.split() if not SUFFIX.match(w)]
    return words[-1] if words else name


def member_name(sk: Path) -> str:
    wj = sk / "references/sources/publications/works.json"
    if wj.exists():
        try:
            r = json.loads(wj.read_text(encoding="utf-8")).get("researcher")
            if r:
                return r
        except ValueError:
            pass
    tj = sk.resolve().parent / "team.json"
    if tj.exists():
        for m in json.loads(tj.read_text(encoding="utf-8")).get("members") or []:
            if m.get("slug") == sk.resolve().name:
                return m.get("name") or ""
    return ""


def registered_ids(sk: Path) -> set[str]:
    wj = sk / "references/sources/publications/works.json"
    if not wj.exists():
        return set()
    ids = set()
    for w in json.loads(wj.read_text(encoding="utf-8")).get("works") or []:
        for u in w.get("urls") or []:
            m = YT_ID_RE.search(str(u))
            if m:
                ids.add(m.group(1))
        vid = (w.get("talk") or {}).get("video_id")
        if vid:
            ids.add(vid)
    return ids


def search(cmd: list[str], query: str, n: int) -> list[dict] | None:
    try:
        r = at.run(cmd + [f"ytsearch{n}:{query}", "--flat-playlist", "-J", "--no-warnings"], timeout=240)
    except (subprocess.SubprocessError, OSError):
        return None
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout.decode("utf-8", "replace")).get("entries") or []
    except json.JSONDecodeError:
        return None


def main():
    for _s in (sys.stdout, sys.stderr):
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="用 yt-dlp 的 YouTube 搜索找一位研究者的演讲录像候选")
    ap.add_argument("skill_dir")
    ap.add_argument("--name", default="")
    ap.add_argument("--query", action="append", default=[], help="额外的问法（可重复）")
    ap.add_argument("--per-query", type=int, default=25)
    ap.add_argument("--min-minutes", type=float, default=5.0)
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    sk = Path(a.skill_dir)
    name = a.name or member_name(sk)
    if not name:
        print(f"❌ no name: give --name, or run in a member folder with works.json / team.json ({sk})")
        sys.exit(1)
    cmd = at.ytdlp_cmd()
    if cmd is None:
        print("❌ yt-dlp not found: pip install yt-dlp, install uv (uvx), or set YTDLP=\"<command>\"")
        sys.exit(1)
    fam = fold(family(name))
    queries = [f'"{name}"', f"{name} talk", f"{name} lecture", f"{name} interview", f"{name} seminar",
               f"{name} keynote"] + a.query
    have = registered_ids(sk)
    found: dict[str, dict] = {}
    failed = []
    for q in queries:
        entries = search(cmd, q, a.per_query)
        if entries is None:
            failed.append(q)
            print(f"  ⚠️ search failed: {q}")
            continue
        for e in entries:
            vid = e.get("id")
            if not vid or e.get("_type") not in (None, "url"):
                continue
            c = found.setdefault(vid, {
                "id": vid, "url": f"https://www.youtube.com/watch?v={vid}", "title": e.get("title") or "",
                "channel": e.get("channel") or e.get("uploader") or "", "duration": e.get("duration"),
                "description": (e.get("description") or "")[:400], "hits": 0})
            c["hits"] += 1
    for c in found.values():
        c["family_in_title"] = fam in fold(c["title"])
        c["registered"] = c["id"] in have
        c["short"] = bool(c["duration"]) and c["duration"] < a.min_minutes * 60
    cands = sorted(found.values(), key=lambda c: (c["registered"], not c["family_in_title"], -c["hits"], c["short"],
                                                  -(c["duration"] or 0)))
    for c in cands:
        dur = f"{int(c['duration']) // 60}:{int(c['duration']) % 60:02d}" if c["duration"] else "?"
        flags = ",".join(k for k, on in (("registered", c["registered"]), ("name", c["family_in_title"]),
                                         ("short", c["short"])) if on)
        print(f"{c['id']} | {dur:>7} | {c['channel'][:28]:28} | {c['title'][:90]} | hits {c['hits']}"
              + (f" | {flags}" if flags else ""))
    new_named = sum(1 for c in cands if not c["registered"] and c["family_in_title"] and not c["short"])
    print(f"{'⚠️' if failed else '✅'} {name}: {len(cands)} candidates from {len(queries) - len(failed)}/{len(queries)} "
          f"searches; {new_named} unregistered with the family name in the title and at least {a.min_minutes:g} min. "
          "None is verified: check the speaker of each before registering it as a T row.")
    if a.out:
        out = Path(a.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"researcher": name, "date": datetime.date.today().isoformat(), "queries": queries,
                                   "failed": failed, "candidates": cands}, ensure_ascii=False, indent=1),
                       encoding="utf-8")
        print(f"   {out}")
    sys.exit(3 if failed else 0)


if __name__ == "__main__":
    main()
