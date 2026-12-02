import os
from anim_lib import *
def plan(SEG,total):
    m=[(0,'s0','push'),(1,'s1','panR'),(2,'s2','push'),(3,'s3','pull'),(4,'map','push'),(5,'s5','push')]
    st=[0 if i==0 else SEG[i]['start']-0.15 for i,_,_ in m]+[total]
    return [dict(start=st[k],end=st[k+1],set=s,move=mv,mode=None,dust=False) for k,(_,s,mv) in enumerate(m)]
NO_CAPTION=set()
def overlay(ctx,p,t,d):
    s=p['set']; a=ease((t-0.2)/0.5)
    if s=='s0': a*=1-ease((t-d+0.5)/0.5); text(ctx,"1326",W/2,300,96,PAL['cream'],serif=True,alpha=a,stroke=6); rgb(ctx,PAL['gold'],a); ctx.rectangle(W/2-110*a,325,220*a,4); ctx.fill(); text(ctx,"BURSA",W/2,380,40,PAL['gold'],alpha=a,track=10,stroke=4)
    if s=='s1': text(ctx,"ORHAN GAZİ",W/2,230,62,PAL['cream'],serif=True,alpha=a,stroke=6,track=3)
    if s=='s2': text(ctx,"İLK BÜYÜK BAŞKENT",W/2,230,48,PAL['gold'],serif=True,alpha=a,stroke=6)
    if s=='s3': text(ctx,"İLK OSMANLI AKÇESİ",W/2,230,46,PAL['cream'],serif=True,alpha=a,stroke=6); text(ctx,"rivayete göre 1327",W/2,280,28,PAL['gold'],alpha=a,stroke=4)
    if s=='map': text(ctx,"BEYLİKTEN DEVLETE",W/2,230,48,(0.45,0.05,0.05),serif=True,alpha=a,stroke=0)
    if s=='s5':
        b=ease((t-d+2.4)/0.5); text(ctx,"DEVAMI YARIN",W/2,280,58,PAL['cream'],serif=True,alpha=b,stroke=6,track=4); text(ctx,"Osmanlı Padişahları",W/2,335,30,PAL['gold'],alpha=b,stroke=4)
    if p['start']==0 and t<0.4 and os.environ.get('LOOP')!='1': rgb(ctx,(0,0,0),1-ease(t/0.4)); ctx.paint()
