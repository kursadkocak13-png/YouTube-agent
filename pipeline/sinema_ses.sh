#!/bin/bash
# sinema_ses.sh in.wav out.wav [islak=0.16] -> fragman anlatıcısı: dolgun bas, paralel sıkıştırma, hafif doygunluk, net tizler, kısa salon yankısı (stereo). Yerel, ücretsiz.
set -e; D=$(mktemp -d); trap 'rm -rf $D' EXIT
ffmpeg -v error -y -i "$1" -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=mono,highpass=f=52:p=2,\
bass=g=4:f=115:w=0.7,equalizer=f=165:t=q:w=1:g=1.5,equalizer=f=330:t=q:w=1.2:g=-3,equalizer=f=3000:t=q:w=1.1:g=3.5,equalizer=f=5200:t=q:w=1.4:g=2,\
deesser=i=0.35:m=0.5:f=0.5:s=o,acompressor=threshold=-24dB:ratio=3:attack=12:release=140:knee=6:makeup=2,asplit=2[d][p];\
[p]acompressor=threshold=-36dB:ratio=10:attack=2:release=90:makeup=6,volume=-9dB[p1];[d][p1]amix=inputs=2:normalize=0,\
aexciter=amount=1.4:drive=5:freq=6000:ceil=14000,volume=1.5dB,asoftclip=type=tanh:oversample=4" -c:a pcm_f32le "$D/a.wav"
python3 - "$D/a.wav" "$D/b.wav" "${3:-0.16}" <<'P'
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
x,sr=sf.read(sys.argv[1]); n=int(1.15*sr); t=np.arange(n)/sr; r=np.random.default_rng(5); pre=int(.024*sr); o=[]
for ch in range(2):
    h=sosfilt(butter(2,[260,5200],'band',fs=sr,output='sos'),r.standard_normal(n)*np.exp(-t*6.4)*np.clip(t/.012,0,1))
    for d,g in ((.011,.5),(.019,.38),(.031,.3)): h[int((d+ch*.0023)*sr)]+=g*4
    h=np.concatenate([np.zeros(pre),h]); h/=np.sqrt((h**2).sum()); y=fftconvolve(x,h)[:len(x)]; y*=np.sqrt((x**2).mean())/max(np.sqrt((y**2).mean()),1e-9); o.append(x+float(sys.argv[3])*y)
sf.write(sys.argv[2],np.stack(o,1).astype('float32'),sr,subtype='FLOAT')
P
ffmpeg -v error -y -i "$D/b.wav" -af "alimiter=limit=0.89:level=false,loudnorm=I=-15:TP=-1.2:LRA=7" -ar 48000 "$2"
