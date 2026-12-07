# Hikâye Reel generic episode module (H* bölümleri). meta.json: title, scenes[].tag/move, end
import os, json
from anim_lib import *
META=json.load(open(os.environ['EPISODE_META']))
SC=META['scenes']
def plan(SEG,total):
    st=[0 if i==0 else SEG[i]['start']-0.15 for i in range(len(SC))]+[total]
    return [dict(start=st[k],end=st[k+1],set=('map' if sc.get('route') else f"s{k}"),k=k,route=sc.get('route'),move=sc.get('move','push'),mode=None,dust=(k%3==0)) for k,sc in enumerate(SC)]
NO_CAPTION=set()
def _wrap(ctx,s,size,maxw):
    ctx.select_font_face("DejaVu Sans",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    lines=[[]]
    for w in s.split():
        if lines[-1] and ctx.text_extents(' '.join(lines[-1]+[w])).x_advance>maxw: lines.append([w])
        else: lines[-1].append(w)
    return [' '.join(l) for l in lines]
def pill(ctx,s,y,a):
    ctx.select_font_face("DejaVu Sans",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); size=32; ctx.set_font_size(size)
    w=ctx.text_extents(s).x_advance+60; h=62
    if w>660: size=size*660/w; ctx.set_font_size(size); w=660
    rrect(ctx,W/2-w/2,y,w,h,h/2); rgb(ctx,(0.05,0.04,0.08),0.62*a); ctx.fill()
    rrect(ctx,W/2-w/2,y,w,h,h/2); rgb(ctx,PAL['gold'],0.7*a); ctx.set_line_width(2); ctx.stroke()
    ctx.set_font_size(size); x=ctx.text_extents(s); ctx.move_to(W/2-x.x_advance/2,y+h/2+size*0.36); rgb(ctx,PAL['cream'],a); ctx.show_text(s)
def overlay(ctx,p,t,d):
    k=p['k']; sc=SC[k]; last=k==len(SC)-1
    # sahne geçişi: kısa kaydırma + ışık şeridi
    if k>0 and t<0.28:
        u=t/0.28; x=lerp(-W*0.3,W*1.3,u); g=cairo.LinearGradient(x-160,0,x+160,0)
        g.add_color_stop_rgba(0,*PAL['cream'],0); g.add_color_stop_rgba(0.5,*PAL['cream'],0.45*(1-u)); g.add_color_stop_rgba(1,*PAL['cream'],0)
        ctx.set_source(g); ctx.rectangle(0,0,W,H); ctx.fill()
        rgb(ctx,(0,0,0),0.35*(1-u)); ctx.paint()
    # açılış başlığı (ilk 3 sn)
    if k==0 and t<3.2:
        a=ease(t/0.4)*(1-ease((t-2.7)/0.5)); rgb(ctx,(0,0,0),0.45*a); ctx.paint()
        ls=_wrap(ctx,META['title'],60,620); y=H*0.36-len(ls)*40
        for i,l in enumerate(ls): text(ctx,l,W/2,y+i*80,60,PAL['cream'] if i%2==0 else PAL['gold'],serif=True,alpha=a,stroke=8)
    tag=sc.get('tag')
    if tag: pill(ctx,tag,70,ease((t-0.1)/0.3))
    if last and META.get('end'):
        b=ease((t-d+2.4)/0.5); text(ctx,META['end'][0],W/2,300,58,PAL['cream'],serif=True,alpha=b,stroke=6,track=4)
        if len(META['end'])>1: text(ctx,META['end'][1],W/2,355,30,PAL['gold'],alpha=b,stroke=4)
    if p['start']==0 and t<0.4: rgb(ctx,(0,0,0),1-ease(t/0.4)); ctx.paint()
