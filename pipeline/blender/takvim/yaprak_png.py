# takvim yaprakları: büyük rakam + Osmanlıca ay adı (o yılların çok dilli duvar takvimleri gibi)
from PIL import Image,ImageDraw,ImageFont,features
S='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; A='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ar=lambda n:''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(n))
AY=dict(subat='شباط',mart='مارت',ko='كانون اول',ks='كانون ثانی')
def yap(n,ay,yil,fn,red=False):
    W,H=512,704; im=Image.new('RGB',(W,H),'#f4ead2'); d=ImageDraw.Draw(im); d.rectangle((0,0,W,150),fill='#9c1f1c'); f=lambda p,s:ImageFont.truetype(p,s)
    d.text((W/2,72),AY[ay],font=f(A,78),fill='#fff3da',anchor='mm',direction='rtl',language='ar'); d.text((W/2,385),str(n),font=f(S,330 if n>9 else 380),fill='#9c1f1c' if red else '#1d120c',anchor='mm')
    d.line((40,590,W-40,590),fill='#b59b6c',width=5); d.text((110,645),ar(n),font=f(A,70),fill='#3a2a1c',anchor='mm'); d.text((W-130,645),ar(yil),font=f(A,62),fill='#9c1f1c',anchor='mm'); d.rectangle((6,6,W-7,H-7),outline='#c9b283',width=5); im.save(f'tex/{fn}.png')
for n in range(15,29): yap(n,'subat',1332,f's{n}')
yap(1,'mart',1333,'m1',True); yap(31,'ko',1333,'k31'); yap(1,'ks',1334,'o1',True)
from glob import glob
t=Image.new('RGB',(4*256,352)); [t.paste(Image.open(f'tex/{x}.png').resize((256,352)),(i*256,0)) for i,x in enumerate(('s15','m1','k31','o1'))]; t.save('qa/yap.png')
def avr(n,ay,fn,red=False):   # Avrupa takvimi yaprağı (Fransızca)
    W,H=512,704; im=Image.new('RGB',(W,H),'#f1ede2'); d=ImageDraw.Draw(im); d.rectangle((0,0,W,150),fill='#1f3f6e'); f=lambda s:ImageFont.truetype(S,s)
    d.text((W/2,76),ay,font=f(74),fill='#f4f0e4',anchor='mm'); d.text((W/2,385),str(n),font=f(330 if n>9 else 380),fill='#1f3f6e' if red else '#1d120c',anchor='mm'); d.line((40,590,W-40,590),fill='#9aa6b8',width=5); d.text((W/2,645),'1917',font=f(66),fill='#1f3f6e',anchor='mm'); d.rectangle((6,6,W-7,H-7),outline='#b9c0cc',width=5); im.save(f'tex/{fn}.png')
avr(28,'FÉVRIER','a28'); avr(1,'MARS','a1',True)
