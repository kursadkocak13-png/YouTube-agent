#!/bin/bash
# omni_tts.sh <ref.wav> "<ref metni>" <metin.txt> <out.wav>  — OmniVoice (k2-fsa, VoiceStudio motoru) ile ücretsiz yerel Türkçe klon ses.
# Kurulum (konteyner her yenilendiğinde): docs/araclar.md
set -e
REF=$1; RT=$2; TXT=$3; OUT=$4
PYTHONPATH=/tmp/tools/VoiceStudio /tmp/ovenv/bin/python -m omnivoice.cli.infer --model k2-fsa/OmniVoice \
  --text "$(tr '\n' ' ' < "$TXT")" --ref_audio "$REF" --ref_text "$RT" --language tr --output "$OUT" --device cpu
