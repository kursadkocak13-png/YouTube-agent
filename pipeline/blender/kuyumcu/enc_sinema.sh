# enc.sh <shot> : kareler -> ara video (parıltı + hafif vinyet), sonra kareleri sil
cd $(dirname $0); n=$1; N=$(ls fr/$n/????.png | wc -l)
G=(); P="[0:v]format=gbrp,split[a][b];"
if [ -f pus_$n.png ]; then read r g b <<< $(python3 -c "import json;print(*json.load(open('pus.json'))['$n'])"); G=(-loop 1 -framerate 30 -i pus_$n.png)
  P="[0:v]format=yuv444p,hqdn3d=0:0:4:4,format=gbrp,lutrgb=r='val*$r':g='val*$g':b='val*$b'[k];[1:v]format=gbrp[p];[k][p]blend=all_mode=addition:shortest=1,split[a][b];"; fi
ffmpeg -v error -y -framerate 30 -i fr/$n/%04d.png "${G[@]}" -filter_complex "$P[b]scale=270:480:flags=area,lutrgb=r='max(val-165,0)*1.6':g='max(val-165,0)*1.6':b='max(val-175,0)*1.4',gblur=sigma=12,scale=1080:1920:flags=bicubic,format=gbrp[g];[a][g]blend=all_mode=screen:all_opacity=0.35,vignette=PI/8,noise=alls=4:allf=t+u,format=yuv420p[v]" -map "[v]" -frames:v $N -c:v libx264 -crf 9 -preset fast -r 30 v_$n.mp4 && echo ENC $n $N $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 v_$n.mp4)
