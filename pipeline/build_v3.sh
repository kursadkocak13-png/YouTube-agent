#!/bin/bash
# build_v3.sh <EP> <hook_scene_idx>  — KANCA v3 hikâye videosu (ücretsiz çizim + klon ses)
R=/home/user/youtube-agent; P=$R/pipeline; A=/home/user/animasyon
S=/tmp/claude-0/-home-user-youtube-agent/3c91146d-69c5-5fe2-a11d-47145543bfdf/scratchpad
export REF=/tmp/claude-0/-home-user/3c91146d-69c5-5fe2-a11d-47145543bfdf/scratchpad/v2/refB.wav
export MODELS=/tmp/claude-0/-home-user/3c91146d-69c5-5fe2-a11d-47145543bfdf/scratchpad/models
export W_ROOT=${W_ROOT:-$S/series} KALIP=v2 LOOP=1
E=$1; HS=${2:-0}; W=$W_ROOT/$E; HK=${HK_ROOT:-$S}/hook_$E; EV=$S/v3_events.txt
mkdir -p $HK $W_ROOT
fail(){ echo "HATA $E $1" >> $EV; exit 1; }
T=$(python3 -c "import json;print(json.load(open('$R/episodes/$E/meta.json'))['hook_title'])")
SAY=$(python3 -c "import json;m=json.load(open('$R/episodes/$E/meta.json'));print(m.get('hook_say') or m['hook_title'])")
cd $HK && echo "$SAY" > h.txt
if [ ! -f hm.wav ]; then
  if [ "${TTS:-omni}" = omni ]; then TAKES=3 PYTHONPATH=/tmp/tools/VoiceStudio /tmp/ovenv/bin/python $P/omni_clone_tts.py "$REF" h.txt h > h.log 2>&1 || fail hook_tts
  else CB_TEMP=0.6 EXAG=0.6 CFG=0.45 TAKES=3 /tmp/cbenv/bin/python $P/clone_tts.py "$REF" h.txt h > h.log 2>&1 || fail hook_tts; fi
  ffmpeg -v error -y -i h.wav -ar 48000 h48.wav && python3 $P/dfn.py h48.wav hdf.wav 15 >/dev/null 2>&1
  bash $P/master_voice.sh hdf.wav hm.wav || fail hook_master
fi
[ -f $A/$E.mp4 ] && mkdir -p $A/eski && mv -f $A/$E.mp4 $A/eski/$E.onceki.mp4
cd $R && TAKES=3 bash build_series.sh $E > $S/item_$E.log 2>&1
grep -q "ALL DONE" $S/item_$E.log || fail build
[ -f $A/$E.mp4 ] || fail main_missing
mv -f $A/$E.mp4 $W/main.mp4
HD=$(python3 -c "import soundfile as sf;print(round(0.15+sf.info('$HK/hm.wav').duration+0.5,2))")
MD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $W/main.mp4)
K=$(python3 -c "t=36.9-$HD; k=$MD/t; print(round(max(1.0,k),4))")
python3 -c "import sys; sys.exit(0 if $K<=1.10 else 1)" || fail "cok_uzun main=$MD hook=$HD k=$K"
if python3 -c "import sys; sys.exit(0 if $K>1.0 else 1)"; then
  ffmpeg -v error -y -i $W/main.mp4 -filter_complex "[0:v]setpts=PTS/$K,fps=30[v];[0:a]rubberband=tempo=$K:formant=preserved:pitchq=quality[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a pcm_s16le $W/main_fit.mov || fail fit
  MAIN=$W/main_fit.mov
else MAIN=$W/main.mp4; fi
FR=$(python3 -c "print(int(($HD+0.5)*30))")
IMG=$W/img_hd/s$HS.png; [ -f $IMG ] || IMG=$W/img/s$HS.png
ffmpeg -v error -y -i $IMG -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='min(zoom+0.0012,1.15)':d=$FR:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30" -an -c:v libx264 -crf 14 -pix_fmt yuv420p $HK/h0.mp4 || fail h0
python3 $P/hook_intro.py $HK/h0.mp4 "$T" $HK/hm.wav $W/music.wav $MAIN $A/$E.final.mp4 > $HK/hi.log 2>&1 || fail hook_intro
mv -f $A/$E.final.mp4 $A/$E.mp4
/tmp/cbenv/bin/python $P/kanca_kontrol.py $R/episodes/$E/meta.json $A/$E.mp4 > $S/kk_$E.txt 2>&1
echo "BITTI $E k=$K $(tail -1 $S/kk_$E.txt)" >> $EV
