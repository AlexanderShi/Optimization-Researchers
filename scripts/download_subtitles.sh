#!/bin/bash
# 从YouTube（及 yt-dlp 支持的其他视频站）下载字幕
# 用法: ./download_subtitles.sh <视频URL> [输出目录] [语言列表]
# 优先下载人工字幕，无人工字幕则下载自动生成字幕
# 语言列表默认 en,en-US,en-GB（逗号分隔，按优先顺序；中文讲者如 zh-Hans,zh,en）。自动字幕先取 <语言>-orig
# （原声识别），再取 <语言>：YouTube 给每个视频都挂着机器翻译成几十种语言的自动字幕，只有 -orig、或与原声同语言的
# 那一条是听写出来的。原来默认中文优先，英文报告会先拿到机器翻译的 zh-Hans 自动字幕。
# 输出 SRT 或 VTT（YouTube 通常只提供 VTT），两种格式 srt_to_transcript.py 都能处理（深读档的转写稿加 --timestamps，
# 或直接用 acquire_talks.py）
# yt-dlp 不在 PATH 上时依次试 python3 -m yt_dlp、uvx yt-dlp；环境变量 YTDLP 可指定命令（如 YTDLP="uvx yt-dlp"）
# 2026-12，从女娲 v2.0.2 移植的修复：每次尝试先下到独立的临时目录，只认本次新下载的文件。原来第 1 次尝试找的标记
# 文件 /tmp/.ytdlp_marker 从未创建过（下载成功也认不出），第 3 次尝试会把输出目录里已有的旧字幕当成新下载的；
# --sub-format 只要 srt，YouTube 只给 VTT 时人工字幕一条也拿不到

set -e

URL="$1"
OUTPUT_DIR="${2:-.}"
LANGS="${3:-en,en-US,en-GB}"

if [ -z "$URL" ] || [ "$URL" = "-h" ] || [ "$URL" = "--help" ]; then
    echo "用法: ./download_subtitles.sh <视频URL> [输出目录] [语言列表，默认 en,en-US,en-GB]"
    [ -z "$URL" ] && exit 1 || exit 0
fi

if [ -n "${YTDLP:-}" ]; then
    read -r -a YTDLP_CMD <<<"$YTDLP"
elif command -v yt-dlp >/dev/null 2>&1; then
    YTDLP_CMD=(yt-dlp)
elif python3 -c "import yt_dlp" >/dev/null 2>&1; then
    YTDLP_CMD=(python3 -m yt_dlp)
elif command -v uvx >/dev/null 2>&1; then
    YTDLP_CMD=(uvx yt-dlp)
else
    echo "❌ 找不到 yt-dlp：pip install yt-dlp，或装 uv 后用 uvx，或用 YTDLP=\"<命令>\" 指定"
    exit 2
fi

mkdir -p "$OUTPUT_DIR"

# 每次尝试先下载到独立的临时目录，确保只认本次新下载的文件
WORK_DIR=$(mktemp -d)
trap 'rm -rf "$WORK_DIR"' EXIT

# 用法: try_download <yt-dlp字幕参数> <语言列表>
# 下载成功则把字幕移到输出目录并打印路径，否则返回非零。
# yt-dlp 会把列表里有的语言全部下下来（不按顺序挑一种）：按列表顺序取第一种语言的文件
try_download() {
    rm -rf "${WORK_DIR:?}"/*
    "${YTDLP_CMD[@]}" "$1" --sub-langs "$2" --sub-format "srt/vtt/best" --skip-download \
        -o "$WORK_DIR/%(title)s" "$URL" >/dev/null 2>&1 || true
    local file="" lg
    for lg in $(echo "$2" | tr ',' ' '); do
        file=$(find "$WORK_DIR" -type f \( -name "*.$lg.srt" -o -name "*.$lg.vtt" \) | head -1)
        [ -n "$file" ] && break
    done
    [ -n "$file" ] || file=$(find "$WORK_DIR" -type f \( -name "*.srt" -o -name "*.vtt" \) | head -1)
    [ -n "$file" ] || return 1
    mv "$file" "$OUTPUT_DIR/"
    echo "$OUTPUT_DIR/$(basename "$file")"
}

ORIG=$(echo "$LANGS" | tr ',' '\n' | sed '/^$/d; s/$/-orig/' | paste -sd, -)

echo ">>> 检查可用字幕（${YTDLP_CMD[*]}）..."
"${YTDLP_CMD[@]}" --list-subs --no-download "$URL" 2>/dev/null | tail -20 || true

echo ""
echo ">>> 尝试下载人工字幕（$LANGS）..."
if FOUND=$(try_download --write-subs "$LANGS"); then
    echo "✅ 下载成功（人工字幕）: $FOUND"
    exit 0
fi

echo ">>> 无人工字幕，尝试原声自动字幕（$ORIG）..."
if FOUND=$(try_download --write-auto-subs "$ORIG"); then
    echo "✅ 自动字幕下载成功（原声识别）: $FOUND"
    exit 0
fi

echo ">>> 尝试自动字幕（$LANGS；视频原声不是这种语言时，这是机器翻译）..."
if FOUND=$(try_download --write-auto-subs "$LANGS"); then
    echo "✅ 自动字幕下载成功（可能是机器翻译）: $FOUND"
    exit 0
fi

echo "❌ 未找到任何可用字幕"
exit 1
