#!/usr/bin/env python3
"""
校验论文卡片里的原文摘录（研究Skill · 全文深读的质量闸门）。

读取 <skill目录>/references/research/cards/*.digest.json 中每篇论文的 quotes，
在对应全文 txt（references/sources/papers/txt/<ID>-*.txt）或 abstracts.json 里查找原文。
比较前统一：Unicode 规范化、连字（ﬁ→fi）、行末连字符断词、引号与破折号、空白。

用法:
    python3 verify_card_quotes.py <skill目录> [--show N] [--time-slack 90]

输出每张卡片的通过/失败数；失败的摘录需要改成原文或去掉引号标为转述。

演讲录像（T### 行，转写稿带 [[t M:SS]] 标记，见 talk_markers.py）:
    摘录写 {"text": "…", "t": "12:34"}。自动字幕常听错术语和人名：摘录照字幕原样抄，更正只写在方括号里
    （"we use [L-BFGS] here"），核对时方括号里的文字跳过（和省略号一样把摘录切成几段，每段都要在原文里）。
    另查 t：摘录第一段在转写稿正文里每出现一次，就看它所在那一段的时间范围（最后一段到时长为止，前后各放宽
    --time-slack 秒，默认 90），有一处包含 t 就过；没写 t、t 认不出、离得太远、字只在头部、转写稿没有 [[t]] 标记都算
    失败（TIME：…，报出最近的那一处），因为读者要按这个时间去视频里找。T 编号即使转写稿缺标记也按演讲查。
    演讲摘录全是非拉丁字母（如中文字幕）时只认逐字匹配：宽松比较只留字母数字，这时什么都比不出来。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from bisect import bisect_right
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from talk_markers import duration_seconds, fmt_time, is_talk_id, parse_time, segments  # noqa: E402


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "")
    s = re.sub(r"\[\[page \d+\]\]", " ", s)
    s = re.sub(r"\[\[t \d{1,2}(?::\d{2}){1,2}\]\]", " ", s)
    s = s.replace("\f", " ")
    s = s.replace("￾", "")                             # pdfium 的断词连字符（com￾prehensive）；真连字符的词靠宽松比较
    s = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", s)          # hyphenation at line end
    s = re.sub(r"[‐-―−]", "-", s)           # dashes/minus
    s = re.sub(r"[‘’‚‛`´]", "'", s)
    s = re.sub(r"[“”„‟]", '"', s)
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def squash(s: str) -> str:
    """更宽松的比较：只保留字母数字（公式抽取常丢空格/符号）。"""
    return re.sub(r"[^a-z0-9]+", "", s)


def main():
    for _s in (sys.stdout, sys.stderr):  # Windows: redirected output defaults to cp1252; titles carry ℓ, ε, …
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("skill_dir")
    ap.add_argument("--show", type=int, default=20)
    ap.add_argument("--time-slack", type=int, default=90, help="演讲摘录的 t 允许偏离所在段的秒数（默认 90）")
    a = ap.parse_args()

    sk = Path(a.skill_dir)
    txt_dir = sk / "references/sources/papers/txt"
    abs_path = sk / "references/sources/papers/abstracts.json"
    abstracts = json.loads(abs_path.read_text(encoding="utf-8")) if abs_path.exists() else {}
    cache: dict[str, tuple[str, str]] = {}
    talk_cache: dict[str, list | None] = {}

    def source(pid: str) -> tuple[str, str]:
        if pid not in cache:
            files = sorted(txt_dir.glob(f"{pid}-*.txt"))
            text = files[0].read_text(encoding="utf-8", errors="replace") if files else ""
            segs = segments(text)
            talk_cache[pid] = None
            if segs:
                # 演讲转写稿：规整全文 = 头部 + 各段（逐段规整、空格相连），记下每段在规整全文（和 squash 之后）里的起点，
                # 找到摘录后按起点定它在哪一段、几分几秒；头部（# 行）里的字不算摘录的出处
                pieces = [norm(text[:text.index("[[t ")])] + [norm(seg) for _, seg in segs]
                head, sq_head = len(pieces[0]) + 1, len(squash(pieces[0]))
                spans, sq_spans, pos, sq_pos = [], [], head, sq_head
                for (t, _), ns in zip(segs, pieces[1:]):
                    spans.append(pos)
                    sq_spans.append(sq_pos)
                    pos += len(ns) + 1
                    sq_pos += len(squash(ns))
                talk_cache[pid] = {"spans": spans, "sq_spans": sq_spans, "starts": [t for t, _ in segs],
                                   "head": head, "sq_head": sq_head, "dur": duration_seconds(text)}
                n = " ".join(pieces) + " " + norm(abstracts.get(pid) or "")
            else:
                n = norm(text + "\n" + (abstracts.get(pid) or ""))
            cache[pid] = (n, squash(n))
        return cache[pid]

    def windows(pid: str, hay: str, needle: str, loose: bool) -> list[tuple[int, int]]:
        """摘录第一段在转写稿正文里每一次出现所在那一段的 (开始秒数, 结束秒数)；最后一段到时长为止。"""
        tc = talk_cache[pid]
        spans = tc["sq_spans"] if loose else tc["spans"]
        starts, out = tc["starts"], []
        i = hay.find(needle, tc["sq_head"] if loose else tc["head"])
        while i >= 0 and needle:
            k = max(0, bisect_right(spans, i) - 1)
            if k + 1 < len(starts):
                nxt = starts[k + 1]
            else:
                nxt = max(starts[k] + 60, tc["dur"] or 0)
            out.append((starts[k], nxt))
            i = hay.find(needle, i + 1)
        return out

    total = ok = loose = 0
    failures = []
    for dj in sorted((sk / "references/research/cards").glob("*.digest.json")):
        try:
            cards = json.loads(dj.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            print(f"❌ {dj.name}: invalid JSON ({e})")
            continue
        for c in cards:
            for q in c.get("quotes") or []:
                text = q.get("text") if isinstance(q, dict) else str(q)
                if not text:
                    continue
                total += 1
                pid = c.get("id", "")
                n, sq = source(pid)
                marked = talk_cache.get(pid) is not None
                talk = marked or is_talk_id(pid)  # T 编号，或转写稿带 [[t …]] 标记
                where = (q.get("t") if talk else q.get("page")) if isinstance(q, dict) else ""
                qn = norm(text).strip("\"' .…")
                # 演讲摘录：方括号里是更正（自动字幕听错的词），跳过；论文摘录只跳过 [...]
                cut = r"\s*(?:\.\.\.|…|\[[^\]]*\])\s*" if talk else r"\s*(?:\.\.\.|…|\[\.\.\.\])\s*"
                parts = [p.strip() for p in re.split(cut, qn) if len(p.strip()) > 3]
                if parts and all(p in n for p in parts):
                    ok += 1
                    hit = (n, parts[0], False)
                elif parts and all(squash(p) in sq for p in parts) and not (talk and not all(squash(p) for p in parts)):
                    # 演讲摘录全是非拉丁字母时 squash 后为空、处处「找得到」：不算宽松匹配
                    loose += 1
                    hit = (sq, squash(parts[0]), True)
                else:
                    failures.append((dj.name, pid, where, text, "NOT FOUND"))
                    continue
                if not talk:
                    continue
                tq = parse_time(where)
                if not marked:
                    failures.append((dj.name, pid, where, text, "TIME: the transcript has no [[t M:SS]] markers "
                                     "(rebuild it with acquire_talks.py)"))
                    continue
                wins = windows(pid, *hit)
                if tq is None:
                    at = f"; the words are at {fmt_time(wins[0][0])}" if wins else ""
                    failures.append((dj.name, pid, where, text, f"TIME missing or not M:SS{at}"))
                elif not wins:
                    failures.append((dj.name, pid, where, text, "TIME: the words are only in the transcript's header"))
                elif not any(w0 - a.time_slack <= tq <= w1 + a.time_slack for w0, w1 in wins):
                    near = min(wins, key=lambda w: min(abs(tq - w[0]), abs(tq - w[1])))
                    failures.append((dj.name, pid, where, text,
                                     f"TIME {fmt_time(tq)} is off: the words are at {fmt_time(near[0])}–{fmt_time(near[1])}"))

    nf = sum(1 for f in failures if f[4] == "NOT FOUND")
    nt = len(failures) - nf
    print(f"quotes: {total} · exact {ok} · match ignoring spacing/symbols {loose} · NOT FOUND {nf}"
          + (f" · TIME problems {nt}" if nt else ""))
    for f in failures[: a.show]:
        loc = f"t {f[2]}" if f[4] != "NOT FOUND" or (f[1] or "").startswith("T") else f"p.{f[2]}"
        why = "" if f[4] == "NOT FOUND" else f" [{f[4]}]"
        print(f"  ✗ {f[0]} {f[1]} {loc}{why}: {f[3][:160]}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
