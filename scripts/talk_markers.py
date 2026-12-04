#!/usr/bin/env python3
"""
演讲录像（T### 作品）的时间标记：转写稿格式、时间解析、引用里的时间写法。其他脚本 import 它；单独运行只打印本说明。

T 行是本人出声的录音录像：报告、讲座、panel、播客、录音访谈、口述史录音（works.json 的 kind 为 talk 或 interview）。
它们的文本是字幕转写稿，放在论文全文同一个目录，文件名也按 acquire_fulltexts.slug() 算：
    references/sources/papers/txt/T003-2021-<标题前 8 个词>.txt
转写稿的格式（acquire_talks.py 写；手工整理的转写稿也照这个格式）:
    # Title: …            以 "# " 开头的头部行：标题、讲者、场合、日期、URL、字幕种类、时长、获取方法、提醒
    # Duration: 47:12      时长（acquire_fulltexts.py 用它算 INDEX.md 的 Pages 列，写成 "48 min"）
    [[t 0:00]]
    第一段……
    [[t 0:31]]
    第二段……
    每段以 [[t M:SS]] 开头（一小时以上写 [[t H:MM:SS]]），时间是这段第一句字幕的开始时间。
    论文的 [[page N]] 换成了 [[t …]]：读卡、摘录核对、引用检查都按它定位。

卡片与引用里的时间:
    摘录 quotes[] 写 {"text": "…", "t": "12:34"}（不写 page）；verify_card_quotes.py 查原文，也查 t 离原文所在段的时间不远。
    引用写 [T003 12:34]、[T003 12:34–15:10]、[T003 1:02:15]、[card T003, 12:34; S012 p. 9]；check_citations.py 查时间
    不超过时长、卡片读过全文（read_level full / partial）。
用法:
    python3 talk_markers.py --help
"""

from __future__ import annotations

import math
import re
import sys

MARK_RE = re.compile(r"\[\[t (\d{1,2}(?::\d{2}){1,2})\]\]")
DURATION_RE = re.compile(r"^# Duration:\s*(\d{1,2}(?::\d{2}){1,2})\s*$", re.M)
# 一个时刻：M:SS 或 H:MM:SS（分、秒两位）；前后不能紧挨数字或冒号
TIME = r"\d{1,2}:\d{2}(?::\d{2})?"
TIME_UNIT = TIME + r"(?:\s*[-–—]\s*" + TIME + r")?"
TIMES = r"(?<![\d:])" + TIME_UNIT + r"(?:\s*,\s*" + TIME_UNIT + r")*(?![\d:])"


def is_talk_id(wid: str) -> bool:
    """T### 是演讲录像。只按字母判断：别的字母的行 kind 写成 talk（Scholar 上登记的报告摘要）照旧按原来的规则处理。"""
    return bool(re.fullmatch(r"T\d{3,4}", str(wid or "")))


def parse_time(s) -> int | None:
    """'12:34' → 754；'1:02:03' → 3723；整数秒照收；认不出返回 None。"""
    if isinstance(s, (int, float)) and not isinstance(s, bool):
        return int(s)
    s = str(s or "").strip()
    if re.fullmatch(r"\d+", s):
        return int(s)
    m = re.fullmatch(r"(\d{1,2}):(\d{2})(?::(\d{2}))?", s)
    if not m:
        return None
    a, b, c = m.groups()
    return int(a) * 3600 + int(b) * 60 + int(c) if c is not None else int(a) * 60 + int(b)


def fmt_time(sec: float) -> str:
    sec = int(sec)
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def times_in(spec: str) -> list[int]:
    """引用里的时间段 '12:34–15:10, 40:02' → 每个单元取较晚的时刻（秒），给范围检查用。"""
    out = []
    for unit in re.split(r"\s*,\s*", spec.strip()):
        ts = [parse_time(x) for x in re.findall(TIME, unit)]
        ts = [t for t in ts if t is not None]
        if ts:
            out.append(max(ts))
    return out


def segments(text: str) -> list[tuple[int, str]]:
    """转写稿 → [(开始秒数, 这一段的文字)]。第一个标记之前的内容（头部）不算段。"""
    marks = list(MARK_RE.finditer(text))
    out = []
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        out.append((parse_time(m.group(1)) or 0, text[m.end():end]))
    return out


def has_markers(text: str) -> bool:
    return bool(MARK_RE.search(text))


def duration_seconds(text: str) -> int | None:
    """头部的 # Duration；没有就取最后一个 [[t …]] 标记；都没有返回 None。"""
    m = DURATION_RE.search(text)
    if m:
        return parse_time(m.group(1))
    marks = MARK_RE.findall(text)
    return parse_time(marks[-1]) if marks else None


def minutes_label(sec: int | None) -> str:
    """INDEX.md 的 Pages 列：演讲写时长 "48 min"（向上取整）；不知道时长时为空。"""
    return f"{max(1, math.ceil(sec / 60))} min" if sec else ""


def minutes_of(pages_cell: str) -> int | None:
    m = re.fullmatch(r"\s*(\d+)\s*min\s*", pages_cell or "")
    return int(m.group(1)) if m else None


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")
    print(__doc__.strip())
    sys.exit(0)
