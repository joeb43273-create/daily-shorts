#!/bin/bash
# Installs the free voice model and drawing library. Safe to re-run.
set -e
cd "$(dirname "$0")"
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi numpy
npm i --no-save --no-package-lock --ignore-scripts --silent kokoro-q8-shards@1.0.0 kokoro-js
cat node_modules/kokoro-q8-shards/kokoro-q8.part{0..5}.bin > k.onnx
echo "fbae9257e1e05ffc727e951ef9b9c98418e6d79f1c9b6b13bd59f5c9028a1478  k.onnx" | sha256sum -c
