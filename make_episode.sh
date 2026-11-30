#!/bin/bash
# Build one Short end to end.
# Usage: bash make_episode.sh episodes/<name>   (needs metin.txt, prompts.json, episode.py; env REF=voice reference wav)
set -e
EP=$(realpath "$1"); P=$(realpath "$(dirname "$0")/pipeline"); M=${KRONIK_MODELS:-/opt/kronik/models}
W=${KRONIK_WORK:-/tmp/kronik}/$(basename "$EP"); mkdir -p "$W/img"
MOOD=${MOOD:-epic}; : "${REF:?set REF=/path/to/voice_reference.wav (10 s clean sample of the narrator)}"
# 1. narration with the cloned voice (every sentence verified with Whisper, bad takes regenerated)
CB_TEMP=0.75 EXAG=0.68 CFG=0.38 MINR=0.96 /opt/kronik/cbenv/bin/python "$P/clone_tts.py" "$REF" "$EP/metin.txt" "$W/v"
# 2. clean + warm master + remove silences
ffmpeg -v error -y -i "$W/v.wav" -ar 48000 "$W/v48.wav"; python3 "$P/dfn.py" "$W/v48.wav" "$W/vdf.wav" 15
bash "$P/master_voice.sh" "$W/vdf.wav" "$W/vm.wav"; python3 "$P/tighten.py" "$W/vm.wav" "$W/v.json" "$W/voice"
# 3. word-level sync for captions
python3 "$P/align_words.py" "$W/voice.wav" "$W/voice.json" "$W/words.json"
# 4. illustrations (SDXL-Lightning, ~70 s each on CPU)
KRONIK_MODELS=$M /opt/kronik/sdenv/bin/python "$P/gen_images.py" "$EP/prompts.json" "$W/img"
# 5. timeline, camera moves (+ map animation where the episode asks for it), music, captions, watermark
export PYTHONPATH="$EP:$P"
T=$(python3 "$P/compose3d.py" plan episode "$W/voice.json" "$W/voice.wav" x "$W/plan.json")
python3 "$P/stills2frames.py" "$W/plan.json" "$W/img" "$M/da2s.onnx" "$W/frames"
python3 "$P/music_gen.py" "$W/music.wav" "$(python3 -c "print($T+1)")" "$MOOD"
WORDS="$W/words.json" MUSIC="$W/music.wav" MUSIC_DB=-10 python3 "$P/compose3d.py" video episode "$W/voice.json" "$W/voice.wav" "$W/frames" "$W/raw.mp4"
python3 "$P/watermark.py" "$W/wm.png"
OUT="${OUT:-$EP/$(basename "$EP").mp4}"
ffmpeg -v error -y -i "$W/raw.mp4" -i "$W/wm.png" -filter_complex "[1:v]format=rgba[w];[0:v][w]overlay=0:0" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart "$OUT"
echo "video -> $OUT"
