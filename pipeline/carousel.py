# Instagram carousel (1080x1350). Kullanım: python3 carousel.py spec.json outdir
# spec: {"cover":["satır",...], "slides":[{"video":path,"t":sec,"head":"..","body":".."}], "end":["satır",...]}
import json, sys, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W,H=1080,1350; F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FS='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
GOLD=(236,186,72); spec=json.load(open(sys.argv[1])); out=sys.argv[2]
def frame(v,t):
    p=f'{out}/_f.png'; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',v,'-frames:v','1',p],check=True)
    return Image.open(p).convert('RGB').crop((0,0,1080,1350))
def ctext(d,y,s,f,fill,sw=6):
    d.text((W//2,y),s,font=f,fill=fill,anchor='mm',stroke_width=sw,stroke_fill=(0,0,0))
def bgdark(im): return ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(18))).enhance(0.35)
base=frame(spec['slides'][-1]['video'],spec['slides'][-1]['t'])
# kapak
c=bgdark(base); d=ImageDraw.Draw(c); y=430
for i,s in enumerate(spec['cover']):
    ctext(d,y,s,ImageFont.truetype(F if i else FS,120 if i else 80),(255,255,255) if i else GOLD); y+=150 if i else 130
ctext(d,1220,'KAYDIR  →',ImageFont.truetype(F,56),GOLD,4); c.save(f'{out}/01.jpg',quality=92)
for n,sl in enumerate(spec['slides'],2):
    im=frame(sl['video'],sl['t']); d=ImageDraw.Draw(im,'RGBA')
    d.rectangle((0,H-330,W,H),fill=(8,6,4,225))
    ctext(d,H-265,sl['head'],ImageFont.truetype(F,72),GOLD,0)
    y=H-180
    for line in textwrap.wrap(sl['body'],36):
        ctext(d,y,line,ImageFont.truetype(F,44),(255,255,255),0); y+=58
    im.save(f'{out}/{n:02d}.jpg',quality=92)
e=bgdark(base); d=ImageDraw.Draw(e); y=520
for s in spec['end']: ctext(d,y,s,ImageFont.truetype(F,64),(255,255,255)); y+=100
ctext(d,1180,'@kronikayar',ImageFont.truetype(F,60),GOLD,4); e.save(f'{out}/{len(spec["slides"])+2:02d}.jpg',quality=92)
