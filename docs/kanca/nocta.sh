#!/bin/bash
# nocta.sh: hazır Shorts'u altyazıda CTA ("Devamı yarın / abone ol") olmadan yeniden üretir, CTA'dan önce keser,
# sonra kanca sorusu + intro + ABONE OL outro ekler -> indir/ki/<ep>.mp4.  Girdi: hq tsv (ep \t soru)
R=/home/user/youtube-agent; P=$R/pipeline; S=/tmp/claude-0/-home-user-youtube-agent/3c91146d-69c5-5fe2-a11d-47145543bfdf/scratchpad
MODELS=/tmp/claude-0/-home-user/3c91146d-69c5-5fe2-a11d-47145543bfdf/scratchpad/models
while IFS=$'\t' read -u 3 E Q; do
  W=$S/series/$E; EP=$R/episodes/$E; H=$W/hook; cd $W || continue
  CUT=$(python3 - <<'PY'
import json
w=json.load(open('words.json')); CTA={'devamı','sıradaki','kaçırmamak','abone','takip'}
ci=next((i for i,r in enumerate(w) if r[1].lower().strip('.,?!') in CTA),len(w))
json.dump(w[:ci],open('words_nocta.json','w'),ensure_ascii=False)
print(round(w[ci-1][3]+0.5,2))
PY
)
  export PYTHONPATH="$EP:$P"; rm -rf frames
  python3 $P/stills2frames.py plan.json img_hd $MODELS/da2s.onnx frames </dev/null > nocta.log 2>&1 || { echo "HATA $E frames"; continue; }
  CRF=10 PRESET=fast LOOP=0 WORDS=words_nocta.json MUSIC=music.wav MUSIC_DB=-10 python3 $P/compose3d.py video episode voice.json voice.wav frames raw_nocta.mp4 </dev/null >> nocta.log 2>&1 || { echo "HATA $E compose"; continue; }
  F=$(python3 -c "print($CUT-0.3)")
  ffmpeg -nostdin -v error -y -i raw_nocta.mp4 -i wm.png -t $CUT -filter_complex "[1:v]format=rgba[w];[0:v][w]overlay=0:0,fade=t=out:st=$F:d=0.3[v];[0:a]afade=t=out:st=$F:d=0.3[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k $H/main.mp4
  rm -rf frames raw_nocta.mp4
  python3 $P/hook_intro.py $H/h0.mp4 "$Q" $H/hm.wav music.wav $H/main.mp4 $R/indir/ki/$E.mp4 </dev/null > $H/hi3.log 2>&1 && echo "OK $E $(ffprobe -v error -show_entries format=duration -of csv=p=0 $R/indir/ki/$E.mp4)" || echo "HATA $E intro"
done 3< "$1"
