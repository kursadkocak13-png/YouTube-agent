import os
from anim_lib import *
def plan(SEG,total):
    m=[(0,'s0','push'),(1,'map','push'),(2,'s2','panR'),(3,'s3','push'),(4,'s4','pull'),(5,'s5','push')]
    st=[0 if i==0 else SEG[i]['start']-0.15 for i,_,_ in m]+[total]
    return [dict(start=st[k],end=st[k+1],set=s,move=mv,mode=None,dust=(s in('s0','s4'))) for k,(_,s,mv) in enumerate(m)]
NO_CAPTION=set()
def overlay(ctx,p,t,d):
    s=p['set']; a=ease((t-0.2)/0.5)
    if s=='s0': a*=1-ease((t-d+0.5)/0.5); text(ctx,"1326",W/2,300,96,PAL['cream'],serif=True,alpha=a,stroke=6); rgb(ctx,PAL['gold'],a); ctx.rectangle(W/2-110*a,325,220*a,4); ctx.fill(); text(ctx,"BURSA",W/2,380,40,PAL['gold'],alpha=a,track=10,stroke=4)
    if s=='map': text(ctx,"YILLAR SÜREN KUŞATMA",W/2,230,46,(0.45,0.05,0.05),serif=True,alpha=a,stroke=0)
    if s=='s2': text(ctx,"ABLUKA",W/2,230,58,PAL['cream'],serif=True,alpha=a,stroke=6,track=6)
    if s=='s3': text(ctx,"TESLİM",W/2,230,58,PAL['gold'],serif=True,alpha=a,stroke=6,track=6); text(ctx,"ORHAN GAZİ",W/2,282,30,PAL['cream'],alpha=a,stroke=4,track=4)
    if s=='s4': text(ctx,"OSMAN GAZİ",W/2,230,52,PAL['cream'],serif=True,alpha=a,stroke=6); text(ctx,"rivayete göre",W/2,280,28,PAL['gold'],alpha=a,stroke=4)
    if s=='s5':
        text(ctx,"İLK BÜYÜK BAŞKENT",W/2,230,46,PAL['gold'],serif=True,alpha=a*(1-ease((t-d+3)/0.4)),stroke=6)
        b=ease((t-d+2.4)/0.5); text(ctx,"DEVAMI YARIN",W/2,280,58,PAL['cream'],serif=True,alpha=b,stroke=6,track=4); text(ctx,"Osmanlı Padişahları",W/2,335,30,PAL['gold'],alpha=b,stroke=4)
    if p['start']==0 and t<0.4 and os.environ.get('LOOP')!='1': rgb(ctx,(0,0,0),1-ease(t/0.4)); ctx.paint()
