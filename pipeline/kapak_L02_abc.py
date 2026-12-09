from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import sys
SP=sys.argv[1]; OUT=sys.argv[2]; W,H=1280,720
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FS='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
GOLD=(236,186,72)
def base(s,left=True):
    bg=Image.open(f'{SP}/series/L02_hilafet/img_hd/s{s}.png').convert('RGB').resize((W,H),Image.LANCZOS)
    bg=ImageEnhance.Contrast(bg).enhance(1.25); bg=ImageEnhance.Color(bg).enhance(1.15)
    m=Image.new('L',(W,H)); d=ImageDraw.Draw(m)
    for x in range(W):
        v=x if left else W-x
        d.line([(x,0),(x,H)],fill=int(max(0,235-v*0.5)))
    bg=Image.composite(Image.new('RGB',(W,H),(8,6,4)),bg,m)
    v=Image.new('L',(W,H),0); ImageDraw.Draw(v).ellipse((-200,-150,W+200,H+150),fill=255); v=v.filter(ImageFilter.GaussianBlur(120))
    return Image.composite(bg,Image.new('RGB',(W,H),(0,0,0)),v)
def run(s,lines,left=True):
    bg=base(s,left); d=ImageDraw.Draw(bg)
    for (x,y,txt,font,size,fill,sw) in lines:
        f=ImageFont.truetype(FS if font=='s' else F,size)
        d.text((x,y),txt,font=f,fill=fill,stroke_width=sw,stroke_fill=(0,0,0))
    return bg
v=OUT
# A: boş koltuk
a=run(8,[(48,60,'HALİFE',  'f',190,(255,255,255),10),(48,270,'KOLTUĞU','f',190,GOLD,10),(48,500,'BOŞ KALDI','f',120,(255,255,255),8)])
a.save(v+'/L02_a.jpg',quality=90)
# B: kalabalık, kırmızı damga
b=run(12,[(48,40,'ERTESİ GÜN','s',84,GOLD,6),(40,140,'HİLAFET','f',200,(255,255,255),10)])
d=ImageDraw.Draw(b)
st=Image.new('RGBA',(760,140),(0,0,0,0)); sd=ImageDraw.Draw(st)
sd.rectangle((0,0,759,139),fill=(196,24,24,255)); sd.rectangle((6,6,753,133),outline=(255,235,235,255),width=4)
sd.text((380,70),'YOK OLDU',font=ImageFont.truetype(F,104),fill=(255,255,255),anchor='mm')
st=st.rotate(-5,expand=True,resample=Image.BICUBIC); b.paste(st,(30,400),st)
b.save(v+'/L02_b.jpg',quality=90)
# C: iki adam, soru
c=run(10,[(48,50,'O GECE','f',130,GOLD,8),(40,190,'ANKARA\'DA','f',160,(255,255,255),10),(48,380,'NE OLDU?','f',160,(255,255,255),10)])
d=ImageDraw.Draw(c); f=ImageFont.truetype(F,46); q='3 MART 1924'; bx=d.textbbox((0,0),q,font=f)
x0,y0=W-bx[2]-60,H-bx[3]-46; d.rectangle((x0-18,y0-12,x0+bx[2]+18,y0+bx[3]+14),fill=(196,24,24)); d.text((x0,y0),q,font=f,fill=(255,255,255))
c.save(v+'/L02_c.jpg',quality=90)
