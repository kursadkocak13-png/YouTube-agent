# mon.sh <cikti.mp4> <EP> : ara videolar + ses + altyazı -> final (süre plan.json TOT)
set -e; EP=$2; cd $(dirname $0); P=/home/user/youtube-agent/pipeline; MUS=mus.wav   # 115 müziği, 3 sn geçişle uzatılmış
BD=$(python3 -c "import json;print(json.load(open('plan.json'))['BD'])")
python3 sfx.py plan.json hsfx.wav bsfx.wav; python3 cap.py; python3 $P/watermark.py wm.png
for s in $(python3 -c "import json;print(*[x[0] for x in json.load(open('plan.json'))['shots']])"); do echo "file 'v_$s.mp4'"; done > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy body_v.mp4
ffmpeg -v error -y -i bm.wav -i $MUS -i bsfx.wav -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=$BD,asplit=3[v][vk][vs];[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=$(python3 -c "import json;print(json.load(open('plan.json'))['HD'])"),asetpts=PTS-STARTPTS,apad=whole_dur=$BD,atrim=0:$BD,volume=-10dB[m0];[m0][vk]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[m];[2:a]volume=${SG:-0.85}[s0];[s0]aformat=channel_layouts=stereo[s1];[s1][vs]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=300[s];[v][m][s]amix=inputs=3:duration=first:normalize=0,afade=t=out:st=$(python3 -c "print(round($BD-.6,2))"):d=0.6" -ar 48000 body_a.wav
I=(-i body_v.mp4 -i wm.png); G=eq=gamma=1.09:saturation=1.05:contrast=1.02; F="[0:v]$G[g];[g][1:v]overlay=0:0[x]"; k=2
for i in $(python3 -c "import json;print(*range(len(json.load(open('cap.json')))))"); do I+=(-i cap$i.png); read a b < <(python3 -c "import json;print(*json.load(open('cap.json'))[$i])"); F="$F;[x][$k:v]overlay=0:0:enable='between(t,$a,$b)'[x]"; k=$((k+1)); done
ffmpeg -v error -y "${I[@]}" -i body_a.wav -filter_complex "$F" -map "[x]" -map $k:a -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -r 30 -c:a pcm_s16le body.mov
python3 - <<'Q'
import soundfile as sf,numpy as np,subprocess
subprocess.run('ffmpeg -v error -y -i hm.wav -ar 48000 -ac 2 hm48.wav',shell=True,check=True); v,_=sf.read('hm48.wav'); s,_=sf.read('hsfx.wav'); import json; n=int((json.load(open('plan.json'))['HD']-.55)*48000); o=np.zeros((n,2)); o[:min(n,len(v))]+=v[:n]; o+=s[int(.15*48000):][:n]*.75; sf.write('hm_fx.wav',o.astype('float32'),48000)
Q
ffmpeg -v error -y -i v_s0.mp4 -vf "$G" -c:v libx264 -crf 8 -preset fast -pix_fmt yuv420p h0.mp4
HOOK_DIM=.08 HOOK_Y=${HOOK_Y:-800} KALIP=v2 python3 $P/hook_intro.py h0.mp4 "$(python3 -c "import json;print(json.load(open('/home/user/youtube-agent/episodes/$EP/meta.json'))['hook_title'])")" hm_fx.wav $MUS body.mov pre.mp4
ffmpeg -v error -y -i pre.mp4 -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=8,alimiter=limit=0.79:level=false" -t $(python3 -c "import json;print(json.load(open('plan.json'))['TOT'])") -c:a aac -b:a 256k -ar 48000 -movflags +faststart $1
ffprobe -v error -show_entries stream=width,height,r_frame_rate,nb_frames:format=duration,size -of compact $1
