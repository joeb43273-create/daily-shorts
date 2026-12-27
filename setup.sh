#!/bin/bash
# Installs the narrator (Chatterbox), the word and pronunciation checkers and the drawing library. Safe to re-run.
# Needs huggingface.co allowed in the network settings: the voice and pronunciation models download on first use.
set -e
cd "$(dirname "$0")"
[ -d env ] || python3 -m venv env
env/bin/pip install -q chatterbox-tts==0.1.7 'setuptools<81' sherpa-onnx pocketsphinx soundfile cairocffi num2words phonemizer-fork espeakng-loader
get() { # folder, release, package, sha256
  [ -d "$1" ] && return
  curl -fsSL -o p.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/$2/$3.tar.bz2"
  echo "$4  p.tar.bz2" | sha256sum -c
  tar xjf p.tar.bz2 && mv "$3" "$1" && rm p.tar.bz2
}
get ears asr-models sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8 32138e576b4f074155bb3c51f3a7c242c741948b5fce2c6e670cfbf43ccd4775
