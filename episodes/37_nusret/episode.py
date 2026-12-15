import os
from anim_lib import *
import json, os
META=json.load(open(os.path.join(os.path.dirname(__file__),'meta.json')))
def plan(SEG,total):
    m=[(i,f"s{i}",sc['move']) for i,sc in enumerate(META['scenes'])]
    st=[0 if i==0 else SEG[i]['start']-0.15 for i,_,_ in m]+[total]
    return [dict(start=st[k],end=st[k+1],set=s,move=mv,mode=None,dust=(k in (0,2))) for k,(_,s,mv) in enumerate(m)]
NO_CAPTION=set()
def overlay(ctx,p,t,d):
    k=int(p['set'][1:]); sc=META['scenes'][k]; a=ease((t-0.2)/0.5); last=k==len(META['scenes'])-1
    if last: a*=1-ease((t-d+3)/0.4)
    if k==0 and sc['title'][:1].isdigit():
        a*=1-ease((t-d+0.5)/0.5); text(ctx,sc['title'],W/2,300,96,PAL['cream'],serif=True,alpha=a,stroke=6); rgb(ctx,PAL['gold'],a); ctx.rectangle(W/2-110*a,325,220*a,4); ctx.fill()
        if sc['sub']: text(ctx,sc['sub'],W/2,380,42,PAL['gold'],alpha=a,track=8,stroke=4)
    else:
        if sc['title']: text(ctx,sc['title'],W/2,230,54 if len(sc['title'])<16 else 44,PAL['cream'] if k%2==0 else PAL['gold'],serif=True,alpha=a,stroke=6,track=2)
        if sc['sub']: text(ctx,sc['sub'],W/2,282,30,PAL['gold'] if k%2==0 else PAL['cream'],alpha=a,stroke=4,track=2)
    if last and META.get("end"):
        b=ease((t-d+2.4)/0.5); text(ctx,META.get("end",["DEVAMI YARIN"])[0],W/2,280,58,PAL['cream'],serif=True,alpha=b,stroke=6,track=4); text(ctx,META.get("end",["","Osmanlı Padişahları"])[1],W/2,335,30,PAL['gold'],alpha=b,stroke=4)
    if p['start']==0 and t<0.4 and os.environ.get('LOOP')!='1': rgb(ctx,(0,0,0),1-ease(t/0.4)); ctx.paint()
