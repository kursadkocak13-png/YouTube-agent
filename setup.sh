#!/bin/bash
# Kronik ayar video pipeline - one-time setup (all free / open source, CPU only)
# Usage: bash setup.sh            (models go to $KRONIK_MODELS, default /opt/kronik/models)
set -e
M=${KRONIK_MODELS:-/opt/kronik/models}; mkdir -p "$M"
apt-get install -y -q ffmpeg fonts-dejavu-core >/dev/null 2>&1 || true
pip install -q pycairo numpy scipy soundfile librosa onnxruntime faster-whisper pillow
# 1) Image generation: SDXL base + SDXL-Lightning 8-step (OpenRAIL++, commercial use allowed)
python3 -m venv --system-site-packages /opt/kronik/sdenv
/opt/kronik/sdenv/bin/pip install -q "diffusers==0.32.2" "transformers==4.48.3" accelerate safetensors huggingface_hub
/opt/kronik/sdenv/bin/python - <<PY
from huggingface_hub import snapshot_download, hf_hub_download
snapshot_download("stabilityai/stable-diffusion-xl-base-1.0",local_dir="$M/sdxl/base",allow_patterns=["model_index.json","scheduler/*","tokenizer/*","tokenizer_2/*","text_encoder/config.json","text_encoder/model.fp16.safetensors","text_encoder_2/config.json","text_encoder_2/model.fp16.safetensors","vae/config.json","vae/diffusion_pytorch_model.fp16.safetensors","unet/config.json"])
hf_hub_download("ByteDance/SDXL-Lightning","sdxl_lightning_8step_unet.safetensors",local_dir="$M/sdxl")
PY
# 2) Voice clone: Chatterbox Multilingual (MIT, Turkish)
python3 -m venv --system-site-packages /opt/kronik/cbenv
/opt/kronik/cbenv/bin/pip install -q --no-deps chatterbox-tts==0.1.7
/opt/kronik/cbenv/bin/pip install -q s3tokenizer "transformers==5.2.0" "diffusers==0.29.0" resemble-perth conformer==0.3.2 "safetensors>=0.5.3" pyloudnorm omegaconf pykakasi "setuptools<81"
# 3) Noise removal: DeepFilterNet3 (MIT/Apache)
pip install -q deepfilternet || true
mkdir -p ~/.cache/DeepFilterNet && cd ~/.cache/DeepFilterNet && [ -d DeepFilterNet3 ] || { curl -sL -o d.zip https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/models/DeepFilterNet3.zip && python3 -m zipfile -e d.zip . ; }
# 4) Depth model for camera parallax (Depth Anything V2 small, Apache-2.0)
[ -f "$M/da2s.onnx" ] || curl -sL -o "$M/da2s.onnx" https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx
# 5) Optional 3D: Three.js (MIT) for map/3D scenes, Blender module (GPL) for realistic renders
( cd "$(dirname "$0")/pipeline/3d" && npm init -y >/dev/null && npm i -q three@0.170.0 ) || true
echo "setup done -> $M"
