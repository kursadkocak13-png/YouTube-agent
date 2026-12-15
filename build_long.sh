#!/bin/bash
# Uzun (yatay 16:9, 1920x1080) video derleyici; build_series.sh ile aynı adımlar, kaldığı yerden devam eder.
# bash build_long.sh L01_surgun   Env: REF, W_ROOT, MODELS (da2s.onnx + RealESRGAN_x2plus.pth), OUTDIR
R=$(cd "$(dirname "$0")" && pwd); P=$R/pipeline; OUTDIR=${OUTDIR:-/home/user/animasyon}; export ORIENT=land
for E in "$@"; do
  EP=$R/episodes/$E; W=$W_ROOT/$E; mkdir -p $W/img; cd $W || exit 1
  MOOD=$(python3 -c "import json;print(json.load(open('$EP/meta.json')).get('mood','somber'))")
  echo "== $E"
  if [ ! -f voice.json ]; then
    if [ "${TTS:-omni}" = omni ]; then
      TAKES=${TAKES:-2} PYTHONPATH=/tmp/tools/VoiceStudio /tmp/ovenv/bin/python $P/omni_clone_tts.py "$REF" $EP/metin.txt v > v.log 2>&1 || exit 1
    else
      CB_TEMP=0.6 EXAG=0.5 CFG=0.45 MINR=0.97 TAKES=4 /tmp/cbenv/bin/python $P/clone_tts.py "$REF" $EP/metin.txt v > v.log 2>&1 || exit 1
    fi
    ffmpeg -v error -y -i v.wav -ar 48000 v48.wav; python3 $P/dfn.py v48.wav vdf.wav 15 >/dev/null 2>&1
    bash $P/master_voice.sh vdf.wav vm.wav; python3 $P/tighten.py vm.wav v.json voice || exit 1
    mkdir -p $OUTDIR/ses; ffmpeg -v error -y -i voice.wav -b:a 192k $OUTDIR/ses/${E}_ses.mp3; echo VOICE
  fi
  python3 -c "
import json,os; P=json.load(open('$EP/prompts.json')); json.dump([p for p in P if not os.path.exists('img/'+p['name']+'.png')],open('missing.json','w'))"
  if [ "$(cat missing.json)" != "[]" ]; then (cd $P && KRONIK_MODELS=/tmp/kronikmodels /tmp/sdenv/bin/python gen_images.py $W/missing.json $W/img 1344 768 8 > $W/img.log 2>&1) || exit 1; fi
  # 15 Ara (kullanıcı: bayrak düzgün ve yapay durmasın): "flag":[x,top,h,ground] sahnesine resmî ölçülü bayrak + img2img uyum (bayrak_harmoni.py); bir kez, işaret img/<n>.flag, bayraksız arka plan img/<n>.bg
  python3 -c "import json;[print(p['name'],*p['flag']) for p in json.load(open('$EP/prompts.json')) if p.get('flag')]" | while read n fx ft fh fg; do
    [ -f img/$n.flag ] && continue; [ -f img/$n.bg ] || cp img/$n.png img/$n.bg; rm -f img_hd/$n.png
    KRONIK_MODELS=/tmp/kronikmodels /tmp/sdenv/bin/python $P/bayrak_harmoni.py img/$n.bg img/$n.png $fx $ft $fh $fg ${FLAG_ST:-0.5} >> img.log 2>&1 && touch img/$n.flag || exit 1; done || exit 1
  /tmp/sdenv/bin/python $P/upscale.py img img_hd $MODELS/RealESRGAN_x2plus.pth >> img.log 2>&1 || exit 1; echo IMAGES
  if [ ! -f $OUTDIR/$E.mp4 ]; then
    export PYTHONPATH="$EP:$P" FRAME_EXT=jpg KEEP_JPG=1
    python3 $P/align_words.py voice.wav voice.json words.json
    T=$(python3 $P/compose3d.py plan episode voice.json voice.wav x plan.json)
    N=$(python3 -c "import json;print(int(json.load(open('plan.json'))[-1]['end']*30))"); [ "$(ls frames 2>/dev/null | wc -l)" -ge "$N" ] || python3 $P/stills2frames.py plan.json img_hd $MODELS/da2s.onnx frames; echo FRAMES
    python3 $P/music_gen.py music.wav $(python3 -c "print($T+1)") $MOOD
    CRF=12 PRESET=fast WORDS=words.json MUSIC=music.wav MUSIC_DB=-12 python3 $P/compose3d.py video episode voice.json voice.wav frames raw.mp4
    python3 $P/watermark.py wm.png
    ffmpeg -v error -y -i raw.mp4 -i wm.png -filter_complex "[1:v]format=rgba[w];[0:v][w]overlay=0:0" -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -c:a copy -movflags +faststart $OUTDIR/$E.tmp.mp4 && mv $OUTDIR/$E.tmp.mp4 $OUTDIR/$E.mp4
    [ -f $OUTDIR/$E.mp4 ] && rm -rf frames; echo "VIDEO $E"
  fi
done
echo ALL DONE
