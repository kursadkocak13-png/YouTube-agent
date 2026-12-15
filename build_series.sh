#!/bin/bash
# Resumable batch build: bash build_series.sh ep1 ep2 ...  (each step is skipped if its output exists,
# so after a restart simply run it again). Env: REF voice reference, W_ROOT work dir, MODELS dir with da2s.onnx
R=$(cd "$(dirname "$0")" && pwd); P=$R/pipeline; OUTDIR=${OUTDIR:-/home/user/animasyon}
for E in "$@"; do
  EP=$R/episodes/$E; W=$W_ROOT/$E; mkdir -p $W/img; cd $W || exit 1
  MOOD=$(python3 -c "import json;print(json.load(open('$EP/meta.json')).get('mood','epic'))" 2>/dev/null || echo epic)
  echo "== $E"
  if [ ! -f voice.json ]; then
    if [ "${TTS:-omni}" = omni ]; then   # 14 Ara kullanıcı: OmniVoice "çok iyi kalite" -> varsayılan; eski ses: TTS=cb
      TAKES=${TAKES:-2} PYTHONPATH=/tmp/tools/VoiceStudio /tmp/ovenv/bin/python $P/omni_clone_tts.py "$REF" $EP/metin.txt v > v.log 2>&1 || exit 1
    else
      CB_TEMP=0.6 EXAG=0.5 CFG=0.45 MINR=0.97 TAKES=${TAKES:-2} /tmp/cbenv/bin/python $P/clone_tts.py "$REF" $EP/metin.txt v > v.log 2>&1 || exit 1
    fi
    ffmpeg -v error -y -i v.wav -ar 48000 v48.wav; python3 $P/dfn.py v48.wav vdf.wav 15 >/dev/null 2>&1
    bash $P/master_voice.sh vdf.wav vm.wav; python3 $P/tighten.py vm.wav v.json voice || exit 1
    ffmpeg -v error -y -i voice.wav -b:a 192k $OUTDIR/ses/${E}_ses.mp3; grep chose v.log
  fi
  python3 -c "
import json,os; P=json.load(open('$EP/prompts.json')); json.dump([p for p in P if not os.path.exists('img/'+p['name']+'.png')],open('missing.json','w'))"
  if [ "$(cat missing.json)" != "[]" ]; then (cd $P && IMG_STYLE="$(python3 -c "import json;print(json.load(open('$EP/meta.json')).get('img_style',', detailed digital oil painting, historical illustration, cinematic, golden hour light, painterly'))")" KRONIK_MODELS=/tmp/kronikmodels /tmp/sdenv/bin/python gen_images.py $W/missing.json $W/img > $W/img.log 2>&1) || exit 1; fi
  # 15 Ara (kullanıcı: bayrak düzgün ve yapay durmasın): "flag":[x,top,h,ground] sahnesine resmî ölçülü bayrak + img2img uyum (bayrak_harmoni.py); bir kez, işaret img/<n>.flag, bayraksız arka plan img/<n>.bg
  python3 -c "import json;[print(p['name'],*p['flag']) for p in json.load(open('$EP/prompts.json')) if p.get('flag')]" | while read n fx ft fh fg; do
    [ -f img/$n.flag ] && continue; [ -f img/$n.bg ] || cp img/$n.png img/$n.bg; rm -f img_hd/$n.png
    KRONIK_MODELS=/tmp/kronikmodels /tmp/sdenv/bin/python $P/bayrak_harmoni.py img/$n.bg img/$n.png $fx $ft $fh $fg ${FLAG_ST:-0.5} >> img.log 2>&1 && touch img/$n.flag || exit 1; done || exit 1
  UPW=${UPW:-$MODELS/RealESRGAN_x2plus.pth}; SH=img
  if [ -f "$UPW" ]; then /tmp/sdenv/bin/python $P/upscale.py img img_hd "$UPW" >> img.log 2>&1 || exit 1; SH=img_hd; fi
  if [ ! -f $OUTDIR/$E.mp4 ]; then
    export PYTHONPATH="$EP:$P"; rm -rf frames
    case $E in H*) [ -f $EP/episode.py ] || { export EPISODE_META=$EP/meta.json; mkdir -p $W/shim; echo "from episode_hikaye import *" > $W/shim/episode.py; export PYTHONPATH="$W/shim:$EP:$P"; } ;; esac
    python3 $P/align_words.py voice.wav voice.json words.json
    T=$(python3 $P/compose3d.py plan episode voice.json voice.wav x plan.json)
    case $E in H*) python3 $P/hikaye_sfx.py plan.json sfx.wav && export SFX=$W/sfx.wav ;; esac
    while python3 -c "import json,os,sys;m=json.load(open('$EP/meta.json'));sys.exit(0 if m.get('clipmap') and not os.path.exists('clips.json') else 1)"; do sleep 20; done
    python3 $P/stills2frames.py plan.json $SH $MODELS/da2s.onnx frames
    MD=$(python3 -c "print($T+(1.5 if '${LOOP:-0}'=='1' else 1))"); LOOP=${LOOP:-0} python3 $P/music_gen.py music.wav $MD $MOOD
    [ "${SIGNATURE:-0}" = 1 ] && python3 $P/signature.py mix music.wav music.wav
    CRF=10 PRESET=fast LOOP=${LOOP:-0} WORDS=words.json MUSIC=music.wav MUSIC_DB=-10 python3 $P/compose3d.py video episode voice.json voice.wav frames raw.mp4
    python3 $P/watermark.py wm.png
    ffmpeg -v error -y -i raw.mp4 -i wm.png -filter_complex "[1:v]format=rgba[w];[0:v][w]overlay=0:0" -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -c:a copy -movflags +faststart $OUTDIR/$E.tmp.mp4 && if [ "${LOOP:-0}" = 1 ]; then python3 $P/loop_end.py $OUTDIR/$E.tmp.mp4 $OUTDIR/$E.mp4 && rm -f $OUTDIR/$E.tmp.mp4 $OUTDIR/$E.mp4.first.png; else mv $OUTDIR/$E.tmp.mp4 $OUTDIR/$E.mp4; fi
    rm -rf frames; echo "VIDEO $E"
  fi
done
echo ALL DONE
