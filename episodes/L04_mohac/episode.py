# Uzun video (yatay 16:9) bölüm modülü: meta.json'daki sahneler 'frm' satırından başlar; bölüm başlıkları ve alt etiketler.
import json, os
from anim_lib import *
META=json.load(open(os.path.join(os.path.dirname(__file__),'meta.json')))
def plan(SEG,total):
    sc=META['scenes']; st=[0 if i==0 else SEG[s['frm']]['start']-0.15 for i,s in enumerate(sc)]+[total]
    return [dict(start=st[k],end=st[k+1],set=s.get("img",f"s{k}"),k=k,move=s['move'],mode=None,dust=(k%3==0)) for k,s in enumerate(sc)]
NO_CAPTION=set()
def overlay(ctx,p,t,d):
    k=p['k']; sc=META['scenes'][k]; last=k==len(META['scenes'])-1
    if sc['chapter']:
        a=ease((t-0.3)/0.6)*(1-ease((t-4.2)/0.6))
        if a>0:
            rgb(ctx,(0,0,0),0.35*a); ctx.rectangle(0,0,W,H); ctx.fill()
            if '|' in sc['chapter']:
                sm,big=sc['chapter'].split('|'); text(ctx,sm,W/2,300,30,PAL['gold'],alpha=a,track=8,stroke=4)
                text(ctx,big,W/2,370,64,PAL['cream'],serif=True,alpha=a,stroke=6,track=3); rgb(ctx,PAL['gold'],a); ctx.rectangle(W/2-120*a,395,240*a,3); ctx.fill()
            else:
                text(ctx,sc['chapter'],W/2,340,84,PAL['cream'],serif=True,alpha=a,stroke=6,track=3); rgb(ctx,PAL['gold'],a); ctx.rectangle(W/2-130*a,368,260*a,4); ctx.fill()
    if sc['label']:
        a=ease((t-0.4)/0.5)*(1-ease((t-5.5)/0.5))
        if a>0:
            ctx.select_font_face("DejaVu Sans",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(26)
            w=ctx.text_extents(sc['label']).x_advance+48; rgb(ctx,(0,0,0),0.55*a); rrect(ctx,60,60+40,w,48,6); ctx.fill()
            rgb(ctx,PAL['gold'],a); ctx.rectangle(60,100,5,48); ctx.fill()
            rgb(ctx,PAL['cream'],a); ctx.move_to(84,133); ctx.show_text(sc['label'])
    if last:
        b=ease((t-d+5)/0.6)
        text(ctx,META['end'][0],W/2,250,34,PAL['gold'],alpha=b,track=8,stroke=4); text(ctx,META['end'][1],W/2,320,62,PAL['cream'],serif=True,alpha=b,stroke=6)
    if p['start']==0 and t<0.5: rgb(ctx,(0,0,0),1-ease(t/0.5)); ctx.paint()
