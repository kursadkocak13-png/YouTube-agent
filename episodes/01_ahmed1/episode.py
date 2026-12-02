import os
from anim_lib import *
def plan(SEG,total):
    m=[(0,'s0','push'),(1,'s1','rise'),(2,'s2','push'),(3,'s3','panR'),(4,'s4','pull'),(5,'s5','panL')]
    st=[0 if i==0 else SEG[i]['start']-0.15 for i,_,_ in m]+[total]
    return [dict(start=st[k],end=st[k+1],set=s,move=mv,mode=None,dust=(s in('s0','s3'))) for k,(_,s,mv) in enumerate(m)]
NO_CAPTION=set()
def overlay(ctx,p,t,d):
    s=p['set']; a=ease((t-0.2)/0.5)
    if s=='s0': a*=1-ease((t-d+0.5)/0.5); text(ctx,"1603",W/2,300,96,PAL['cream'],serif=True,alpha=a,stroke=6); rgb(ctx,PAL['gold'],a); ctx.rectangle(W/2-110*a,325,220*a,4); ctx.fill(); text(ctx,"I. AHMED",W/2,380,44,PAL['gold'],alpha=a,track=8,stroke=4)
    if s=='s1': text(ctx,"SULTANAHMET CAMİİ",W/2,230,50,PAL['cream'],serif=True,alpha=a,stroke=6); text(ctx,"1609 – 1617",W/2,280,30,PAL['gold'],alpha=a,stroke=4)
    if s=='s2': text(ctx,"ŞEHZADE MUSTAFA",W/2,230,52,PAL['cream'],serif=True,alpha=a,stroke=6)
    if s=='s3': text(ctx,"EKBER VE ERŞED",W/2,230,52,PAL['gold'],serif=True,alpha=a,stroke=6); text(ctx,"en yaşlı şehzade tahta",W/2,280,28,PAL['cream'],alpha=a,stroke=4)
    if s=='s5':
        b=ease((t-d+2.4)/0.5); text(ctx,"DEVAMI YARIN",W/2,280,58,PAL['cream'],serif=True,alpha=b,stroke=6,track=4); text(ctx,"Osmanlı Padişahları · Bölüm 1",W/2,335,30,PAL['gold'],alpha=b,stroke=4)
    if p['start']==0 and t<0.4 and os.environ.get('LOOP')!='1': rgb(ctx,(0,0,0),1-ease(t/0.4)); ctx.paint()
