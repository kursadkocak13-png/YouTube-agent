from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import math
S="/tmp/claude-0/-home-user-youtube-agent/3c91146d-69c5-5fe2-a11d-47145543bfdf/scratchpad/series/L06_topkapi/img_hd/s19.png"
O="/home/user/youtube-agent/indir/kimlik/"
F="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FI="/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf"
GOLD=(226,190,120); CREAM=(246,234,206); BORDO=(122,31,43)
# banner
b=Image.open(S).convert("RGB").resize((2560,1440),Image.LANCZOS).filter(ImageFilter.GaussianBlur(7))
b=ImageEnhance.Brightness(b).enhance(0.42)
ov=Image.new("RGB",b.size,(60,10,20)); b=Image.blend(b,ov,0.35)
d=ImageDraw.Draw(b)
def ctext(d,y,t,f,fill,W=2560,sh=True):
    w=d.textlength(t,font=f)
    x=(W-w)/2
    if sh: d.text((x+4,y+4),t,font=f,fill=(20,5,8))
    d.text((x,y),t,font=f,fill=fill)
f1=ImageFont.truetype(F,190); f2=ImageFont.truetype(FI,66)
ctext(d,560,"Divan Defteri",f1,CREAM)
d.line([(1000,800),(1560,800)],fill=GOLD,width=4)
d.ellipse([1270,788,1290,808],fill=GOLD)
ctext(d,830,"Osmanlı'nın perde arkası • Her gün bir hikâye",f2,GOLD)
b.save(O+"banner.png")
k=b.convert("RGB").copy(); dk=ImageDraw.Draw(k)
x0,y0=(2560-1546)//2,(1440-423)//2
dk.rectangle([x0,y0,x0+1546,y0+423],outline=(0,255,0),width=3)
k.resize((1280,720)).save(O+"banner_kontrol.jpg",quality=88)
# profil
P=800
p=Image.new("RGB",(P,P),BORDO); d=ImageDraw.Draw(p)
for r in range(400,0,-4):
    c=int(18*(1-r/400)); d.ellipse([400-r,400-r,400+r,400+r],fill=(122+c,31+c//2,43+c//2))
d.ellipse([60,60,740,740],outline=GOLD,width=8)
d.ellipse([80,80,720,720],outline=(180,140,80),width=3)
fm=ImageFont.truetype(F,300)
t="DD"; w=d.textlength(t,font=fm)
d.text(((P-w)/2+5,225+5),t,font=fm,fill=(60,10,18))
d.text(((P-w)/2,225),t,font=fm,fill=CREAM)
d.line([(250,545),(550,545)],fill=GOLD,width=5)
fs=ImageFont.truetype(FI,70); t="Divan Defteri"; w=d.textlength(t,font=fs)
d.text(((P-w)/2,565),t,font=fs,fill=GOLD)
p.save(O+"profil.png")
m=Image.new("L",(P,P),0); ImageDraw.Draw(m).ellipse([0,0,P-1,P-1],fill=255)
c=Image.new("RGB",(P,P),(40,40,40)); c.paste(p,(0,0),m)
out=Image.new("RGB",(420+110,420),(40,40,40))
out.paste(c.resize((400,400),Image.LANCZOS),(10,10)); out.paste(c.resize((98,98),Image.LANCZOS),(420,10))
out.save(O+"profil_kontrol.png")
