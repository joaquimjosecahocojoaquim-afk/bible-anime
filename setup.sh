#!/bin/bash
# Recreates the working layout in /home/claude (scripts use paths relative to it).
set -e
R="$(cd "$(dirname "$0")" && pwd)"; mkdir -p /home/claude/tts; cd /home/claude
cp -n "$R"/engine/tts/* tts/ || true
for d in gen an ep1 s1 ep2 s2 ep3; do mkdir -p $d; cp -n "$R"/engine/ref/$d/* $d/ || true; done
python3 -c "import kokoro_onnx, soundfile" 2>/dev/null || pip install --break-system-packages -q kokoro-onnx soundfile
python3 -c "import playwright, scipy" && which ffmpeg && echo READY
