#!/usr/bin/env bash
set -euo pipefail

pass=true

echo "== Whisper Research Ops: Environment Check =="

echo "[1/3] Checking Python..."
if command -v python3 >/dev/null 2>&1; then
  pyv=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:3])))')
  echo "  ✓ python3 found: $pyv"
else
  echo "  ✗ python3 missing"
  pass=false
fi

echo "[2/3] Checking ffmpeg..."
if command -v ffmpeg >/dev/null 2>&1; then
  ffv=$(ffmpeg -version | head -n 1)
  echo "  ✓ $ffv"
else
  echo "  ✗ ffmpeg missing"
  pass=false
fi

echo "[3/3] Checking Whisper CLI..."
if command -v whisper >/dev/null 2>&1; then
  wv=$(whisper --help >/dev/null 2>&1; echo "installed")
  echo "  ✓ whisper CLI found ($wv)"
else
  echo "  ✗ whisper CLI missing"
  pass=false
fi

echo
if [ "$pass" = true ]; then
  echo "RESULT: PASS"
  exit 0
else
  echo "RESULT: FAIL"
  echo
  echo "Install hints:"
  echo "- macOS (Homebrew):"
  echo "  brew install ffmpeg"
  echo "  python3 -m pip install -U openai-whisper"
  echo ""
  echo "- Ubuntu/Debian:"
  echo "  sudo apt update && sudo apt install -y ffmpeg python3 python3-pip"
  echo "  python3 -m pip install -U openai-whisper"
  echo ""
  echo "- Windows (WSL recommended):"
  echo "  sudo apt update && sudo apt install -y ffmpeg python3 python3-pip"
  echo "  python3 -m pip install -U openai-whisper"
  exit 1
fi
