from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import sys
SP=sys.argv[1]; W,H=1280,720
bg=Image.open(SP+'/series/L01_surgun/img_hd/s2.png').convert('RGB')
bg=bg.crop((110,120,110+1700,120+956)).resize((W,H),Image.LANCZOS)
bg=ImageEnhance.Contrast(bg).enhance(1.25); bg=ImageEnhance.Color(bg).enhance(1.15)
# soldan karartma + vinyet
m=Image.new('L',(W,H)); d=ImageDraw.Draw(m)
for x in range(W): d.line([(x,0),(x,H)],fill=int(max(0,240-x*0.55)))
bg=Image.composite(Image.new('RGB',(W,H),(8,6,4)),bg,m)
v=Image.new('L',(W,H),0); ImageDraw.Draw(v).ellipse((-200,-150,W+200,H+150),fill=255); v=v.filter(ImageFilter.GaussianBlur(120))
bg=Image.composite(bg,Image.new('RGB',(W,H),(0,0,0)),v)
d=ImageDraw.Draw(bg)
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FS='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def t(xy,s,f,fill,sw=8): d.text(xy,s,font=f,fill=fill,stroke_width=sw,stroke_fill=(0,0,0))
t((48,40),'1924',ImageFont.truetype(FS,92),(236,186,72),6)
t((40,140),'155',ImageFont.truetype(F,250),(255,255,255),10)
t((48,400),'KİŞİ',ImageFont.truetype(F,120),(255,255,255),8)
# kırmızı damga
st=Image.new('RGBA',(560,130),(0,0,0,0)); sd=ImageDraw.Draw(st)
sd.rectangle((0,0,559,129),fill=(196,24,24,255)); sd.rectangle((6,6,553,123),outline=(255,235,235,255),width=4)
sd.text((280,65),'SÜRGÜN',font=ImageFont.truetype(F,96),fill=(255,255,255),anchor='mm')
st=st.rotate(-6,expand=True,resample=Image.BICUBIC); bg.paste(st,(30,540),st)
d=ImageDraw.Draw(bg)
f=ImageFont.truetype(F,46); q='GERİ DÖNEBİLDİLER Mİ?'; bx=d.textbbox((0,0),q,font=f)
x0,y0=W-bx[2]-60,H-bx[3]-46; d.rectangle((x0-18,y0-12,x0+bx[2]+18,y0+bx[3]+14),fill=(10,8,6))
d.text((x0,y0),q,font=f,fill=(236,186,72))
bg.save(sys.argv[2],quality=92)
