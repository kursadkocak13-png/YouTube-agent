#!/bin/bash
# kur.sh : kapsayıcı yenilenince bütün araçları paralel kurar (~2 dk; 27 Ara'da denendi). Sonra yedekler.json'daki dosyaları geri indir.
set -u; mkdir -p /tmp/kur /tmp/tools /home/user/animasyon/{ses,muzik,efekt,yedek}
( [ -x /tmp/bpyenv/bin/python ] || { uv venv -q /tmp/bpyenv --python 3.13 && VIRTUAL_ENV=/tmp/bpyenv uv pip install -q bpy numpy pillow soundfile; } ) > /tmp/kur/bpy.log 2>&1 &
( [ -x /tmp/cbenv/bin/python ] || { uv venv -q /tmp/cbenv --python 3.12 && VIRTUAL_ENV=/tmp/cbenv uv pip install -q faster-whisper soundfile numpy scipy librosa pillow; } ) > /tmp/kur/cb.log 2>&1 &
( [ -d /tmp/tools/VoiceStudio ] || git clone -q --depth 1 https://github.com/debpalash/VoiceStudio.git /tmp/tools/VoiceStudio
  [ -x /tmp/ovenv/bin/python ] || { export VIRTUAL_ENV=/tmp/ovenv; uv venv -q /tmp/ovenv --python 3.13 && uv pip install -q --index-url https://download.pytorch.org/whl/cpu torch==2.10.0 torchaudio==2.10.0 && uv pip install -q "transformers>=5.10.0" accelerate soundfile librosa pydub audioop-lts numpy safetensors huggingface_hub faster-whisper; }
  /tmp/ovenv/bin/python -c "
from huggingface_hub import snapshot_download as s
[s(x) for x in ('k2-fsa/OmniVoice','Systran/faster-whisper-small','Systran/faster-whisper-medium')]" ) > /tmp/kur/ov.log 2>&1 &
wait; for x in bpyenv/bin/python cbenv/bin/python ovenv/bin/python tools/VoiceStudio; do [ -e /tmp/$x ] && echo "VAR $x" || echo "EKSIK $x"; done
