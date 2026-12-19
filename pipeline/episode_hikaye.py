# Hikâye Reel generic episode module (H* bölümleri). meta.json: title, scenes[].tag/move, end
import os, json
from anim_lib import *
META=json.load(open(os.environ['EPISODE_META']))
SC=META['scenes']
def plan(SEG,total):
    st=[0 if i==0 else SEG[i]['start']-0.15 for i in range(len(SC))]+[total]
    return [dict(start=st[k],end=st[k+1],set=('map' if sc.get('route') else f"s{k}"),k=k,route=sc.get('route'),move=sc.get('move','push'),mode=None,dust=(k%3==0),anim=sc.get('anim'),pfx=sc.get('pfx',[]),flicker=sc.get('flicker',False)) for k,sc in enumerate(SC)]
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
    if k==0 and t<3.2 and META['title']:
        a=ease(t/0.4)*(1-ease((t-2.7)/0.5)); rgb(ctx,(0,0,0),0.45*a); ctx.paint()
        ls=_wrap(ctx,META['title'],60,620); y=H*0.36-len(ls)*40
        for i,l in enumerate(ls): text(ctx,l,W/2,y+i*80,60,PAL['cream'] if i%2==0 else PAL['gold'],serif=True,alpha=a,stroke=8)
    cd=sc.get('card')
    if cd:   # isim kartı (intro): büyük altın isim, kırmızı çizgi, italik alt başlık, yıl rozeti
        a=ease(t/0.35); rgb(ctx,(0.03,0.05,0.07),0.35*a); ctx.paint()
        y0=lerp(H*0.30,H*0.27,ease(t/0.6))
        ns=92   # 12 Ara: uzun isimler kenardan taşıyordu (KÖSEM SULTAN) — genişliğe sığdır
        ctx.select_font_face("DejaVu Serif",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
        while ns>36:
            ctx.set_font_size(ns)
            if ctx.text_extents(cd['name']).x_advance+6*(len(cd['name'])-1)<=W-100: break
            ns-=4
        text(ctx,cd['name'],W/2,y0,ns,PAL['gold'],serif=True,alpha=a,stroke=8,track=6)
        w=lerp(0,520,ease((t-0.15)/0.5)); ctx.rectangle(W/2-w/2,y0+40,w,5); rgb(ctx,(0.72,0.12,0.12),a); ctx.fill()
        text(ctx,cd['sub'],W/2,y0+105,40,PAL['cream'],serif=True,alpha=ease((t-0.3)/0.4),stroke=5)
        b=ease((t-0.5)/0.3); rrect(ctx,60,H-420,220,96,8); rgb(ctx,(0.93,0.88,0.76),0.95*b); ctx.fill()
        text(ctx,cd['year'],170,H-362,52,(0.15,0.1,0.07),serif=True,alpha=b)
        text(ctx,'DİVAN DEFTERİ',W/2,y0-110,30,PAL['cream'],alpha=0.85*a,track=8)
    tag=None if cd else sc.get('tag')
    if tag: pill(ctx,tag,70,ease((t-0.1)/0.3))
    if last and META.get('end'):
        b=ease((t-d+2.4)/0.5); text(ctx,META['end'][0],W/2,300,58,PAL['cream'],serif=True,alpha=b,stroke=6,track=4)
        if len(META['end'])>1: text(ctx,META['end'][1],W/2,355,30,PAL['gold'],alpha=b,stroke=4)
    if p['start']==0 and t<0.4: rgb(ctx,(0,0,0),1-ease(t/0.4)); ctx.paint()
