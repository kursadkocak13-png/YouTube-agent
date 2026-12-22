#!/bin/bash
# rshot.sh shot frames out.mp4 — 4 paralel parça
cd "$(dirname "$0")"; sh=$1; N=$2; out=$3; q=$(( (N+3)/4 ))
for i in 0 1 2 3; do a=$((i*q)); n=$(( N-a<q ? N-a : q )); [ $n -le 0 ] && continue
 ( ./render $sh 1080 1920 $a $n | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p part_${sh}_$i.mp4 ) & done; wait
ls part_${sh}_*.mp4 | sort | sed "s/^/file '/;s/$/'/" > l_$sh.txt; ffmpeg -v error -y -f concat -safe 0 -i l_$sh.txt -c copy $out; rm part_${sh}_*.mp4
