#!/usr/bin/env python3
"""
将SRT/VTT字幕文件清洗为干净的纯文本transcript。
去除时间戳、序号、重复行、HTML标签，输出可直接阅读的文本。

用法:
    python3 srt_to_transcript.py input.srt [output.txt]
    python3 srt_to_transcript.py input.vtt [output.txt]
    python3 srt_to_transcript.py --timestamps input.vtt [output.txt]

如果不指定输出文件，默认输出到 input_transcript.txt

--timestamps：每段前加一行 [[t M:SS]]（一小时以上 [[t H:MM:SS]]），时间是这段第一句字幕的开始时间。
    深读档的演讲转写稿用这种格式（见 talk_markers.py）：读卡按它引时间，verify_card_quotes.py 按它核对摘录的位置。
    第一条字幕之前的行（VTT 的 STYLE / REGION 块）丢掉；一条时间戳也没有时报错。
不加时仍是纯段落、不带时间，与以前的输出相同，只有三处修正（2026-12）：没有小时的 VTT 时间戳行（00:01.000 --> …）
以前被当成字幕文字，现在跳过；HTML 实体（&amp; 等）还原成字符；文件开头的 UTF-8 BOM 去掉（以前 SRT 的第一个
序号行会因此被当成文字）。
"""

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from talk_markers import fmt_time  # noqa: E402

_T = r"(?:(\d+):)?(\d{1,2}):(\d{2})[.,](\d{1,3})"
CUE_RE = re.compile(r"^" + _T + r"\s*-->\s*" + _T)
BOM = "\ufeff"  # UTF-8 BOM


def _seconds(h, m, s, ms) -> float:
    return int(h or 0) * 3600 + int(m) * 60 + int(s) + int(ms.ljust(3, "0")) / 1000


def caption_lines(content: str) -> list:
    """字幕 → [(这一行所在字幕条的开始秒数, 文字)]：跳过序号行、时间戳行、空行，去掉标签和 VTT 的位置标记。"""
    out, t = [], None
    for raw in content.lstrip(BOM).strip().split('\n'):
        line = raw.strip()
        # 跳过序号行（纯数字）
        if re.match(r'^\d+$', line):
            continue
        # 时间戳行：记下开始时间
        m = CUE_RE.match(line)
        if m:
            t = _seconds(*m.groups()[:4])
            continue
        if re.match(r'\d{2}:\d{2}:\d{2}', line):
            continue
        # 跳过空行
        if not line:
            continue
        # 去除HTML标签，还原实体
        line = html.unescape(re.sub(r'<[^>]+>', '', line))
        # 去除VTT的position标记
        line = re.sub(r'align:.*$|position:.*$', '', line).strip()
        if line:
            out.append((t, line))
    return out


def paragraphs(lines: list) -> list:
    """[(秒数, 行)] → [(段首秒数, 段落)]：去掉连续重复行（自动字幕常有），再把短句合并成段落。"""
    deduped = []
    for t, text in lines:
        if not deduped or text != deduped[-1][1]:
            deduped.append((t, text))

    # 合并成段落：连续的短句合并，遇到句末标点或长停顿换行
    result = []
    current = []
    for t, text in deduped:
        current.append((t, text))
        # 如果当前累积文本够长或遇到句末标点，形成一个段落
        joined = ' '.join(x for _, x in current)
        if len(joined) > 200 or re.search(r'[。！？.!?]$', text):
            result.append((current[0][0], joined))
            current = []

    if current:
        result.append((current[0][0], ' '.join(x for _, x in current)))
    return result


def strip_vtt_header(content: str) -> str:
    content = content.lstrip(BOM)  # UTF-8 BOM：否则 ^WEBVTT 认不出
    # 去掉WEBVTT头部
    content = re.sub(r'^WEBVTT.*?\n\n', '', content, flags=re.DOTALL)
    # 去掉NOTE块
    return re.sub(r'NOTE.*?\n\n', '', content, flags=re.DOTALL)


def clean_srt(content: str) -> str:
    """清洗SRT格式字幕"""
    return '\n\n'.join(p for _, p in paragraphs(caption_lines(content)))


def clean_vtt(content: str) -> str:
    """清洗VTT格式字幕（先去掉VTT头部，然后按SRT逻辑处理）"""
    return clean_srt(strip_vtt_header(content))


def is_vtt(content: str, name: str = "") -> bool:
    return name.lower().endswith('.vtt') or content.lstrip(BOM).startswith('WEBVTT')


def timestamped(content: str, vtt: bool) -> str:
    """带 [[t M:SS]] 段首标记的转写稿正文。第一条字幕之前的行（VTT 的 STYLE / REGION 块）丢掉；一条时间戳也没有时
    抛 ValueError。"""
    lines = caption_lines(strip_vtt_header(content) if vtt else content)
    timed = [(t, x) for t, x in lines if t is not None]
    if not timed:
        raise ValueError("no cue timestamps (is this an SRT/VTT file?)")
    paras = paragraphs(timed)
    return '\n\n'.join(f"[[t {fmt_time(t)}]]\n{p}" for t, p in paras)


def last_cue_end(content: str):
    """最后一条字幕的结束秒数（转写稿的时长）；没有时间戳时为 None。"""
    end = None
    for line in content.split('\n'):
        m = CUE_RE.match(line.strip())
        if m:
            end = _seconds(*m.groups()[4:])
    return end


def main():
    for _s in (sys.stdout, sys.stderr):  # Windows: the console / redirected output defaults to cp1252; it prints ❌ …
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")
    argv = sys.argv[1:]
    if any(a in ('-h', '--help') for a in argv):
        print(__doc__.strip())
        sys.exit(0)
    stamps = '--timestamps' in argv
    argv = [a for a in argv if a != '--timestamps']
    if not argv:
        print("用法: python3 srt_to_transcript.py [--timestamps] <input.srt|input.vtt> [output.txt]")
        sys.exit(1)

    input_path = Path(argv[0])
    if not input_path.exists():
        print(f"❌ 文件不存在: {input_path}")
        sys.exit(1)

    # 默认输出文件名
    if len(argv) >= 2:
        output_path = Path(argv[1])
    else:
        output_path = input_path.parent / f"{input_path.stem}_transcript.txt"

    # 读取并检测格式
    content = input_path.read_text(encoding='utf-8')
    vtt = is_vtt(content, input_path.name)

    if stamps:
        try:
            transcript = timestamped(content, vtt)
        except ValueError as e:
            print(f"❌ {input_path}: {e}")
            sys.exit(1)
    elif vtt:
        transcript = clean_vtt(content)
    else:
        transcript = clean_srt(content)

    output_path.write_text(transcript, encoding='utf-8')

    # 统计
    word_count = len(transcript)
    line_count = transcript.count('\n') + 1
    print(f"✅ 转换完成: {output_path}")
    print(f"   字数: {word_count}  段落数: {line_count}")


if __name__ == '__main__':
    main()
