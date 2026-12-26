#!/bin/bash
# Installs the free narrator voice and drawing library. Safe to re-run.
set -e
cd "$(dirname "$0")"
pip install --break-system-packages -q sherpa-onnx pocketsphinx soundfile cairocffi numpy
if [ ! -d voice ]; then
  N=sherpa-onnx-supertonic-tts-int8-2026-03-06
  curl -fsSL -o voice.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$N.tar.bz2
  echo "8c74359f63edd5045d47747f65331f0f6dbcbc91d7e898dd756d631295fe3259  voice.tar.bz2" | sha256sum -c
  tar xjf voice.tar.bz2 && mv $N voice && rm voice.tar.bz2
fi
