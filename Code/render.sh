#!/usr/bin/env bash
set -euo pipefail

# Render full 1080p (1920x1080) 30fps MP4 and copy to ./Video.mp4
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

cd "$SCRIPT_DIR"
manim -qh --fps 30 main.py LinearSystemsVideo

OUTPUT_MP4="$SCRIPT_DIR/media/videos/main/1080p30/LinearSystemsVideo.mp4"
if [[ -f "$OUTPUT_MP4" ]]; then
  cp "$OUTPUT_MP4" "$ROOT_DIR/Video.mp4"
  echo "Rendered successfully: $ROOT_DIR/Video.mp4"
else
  echo "Error: expected output not found at $OUTPUT_MP4" >&2
  exit 1
fi
