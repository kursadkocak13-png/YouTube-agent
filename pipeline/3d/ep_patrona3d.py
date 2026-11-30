import json,sys
from anim_lib import *
def plan(SEG,total):
    m=[(0,'city',None),(2,'bazaar',None),(3,'name',None),(4,'garden',None),(5,'crowd',None),(6,'gate',None),(7,'throne','sacrifice'),(8,'throne','abdicate'),(10,'wilt',None),(11,'door',None)]
    st=[0 if i==0 else SEG[i]['start']-0.15 for i,_,_ in m]+[total]
    return [dict(start=st[k],end=st[k+1],set=s,mode=mo) for k,(_,s,mo) in enumerate(m)]
NO_CAPTION={0,1}
def overlay(ctx,p,t,d):
    s=p['set']; a=ease((t-0.3)/0.5)
    if s=='city':
        a*=1-ease((t-d+0.4)/0.4); text(ctx,"28 EYLÜL 1730",W/2,470,74,PAL['cream'],serif=True,alpha=a,stroke=5)
        rgb(ctx,PAL['gold'],a); ctx.rectangle(W/2-130*a,500,260*a,4); ctx.fill(); text(ctx,"İSTANBUL",W/2,560,38,PAL['gold'],alpha=a,track=8,stroke=3)
    if s=='bazaar': text(ctx,"BEYAZIT ÇARŞISI",W/2,240,40,PAL['cream'],serif=True,alpha=a,stroke=4,track=4)
    if s=='name': text(ctx,"PATRONA HALİL",W/2,260,70,PAL['gold'],serif=True,alpha=ease(t/0.3),stroke=5); text(ctx,"hamam tellağı",W/2,315,32,PAL['cream'],alpha=ease(t/0.3),stroke=3)
    if s=='garden': text(ctx,"LALE DEVRİ SARAYI",W/2,240,42,PAL['gold'],serif=True,alpha=a,stroke=4); text(ctx,"…halk pahalılıktan bunalmıştı",W/2,300,30,PAL['cream'],alpha=ease((t-1.5)/0.5),stroke=3)
    if s=='crowd':
        k=int(lerp(7,5000,ease(t/d)**2)); text(ctx,f"{k:,}".replace(',','.')+" kişi",W/2,260,66,PAL['gold'],serif=True,stroke=5); text(ctx,"3 GÜN",W/2,320,32,PAL['cream'],track=6,stroke=3)
    if s=='gate': text(ctx,"“İBRAHİM PAŞA'YI",W/2,215,46,PAL['cream'],serif=True,alpha=a,stroke=5); text(ctx,"İSTİYORUZ!”",W/2,275,46,PAL['red'],serif=True,alpha=a,stroke=5)
    if s=='throne' and p['mode']=='sacrifice': text(ctx,"III. AHMED",W/2,240,50,PAL['gold'],serif=True,alpha=a,stroke=5); text(ctx,"ve sadrazamı Nevşehirli İbrahim Paşa",W/2,295,26,PAL['cream'],alpha=a,stroke=3)
    if s=='throne' and p['mode']=='abdicate' and t>d*0.55: text(ctx,"TAHT BOŞ",W/2,260,64,PAL['cream'],serif=True,alpha=ease((t-d*0.55)/0.5),stroke=5,track=6)
    if s=='wilt': text(ctx,"LALE DEVRİ",W/2,260,74,PAL['gold'],serif=True,stroke=5); text(ctx,"1718 - 1730",W/2,320,34,PAL['cream'],track=6,stroke=3)
    if s=='door': text(ctx,"25 KASIM 1730",W/2,230,58,PAL['cream'],serif=True,alpha=ease((t-d*0.85)/0.4),stroke=5)
    if t<0.2 and p['start']>0: rgb(ctx,(0,0,0),1-ease(t/0.2)); ctx.paint()           # dip from black at cuts
    if t>d-0.12: rgb(ctx,(0,0,0),ease((t-(d-0.12))/0.12)); ctx.paint()
