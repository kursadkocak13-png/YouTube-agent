# yazi.py — nestalik mısra maskeleri (Noto Nastaliq Urdu, OFL): kelime başına PNG + konumlar
import json; from PIL import Image,ImageDraw,ImageFont
Z='\u200c'; W=['شهزاده'+Z+'لر','گزیده'+Z+'سی','سلطان','محمدم']; VAL=[[300,5,7,1,4,5,30,200],[20,7,10,4,5,60,10],[60,30,9,1,50],[40,8,40,4,40]]; assert sum(map(sum,VAL))==950
F=ImageFont.truetype('font/Nastaliq.ttf',300,layout_engine=ImageFont.Layout.RAQM); F.set_variation_by_axes([600]); K=dict(direction='rtl',language='fa'); WT,HT=3600,1000; line=' '.join(W); L=F.getlength(line,**K); x0=(WT+L)/2; O=[]; full=Image.new('L',(WT,HT),0)
for i,w in enumerate(W):
    pre=' '.join(W[:i])+(' ' if i else ''); xr=x0-F.getlength(pre,**K); im=Image.new('L',(WT,HT),0); ImageDraw.Draw(im).text((xr,600),w,font=F,fill=255,anchor='rs',**K); bb=im.getbbox(); bb=(max(0,bb[0]-8),max(0,bb[1]-8),bb[2]+8,bb[3]+8); im.crop(bb).save(f'w{i}.png'); full.paste(255,(0,0),im)
    letters=w.replace(Z,''); n=len(letters); X=[]; acc=0
    for j in range(n): q=w[:w.index(letters[j],acc)+1] if letters[j] in w[acc:] else w; acc=len(q); X.append(xr-F.getlength(q,**K)+F.getlength(letters[j],**K)*.35)
    X=[min(max(x,bb[0]+20),bb[2]-20) for x in X]; O.append(dict(bb=bb,x=X,v=VAL[i]))
json.dump(dict(W=WT,H=HT,base=600,w=O),open('yazi.json','w')); full.save('full.png')
G=ImageFont.truetype('font/Amiri.ttf',420,layout_engine=ImageFont.Layout.RAQM); im=Image.new('L',(1500,760),0); d=ImageDraw.Draw(im); d.text((750,500),'سنه ٩٥٠',font=G,fill=255,anchor='ms',direction='rtl',language='ar'); im.save('sene.png')
