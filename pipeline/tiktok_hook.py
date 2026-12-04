# TikTok sürümü: ilk 1.6 sn ekranın üstüne büyük soru yazısı. Kullanım: python3 tiktok_hook.py in.mp4 "Soru?" out.mp4
import sys, subprocess, textwrap, os
from PIL import Image, ImageDraw, ImageFont
src,q,out=sys.argv[1:4]; W,H=1080,1920
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
tu=lambda s: s.replace('i','İ').replace('ı','I').upper()
lines=textwrap.wrap(tu(q) if len(q)<40 else q,16); f=ImageFont.truetype(F,96 if len(lines)<=3 else 80)
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
lh=f.size+22; h=lh*len(lines)+80; y0=360
d.rounded_rectangle((60,y0,W-60,y0+h),36,fill=(10,8,6,215),outline=(236,186,72,255),width=6)
y=y0+40+lh//2
for l in lines: d.text((W//2,y),l,font=f,fill=(255,255,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0)); y+=lh
png=out+'.hook.png'; im.save(png)
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',png,'-filter_complex',"[0:v][1:v]overlay=0:0:enable='lt(t,1.6)'",
 '-c:v','libx264','-crf','18','-preset','medium','-c:a','copy','-movflags','+faststart',out],check=True)
os.remove(png)
