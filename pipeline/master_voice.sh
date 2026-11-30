#!/bin/bash
# master_voice.sh in.wav out.wav  -> warm ("tok"), clear, de-essed narration at -15 LUFS
ffmpeg -v error -y -i "$1" -af "highpass=f=60,\
equalizer=f=120:t=q:w=0.9:g=2.5,\
equalizer=f=380:t=q:w=1.4:g=-1.5,\
equalizer=f=2600:t=q:w=1.2:g=1.5,\
equalizer=f=6500:t=q:w=1.6:g=-3.5,\
deesser=i=0.4:m=0.5:f=0.5:s=o,\
lowpass=f=11500:p=2,\
acompressor=threshold=-22dB:ratio=3:attack=6:release=120:knee=4:makeup=2,\
alimiter=limit=0.89:level=false,\
loudnorm=I=-15:TP=-1.2:LRA=7" -ar 48000 "$2"
