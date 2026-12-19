#!/bin/bash
# Konuşan karakter tek komut (ücretsiz/yerel). Kullanım:
#   bash pipeline/konusan/konus.sh <karakter.png> <metin.txt> <cikti.mp4> [dikey=1]
# Adımlar: OmniVoice TTS (TAKES=1) -> yüz noktaları -> ağız çizelgesi -> 2D kukla -> -16 LUFS, 1080x1920 30fps.
set -e
IMG=$1; TXT=$2; OUT=$3; DIKEY=${4:-1}
R=$(cd "$(dirname "$0")/../.." && pwd); W=$(mktemp -d)
REF=${REF:-/tmp/claude-0/-home-user/3c91146d-69c5-5fe2-a11d-47145543bfdf/scratchpad/v2/refB.wav}
TAKES=1 PYTHONPATH=/tmp/tools/VoiceStudio /tmp/ovenv/bin/python "$R/pipeline/omni_clone_tts.py" "$REF" "$TXT" "$W/v" >/dev/null
/tmp/stenv/bin/python "$R/pipeline/konusan/landmark.py" "$IMG" "$W/kp.json" 2>/dev/null | tail -1
/tmp/cbenv/bin/python "$R/pipeline/konusan/zamanla.py" "$W/v.wav" "$W/vis.json"
VIS_DIR=${VIS_DIR:-} /tmp/stenv/bin/python "$R/pipeline/konusan/kukla.py" "$IMG" "$W/kp.json" "$W/vis.json" "$W/v.wav" "$W/k.mp4"
if [ "$DIKEY" = 1 ]; then
  VF="[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.12[bg];[b]scale=1080:1080:flags=lanczos[fg];[bg][fg]overlay=0:420,fps=30[v]"
else VF="[0:v]scale=1080:-2:flags=lanczos,fps=30[v]"; fi
ffmpeg -v error -y -i "$W/k.mp4" -filter_complex "$VF" -map "[v]" -map 0:a -c:v libx264 -crf 16 -pix_fmt yuv420p \
  -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:a aac -b:a 192k -ar 48000 "$OUT"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$OUT"
rm -rf "$W"
