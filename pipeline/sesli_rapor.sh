#!/bin/bash
# Sesli rapor (18 Ara, kullanıcı: "ajanlar bunları bana sesli anlatsınlar"). Ücretsiz, yerel OmniVoice.
# Kullanım: bash pipeline/sesli_rapor.sh indir/rapor/<gün>/metin.txt  -> aynı klasörde rapor.mp3
# metin.txt: her satır bir kısa cümle grubu; rakam yerine yazı tercih et.
set -e; T=$(realpath "$1"); D=$(dirname "$T"); R=/home/user/youtube-agent
REF=${REF:-/tmp/claude-0/-home-user/3c91146d-69c5-5fe2-a11d-47145543bfdf/scratchpad/v2/refB.wav}
O=$(mktemp -d)/r
cd $R && TAKES=${TAKES:-2} PYTHONPATH=/tmp/tools/VoiceStudio /tmp/ovenv/bin/python pipeline/omni_clone_tts.py "$REF" "$T" "$O" > "$D/tts.log" 2>&1
ffmpeg -v error -y -i "$O.wav" -af loudnorm=I=-16:TP=-1.5 -ac 1 -b:a 128k "$D/rapor.mp3"
echo "$D/rapor.mp3"
