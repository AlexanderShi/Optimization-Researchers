#!/usr/bin/env python3
"""
为深读档的演讲录像（works.json 的 T### 行）取字幕，写成带 [[t M:SS]] 时间标记的转写稿（研究Skill · 深读阶段用）。

论文的全文由 acquire_fulltexts.py 取；T 行（本人出声的报告、讲座、panel、播客、录音访谈）由本脚本取，之后照常跑
acquire_fulltexts.py 建 INDEX.md 行（Kind talk，Pages 写时长 "48 min"），plan_reading_batches.py 把它们排进 t 批次。

对每个 T 行（不含 dup_of 行）:
  1. 从 urls 里取第一个不是 PDF 的链接（YouTube，或 yt-dlp 支持的其他视频站）
  2. yt-dlp -J 读元数据：时长、频道、上传日期、原声语言、有哪些字幕
  3. 选字幕：人工字幕（--langs 的顺序）> 原声自动字幕（<语言>-orig）> 与原声同语言的自动字幕。
     原声不是这些语言时，YouTube 的自动字幕是机器翻译：不取，记 no-captions（要用就 --file 手工给）
  4. 下载这一条字幕，原文件存到 references/sources/talks/<slug>.<语言>.<srt|vtt>（git-ignored）
  5. 写 references/sources/papers/txt/<slug>.txt（与论文全文同一个目录、同一种文件名，acquire_fulltexts.slug()）:
     "# " 头部行（标题、讲者、场合、URL、频道、上传日期、字幕种类、时长、获取方法、提醒）+ 每段一个 [[t M:SS]]
  6. 在 works.json 这一行写 "talk": {captions, lang, duration_s, video_id, channel, upload_date, retrieved}
已有转写稿的行跳过（--recheck 重取；--only 只处理给出的 ID）。

用法:
    python3 acquire_talks.py <skill目录> [--only T001,T002] [--langs en,en-US,en-GB] [--recheck]
                             [--file T003=<字幕或转写稿文件>]... [--date YYYY-MM-DD]
    --file：用手上的字幕文件（.srt/.vtt，转换并加时间标记）或已带 [[t …]] 标记的转写稿（原样加头部），不联网。
            --file 的 ID 自动算进 --only：只给 --file 时只处理这些 ID。带标记的转写稿要有一行 "# Duration: M:SS"，
            否则时长按最后一个标记算，最后一段之后的时间引用会过不了 check_citations.py 的 time-range。
            官方文字稿、播客网站的转写稿没有时间时，先手工按时间加 [[t M:SS]] 标记再给。
yt-dlp：环境变量 YTDLP（如 "uvx yt-dlp"）> PATH 上的 yt-dlp > python -m yt_dlp > uvx yt-dlp。

退出码: 0 正常（没有字幕的行记 no-captions，不算错）；1 works.json 不存在、yt-dlp 找不到或 --file 的 ID 不对；
        3 有行出错（网络、yt-dlp 报错）：重跑会重试。
下一步: python3 scripts/acquire_fulltexts.py <skill目录> --only <这些 ID>（INDEX.md 行），再 plan_reading_batches.py。
"""

from __future__ import annotations

import argparse
import datetime
import importlib.util
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from acquire_fulltexts import slug  # noqa: E402
from srt_to_transcript import is_vtt, last_cue_end, timestamped  # noqa: E402
from talk_markers import DURATION_RE, duration_seconds, fmt_time, has_markers, is_talk_id  # noqa: E402

DEFAULT_LANGS = "en,en-US,en-GB"
CAVEAT = {
    "manual": "uploaded caption track (made by a person, not checked against the audio here).",
    "auto": "automatic speech recognition: names and technical terms are often misheard. Quote it verbatim; "
            "corrections go inside [brackets].",
    "supplied": "transcript supplied by hand (see Method); check what it is before quoting.",
}


def ytdlp_cmd() -> list[str] | None:
    env = os.environ.get("YTDLP", "").strip()
    if env:
        return shlex.split(env)
    if shutil.which("yt-dlp"):
        return ["yt-dlp"]
    if importlib.util.find_spec("yt_dlp"):
        return [sys.executable, "-m", "yt_dlp"]
    if shutil.which("uvx"):
        return ["uvx", "yt-dlp"]
    return None


def run(cmd: list[str], timeout: int = 300) -> subprocess.CompletedProcess:
    """所有 yt-dlp 调用都经这里（selftest 换掉它，不联网）。"""
    return subprocess.run(cmd, capture_output=True, timeout=timeout)


def video_url(w: dict) -> str | None:
    for u in w.get("urls") or []:
        if isinstance(u, str) and u.startswith("http") and not u.lower().split("?")[0].endswith(".pdf"):
            return u
    return None


def choose_track(meta: dict, langs: list[str]) -> tuple[str, str] | None:
    """(captions 种类, 字幕语言代码)；只有机器翻译的自动字幕时返回 None。"""
    subs = meta.get("subtitles") or {}
    auto = meta.get("automatic_captions") or {}
    for lg in langs:
        if lg in subs:
            return "manual", lg
    for lg in langs:
        if f"{lg}-orig" in auto:
            return "auto", f"{lg}-orig"
    spoken = (meta.get("language") or "").split("-")[0].lower()
    for lg in langs:
        if lg in auto and (not spoken or lg.split("-")[0].lower() == spoken):
            return "auto", lg
    return None


def header(w: dict, researcher: str, url: str, meta: dict, captions: str, lang: str, dur: float | None,
           method: str) -> str:
    title = w.get("title") or ""
    lines = [f"# Title: {title}"]
    vt = meta.get("title")
    if vt and vt.strip() != title.strip():
        lines.append(f"# Video title: {vt}")
    lines += [f"# Speaker (expected): {researcher} (the reader checks this against the video)",
              f"# Event: {w.get('venue') or '—'} ({w.get('year') or 'n.d.'})",
              f"# URL: {url or '—'}"]
    if meta.get("channel") or meta.get("uploader"):
        lines.append(f"# Channel: {meta.get('channel') or meta.get('uploader')}")
    ud = meta.get("upload_date")
    if ud and len(str(ud)) == 8:
        lines.append(f"# Upload date: {ud[:4]}-{ud[4:6]}-{ud[6:]}")
    lines.append(f"# Captions: {captions}" + (f" ({lang})" if lang else ""))
    if dur:
        lines.append(f"# Duration: {fmt_time(dur)}")
    lines += [f"# Method: {method}", f"# Caveat: {CAVEAT[captions]}", ""]
    return "\n".join(lines)


def write_transcript(txt: Path, head: str, body: str) -> None:
    txt.parent.mkdir(parents=True, exist_ok=True)
    txt.write_text(head + "\n" + body.strip() + "\n", encoding="utf-8")


def from_file(path: Path) -> tuple[str, float | None, str]:
    """手给的文件 → (带标记的正文, 时长秒, 说明)。"""
    content = path.read_text(encoding="utf-8", errors="replace")
    if has_markers(content):
        body = content[content.index("[[t "):]
        if not DURATION_RE.search(content):
            print(f"  ⚠️ {path.name} has no '# Duration: M:SS' line: the length is taken from the last [[t …]] marker, "
                  f"so a citation after it will fail the time-range check; add the line (or the row's talk.duration_s)")
        # 头部的 # Duration；没有就取最后一个标记（main 里再用 works.json 的 talk.duration_s 兜底）
        dur = duration_seconds(content) if DURATION_RE.search(content) else None
        return body, dur, f"transcript with [[t …]] markers supplied by hand ({path.name})"
    return timestamped(content, is_vtt(content, path.name)), last_cue_end(content), f"caption file supplied by hand ({path.name})"


def main():
    for _s in (sys.stdout, sys.stderr):
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="为 T### 演讲录像取字幕、写带时间标记的转写稿")
    ap.add_argument("skill_dir")
    ap.add_argument("--only", default="", help="只处理这些 ID（逗号分隔）")
    ap.add_argument("--langs", default=DEFAULT_LANGS, help=f"字幕语言，按优先顺序（默认 {DEFAULT_LANGS}）")
    ap.add_argument("--recheck", action="store_true", help="已有转写稿的行也重取")
    ap.add_argument("--file", action="append", default=[], metavar="ID=PATH",
                    help="用这个字幕文件或带 [[t …]] 标记的转写稿，不联网（可重复）")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    a = ap.parse_args()

    sk = Path(a.skill_dir)
    works_path = sk / "references/sources/publications/works.json"
    if not works_path.exists():
        print(f"❌ works.json not found: {works_path}")
        sys.exit(1)
    data = json.loads(works_path.read_text(encoding="utf-8"))
    researcher = data.get("researcher") or sk.name
    rows = [w for w in data.get("works") or [] if is_talk_id(w.get("id")) and not w.get("dup_of")]
    files: dict[str, Path] = {}
    for spec in a.file:
        wid, _, p = spec.partition("=")
        if not p or not Path(p).exists():
            print(f"❌ --file {spec}: give ID=PATH with an existing file")
            sys.exit(1)
        files[wid.strip()] = Path(p)
    known = {w["id"] for w in rows}
    bad = sorted(set(files) - known)
    if bad:
        print(f"❌ --file: not a T row of works.json (or a dup_of row): {', '.join(bad)}")
        sys.exit(1)
    only = {x.strip() for x in a.only.split(",") if x.strip()} | set(files)
    unknown = sorted(only - known)
    for i in unknown:
        print(f"  ⚠️ {i}: not a T row of works.json; ignored")
    langs = [x.strip() for x in a.langs.split(",") if x.strip()]
    cmd, ver = None, None
    papers, talks = sk / "references/sources/papers", sk / "references/sources/talks"
    counts = {"txt": 0, "kept": 0, "no-captions": 0, "no-video": 0, "error": 0}
    done_ids = []
    for w in rows:
        wid = w["id"]
        if only and wid not in only:
            continue
        txt = papers / "txt" / f"{slug(w)}.txt"
        if txt.exists() and not a.recheck and wid not in files:
            counts["kept"] += 1
            print(f"{wid} kept        {txt.name}")
            continue
        url = video_url(w)
        if wid in files:
            try:
                body, dur, how = from_file(files[wid])
            except ValueError as e:
                print(f"{wid} error       --file {files[wid]}: {e}")
                counts["error"] += 1
                continue
            dur = dur or (w.get("talk") or {}).get("duration_s")
            write_transcript(txt, header(w, researcher, url, {}, "supplied", "", dur,
                                         f"{how}; scripts/acquire_talks.py, {a.date}"), body)
            w["talk"] = {**(w.get("talk") or {}), "captions": "supplied", "lang": None,
                         "duration_s": int(dur) if dur else None, "retrieved": a.date}
            counts["txt"] += 1
            done_ids.append(wid)
            print(f"{wid} txt         supplied   {txt.name}")
            continue
        if not url:
            counts["no-video"] += 1
            print(f"{wid} no-video    (no video link in urls; add one, or give the text with --file)")
            continue
        if cmd is None:
            cmd = ytdlp_cmd()
            if cmd is None:
                print("❌ yt-dlp not found: pip install yt-dlp, install uv (uvx), or set YTDLP=\"<command>\"")
                sys.exit(1)
        try:
            r = run(cmd + ["-J", "--skip-download", "--no-warnings", url])
            meta = json.loads(r.stdout.decode("utf-8", "replace")) if r.returncode == 0 else None
        except (subprocess.SubprocessError, OSError, json.JSONDecodeError):
            meta = None
        if not meta:
            counts["error"] += 1
            print(f"{wid} error       yt-dlp could not read {url}")
            continue
        track = choose_track(meta, langs)
        if not track:
            counts["no-captions"] += 1
            spoken = meta.get("language") or "unknown"
            print(f"{wid} no-captions no caption track in {a.langs} (spoken language: {spoken}; "
                  f"machine-translated automatic tracks are not used)")
            continue
        kind, code = track
        with tempfile.TemporaryDirectory() as tmp:
            flag = "--write-subs" if kind == "manual" else "--write-auto-subs"
            try:
                run(cmd + [flag, "--sub-langs", code, "--sub-format", "srt/vtt/best", "--skip-download",
                           "--no-warnings", "-o", str(Path(tmp) / "cap"), url])
            except (subprocess.SubprocessError, OSError):
                pass
            got = sorted(p for p in Path(tmp).iterdir() if p.suffix.lower() in (".srt", ".vtt"))
            if not got:
                counts["error"] += 1
                print(f"{wid} error       the {kind} track {code} did not download")
                continue
            talks.mkdir(parents=True, exist_ok=True)
            raw = talks / f"{slug(w)}.{code}{got[0].suffix.lower()}"
            shutil.copyfile(got[0], raw)
        content = raw.read_text(encoding="utf-8", errors="replace")
        try:
            body = timestamped(content, is_vtt(content, raw.name))
        except ValueError as e:
            counts["error"] += 1
            print(f"{wid} error       {raw.name}: {e}")
            continue
        dur = meta.get("duration") or last_cue_end(content)
        if ver is None:
            try:
                ver = run(cmd + ["--version"]).stdout.decode("utf-8", "replace").strip()
            except (subprocess.SubprocessError, OSError):
                ver = ""
        method = (f"{' '.join(cmd)} {ver} ({flag} --sub-langs {code}), scripts/acquire_talks.py, {a.date}; "
                  f"raw captions: references/sources/talks/{raw.name}")
        write_transcript(txt, header(w, researcher, url, meta, kind, code, dur, method), body)
        ud = meta.get("upload_date")
        w["talk"] = {"captions": kind, "lang": code, "duration_s": int(dur) if dur else None,
                     "video_id": meta.get("id"), "channel": meta.get("channel") or meta.get("uploader"),
                     "upload_date": f"{ud[:4]}-{ud[4:6]}-{ud[6:]}" if ud and len(str(ud)) == 8 else None,
                     "retrieved": a.date}
        counts["txt"] += 1
        done_ids.append(wid)
        print(f"{wid} txt         {kind:6} {code:6} {fmt_time(dur) if dur else '?':>8}  {txt.name}")

    if done_ids:
        works_path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{'⚠️' if counts['error'] else '✅'} {sum(counts.values())} talk rows: " +
          " · ".join(f"{k} {v}" for k, v in counts.items()))
    if done_ids:
        print(f"   next: python3 scripts/acquire_fulltexts.py {sk.as_posix()} --only {','.join(done_ids)} "
              f"(INDEX.md rows: Kind talk, Pages = minutes), then plan_reading_batches.py")
    sys.exit(3 if counts["error"] else 0)


if __name__ == "__main__":
    main()
