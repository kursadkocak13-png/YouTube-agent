import os
from anim_lib import *
def plan(SEG,total):
    m=[(0,'s0','push'),(1,'s0','pull'),(2,'s2','push'),(3,'map','push'),(4,'s5bg','push'),(5,'s6','push'),(6,'s7','push'),(7,'s10','pull')]
    st=[0 if i==0 else SEG[i]['start']-0.15 for i,_,_ in m]+[total]
    P=[dict(start=st[k],end=st[k+1],set=s,move=mv,mode=None,dust=False) for k,(_,s,mv) in enumerate(m)]
    P[3]['map']='cyprus'
    P[2].update(fx='smoke',points=[(0.42,0.55),(0.62,0.47),(0.3,0.62)])
    P[4].update(fx='jet',cutout='/tmp/claude-0/-home-user-youtube-agent/3c91146d-69c5-5fe2-a11d-47145543bfdf/scratchpad/topel/bl/jet_cutout.png',move='push')
    P[7].update(fx='flag')
    return P
NO_CAPTION=set()
def overlay(ctx,p,t,d):
    s=p['set']; a=ease((t-0.2)/0.5); k=round(p['start'],2)
    if s=='s0' and k==0: text(ctx,"GÜNDEMDEKİ İSİM",W/2,250,46,PAL['gold'],serif=True,alpha=a,stroke=6,track=3)
    if s=='s0' and k>0: text(ctx,"CENGİZ TOPEL",W/2,250,68,PAL['cream'],serif=True,alpha=a,stroke=6,track=3); text(ctx,"kimdi?",W/2,305,34,PAL['gold'],alpha=a,stroke=4)
    if s=='s2': text(ctx,"8 AĞUSTOS 1964",W/2,250,62,PAL['cream'],serif=True,alpha=a,stroke=6); text(ctx,"ERENKÖY · KIBRIS",W/2,305,32,PAL['gold'],alpha=a,stroke=4,track=4)
    if s=='map': text(ctx,"TÜRK JETLERİ HAVALANDI",W/2,240,42,(0.45,0.05,0.05),serif=True,alpha=a)
    if s=='s5bg': text(ctx,"F-100 · VURULDU",W/2,250,50,PAL['cream'],serif=True,alpha=ease((t-0.8)/0.5),stroke=6)
    if s=='s7': text(ctx,"29 YAŞINDA",W/2,250,64,PAL['cream'],serif=True,alpha=ease((t-1.2)/0.5),stroke=6,track=4)
    if s=='s10':
        text(ctx,"ŞEHİT YÜZBAŞI",W/2,230,40,PAL['gold'],serif=True,alpha=a,stroke=5,track=4)
        text(ctx,"CENGİZ TOPEL",W/2,300,72,PAL['cream'],serif=True,alpha=a,stroke=6,track=2)
        text(ctx,"1934 – 1964",W/2,350,32,PAL['gold'],alpha=a,stroke=4,track=6)
        b=ease((t-1.0)/0.6); text(ctx,"Ruhu şad, mekânı cennet olsun",W/2,410,32,PAL['white'],bold=False,alpha=b,stroke=4)
    if p['start']==0 and t<0.4 and os.environ.get('LOOP')!='1': rgb(ctx,(0,0,0),1-ease(t/0.4)); ctx.paint()
