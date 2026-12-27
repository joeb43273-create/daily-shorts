#!/bin/bash
# Installs the free narrator voice, the speech checker and the drawing library. Safe to re-run.
set -e
cd "$(dirname "$0")"
pip install --break-system-packages -q sherpa-onnx pocketsphinx soundfile cairocffi numpy num2words
get() { # folder, release, package, sha256
  [ -d "$1" ] && return
  curl -fsSL -o p.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/$2/$3.tar.bz2"
  echo "$4  p.tar.bz2" | sha256sum -c
  tar xjf p.tar.bz2 && mv "$3" "$1" && rm p.tar.bz2
}
get voice3 tts-models sherpa-onnx-supertonic-3-tts-int8-2026-05-11 82fa96f91c4ef8abaae3a14a3f4153facf88bed821d1f7331cec2700f432c427
get ears asr-models sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8 32138e576b4f074155bb3c51f3a7c242c741948b5fce2c6e670cfbf43ccd4775
