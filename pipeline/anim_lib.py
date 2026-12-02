# Kronik ayar - flat vector animation toolkit (pycairo only, no paid services)
import cairo, math, random, os
W,H=(1280,720) if os.environ.get('ORIENT')=='land' else (720,1280)
def C(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
PAL=dict(night=C('0f1330'),ink=C('15112a'),dusk1=C('2a1f4d'),dusk2=C('c8553d'),dusk3=C('f2a65a'),
 gold=C('e9b949'),red=C('b8262f'),teal=C('1f6f78'),cream=C('f3e6c8'),skin=C('d9a078'),brown=C('5b3a29'),
 green=C('3f7d3a'),white=C('f4f1ea'),grey=C('6b6680'),blue=C('2c3e74'))
def rgb(ctx,c,a=1): ctx.set_source_rgba(*c,a)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def lerp(a,b,x): return a+(b-a)*x
def noise(t,seed=0): return (math.sin(t*1.7+seed)*0.5+math.sin(t*3.1+seed*2.3)*0.3+math.sin(t*7.3+seed*0.7)*0.2)

def vgrad(ctx,stops,y0=0,y1=H):
    g=cairo.LinearGradient(0,y0,0,y1)
    for o,c in stops: g.add_color_stop_rgb(o,*c)
    ctx.set_source(g); ctx.rectangle(-200,-200,W+400,H+400); ctx.fill()
def glow(ctx,x,y,r,c,a=0.6):
    g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*c,a); g.add_color_stop_rgba(1,*c,0)
    ctx.set_source(g); ctx.arc(x,y,r,0,2*math.pi); ctx.fill()
def vignette(ctx,a=0.55):
    g=cairo.RadialGradient(W/2,H/2,H*0.25,W/2,H/2,H*0.75); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,a)
    ctx.set_source(g); ctx.paint()
def rrect(ctx,x,y,w,h,r):
    ctx.new_sub_path(); ctx.arc(x+w-r,y+r,r,-math.pi/2,0); ctx.arc(x+w-r,y+h-r,r,0,math.pi/2)
    ctx.arc(x+r,y+h-r,r,math.pi/2,math.pi); ctx.arc(x+r,y+r,r,math.pi,1.5*math.pi); ctx.close_path()

# ---------- architecture ----------
def minaret(ctx,x,base,h,w,c):
    rgb(ctx,c); ctx.rectangle(x-w/2,base-h,w,h); ctx.fill()
    ctx.rectangle(x-w*0.9,base-h*0.72,w*1.8,w*0.5); ctx.fill()        # serefe
    ctx.move_to(x-w/2,base-h); ctx.line_to(x,base-h-w*3.2); ctx.line_to(x+w/2,base-h); ctx.fill()
def mosque(ctx,x,base,s,c):
    rgb(ctx,c); ctx.rectangle(x-110*s,base-70*s,220*s,70*s); ctx.fill()
    for dx,r in ((-75,28),(75,28),(-40,38),(40,38)):
        ctx.arc(x+dx*s,base-70*s,r*s,math.pi,0); ctx.fill()
    ctx.rectangle(x-60*s,base-110*s,120*s,42*s); ctx.fill()
    ctx.arc(x,base-108*s,62*s,math.pi,0); ctx.fill()
    ctx.rectangle(x-2*s,base-200*s,4*s,30*s); ctx.fill()
    for dx in (-125,125): minaret(ctx,x+dx*s,base,230*s,9*s,c)
def skyline(ctx,base,c,off=0,seed=1):
    rnd=random.Random(seed); rgb(ctx,c)
    x=-100+off%60
    while x<W+100:
        w=rnd.randint(40,90); h=rnd.randint(30,90); ctx.rectangle(x,base-h,w,h+400); ctx.fill()
        ctx.move_to(x-6,base-h); ctx.line_to(x+w/2,base-h-22); ctx.line_to(x+w+6,base-h); ctx.fill(); x+=w
def bird(ctx,x,y,s,t):
    f=math.sin(t*9)*0.6; ctx.set_line_width(2.2*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x-10*s,y-6*s*f); ctx.curve_to(x-5*s,y-4*s,x-2*s,y,x,y); ctx.curve_to(x+2*s,y,x+5*s,y-4*s,x+10*s,y-6*s*f); ctx.stroke()

# ---------- props ----------
def torch(ctx,x,y,t,seed=0,s=1):
    ctx.set_line_width(6*s); rgb(ctx,PAL['brown']); ctx.move_to(x,y); ctx.line_to(x,y+70*s); ctx.stroke()
    glow(ctx,x,y-10*s,90*s,PAL['dusk3'],0.35+0.1*noise(t*4,seed))
    fl=1+0.18*noise(t*6,seed); sw=6*noise(t*5,seed+3)*s
    for c,k in ((PAL['dusk2'],1.0),(PAL['gold'],0.6)):
        rgb(ctx,c); ctx.move_to(x-14*s*k,y); ctx.curve_to(x-16*s*k,y-20*s*k,x+sw,y-40*s*k*fl,x+sw*1.4,y-52*s*k*fl)
        ctx.curve_to(x+sw,y-30*s*k,x+16*s*k,y-18*s*k,x+14*s*k,y); ctx.close_path(); ctx.fill()
def tulip(ctx,x,base,h,t,seed,col,wilt=0):
    sway=math.sin(t*1.6+seed)*8+wilt*40; tx=x+sway; ty=base-h+wilt*h*0.35
    ctx.set_line_width(5); rgb(ctx,PAL['green'] if wilt<0.5 else C('6d6a3a'))
    ctx.move_to(x,base); ctx.curve_to(x,base-h*0.5,tx,ty+h*0.3,tx,ty); ctx.stroke()
    rgb(ctx,PAL['green']); ctx.move_to(x,base); ctx.curve_to(x-30,base-h*0.3,x-26,base-h*0.6,x-4,base-h*0.55); ctx.fill()
    ctx.save(); ctx.translate(tx,ty); ctx.rotate(wilt*1.6)
    rgb(ctx,col); ctx.move_to(-16,0); ctx.curve_to(-20,-30,-12,-44,-8,-50); ctx.line_to(0,-36); ctx.line_to(8,-50)
    ctx.curve_to(12,-44,20,-30,16,0); ctx.curve_to(8,8,-8,8,-16,0); ctx.fill()
    rgb(ctx,(0,0,0),0.15); ctx.move_to(0,-36); ctx.curve_to(-4,-20,-4,-8,0,4); ctx.curve_to(10,0,14,-14,8,-50); ctx.line_to(0,-36); ctx.fill()
    ctx.restore()
def lantern(ctx,x,top,length,t,seed):
    a=math.sin(t*1.3+seed)*0.08; ctx.save(); ctx.translate(x,top); ctx.rotate(a)
    ctx.set_line_width(2); rgb(ctx,PAL['ink']); ctx.move_to(0,0); ctx.line_to(0,length); ctx.stroke()
    glow(ctx,0,length+25,80,PAL['gold'],0.45)
    rgb(ctx,PAL['dusk2']); ctx.save(); ctx.translate(0,length+25); ctx.scale(1,1.3); ctx.arc(0,0,18,0,2*math.pi); ctx.restore(); ctx.fill()
    rgb(ctx,PAL['gold']); ctx.rectangle(-8,length,16,6); ctx.fill(); ctx.rectangle(-8,length+45,16,6); ctx.fill()
    ctx.restore()

# ---------- characters ----------
def person(ctx,x,y,s=1,body=None,hat='sarik',hatc=None,phase=None,arm=0.0,face=1,sash=None,beard=False,alpha=1):
    """flat paper-cut figure standing on y (feet). phase=None -> standing; arm 0..1 raises front arm."""
    body=body or PAL['teal']; hatc=hatc or PAL['white']; sash=sash or PAL['red']
    ctx.save(); ctx.translate(x,y); ctx.scale(s*face,s)
    if alpha<1: ctx.push_group()
    bob=0; l1=l2=0
    if phase is not None: bob=abs(math.sin(phase))*6; l1=math.sin(phase)*0.45; l2=-l1
    ctx.translate(0,-bob)
    # legs
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16)
    for ang,col in ((l2,PAL['ink']),(l1,PAL['ink'])):
        rgb(ctx,col); ctx.move_to(0,-70); ctx.line_to(math.sin(ang)*72,-70+math.cos(ang)*70+bob); ctx.stroke()
    # back arm
    ctx.set_line_width(15); rgb(ctx,[v*0.7 for v in body]); sw=-l1*0.6
    ctx.move_to(-4,-165); ctx.line_to(-4+math.sin(sw)*70,-165+math.cos(sw)*70); ctx.stroke()
    # kaftan
    rgb(ctx,body); ctx.move_to(-26,-180); ctx.curve_to(-40,-140,-46,-90,-50,-55); ctx.line_to(50,-55)
    ctx.curve_to(46,-90,40,-140,26,-180); ctx.curve_to(10,-188,-10,-188,-26,-180); ctx.fill()
    rgb(ctx,(1,1,1),0.12); ctx.move_to(2,-182); ctx.line_to(10,-55); ctx.line_to(50,-55); ctx.curve_to(46,-90,40,-140,26,-180); ctx.fill()
    rgb(ctx,sash); ctx.rectangle(-36,-128,72,14); ctx.fill()
    # head
    rgb(ctx,PAL['skin']); ctx.arc(4,-206,24,0,2*math.pi); ctx.fill()
    rgb(ctx,PAL['ink']); ctx.arc(14,-210,3,0,2*math.pi); ctx.fill()
    ctx.set_line_width(4); ctx.move_to(-4,-196); ctx.curve_to(4,-188,18,-188,26,-194); ctx.stroke()   # mustache
    if beard: rgb(ctx,PAL['ink']); ctx.move_to(-14,-200); ctx.curve_to(-10,-170,22,-170,28,-198); ctx.curve_to(16,-188,0,-186,-14,-200); ctx.fill()
    # hats
    rgb(ctx,hatc)
    if hat=='sarik':
        ctx.save(); ctx.translate(2,-230); ctx.scale(1.25,0.8); ctx.arc(0,0,28,0,2*math.pi); ctx.restore(); ctx.fill()
        rgb(ctx,PAL['red']); ctx.arc(2,-244,9,math.pi,0); ctx.fill()
    elif hat=='kavuk':   # big sultan turban + plume
        ctx.save(); ctx.translate(2,-246); ctx.scale(1.0,1.15); ctx.arc(0,0,38,0,2*math.pi); ctx.restore(); ctx.fill()
        rgb(ctx,(0,0,0),0.12); ctx.set_line_width(3)
        for k in range(-2,3): ctx.move_to(-34,-246+k*12); ctx.curve_to(-10,-236+k*12,10,-256+k*12,36,-246+k*12); ctx.stroke()
        rgb(ctx,PAL['gold']); ctx.arc(14,-270,7,0,2*math.pi); ctx.fill()
        rgb(ctx,PAL['red']); ctx.move_to(14,-276); ctx.curve_to(4,-310,30,-320,34,-330); ctx.curve_to(30,-300,24,-286,18,-274); ctx.fill()
    elif hat=='bork':    # janissary felt cap folding back
        ctx.move_to(-22,-222); ctx.line_to(22,-222); ctx.line_to(14,-262); ctx.curve_to(-10,-280,-40,-262,-60,-230)
        ctx.curve_to(-40,-244,-26,-246,-20,-240); ctx.close_path(); ctx.fill()
        rgb(ctx,PAL['gold']); ctx.rectangle(-24,-228,48,10); ctx.fill()
    elif hat=='fes':
        rgb(ctx,PAL['red']); ctx.move_to(-20,-222); ctx.line_to(20,-222); ctx.line_to(16,-252); ctx.line_to(-16,-252); ctx.fill()
    # front arm
    ctx.set_line_width(15); rgb(ctx,[min(1,v*1.1) for v in body]); a=lerp(l2*0.6,-2.6,arm)
    ex,ey=6+math.sin(a)*72,-165+math.cos(a)*72
    ctx.move_to(6,-165); ctx.line_to(ex,ey); ctx.stroke(); rgb(ctx,PAL['skin']); ctx.arc(ex,ey,9,0,2*math.pi); ctx.fill()
    if alpha<1: ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.restore(); return (x+ex*s*face, y+(ey-bob)*s)
def silhouette(ctx,x,y,s,c,seed,t,torch_=False):
    rnd=random.Random(seed); hh=rnd.uniform(0.85,1.1); sway=math.sin(t*2+seed)*3
    ctx.save(); ctx.translate(x+sway,y); ctx.scale(s,s*hh); rgb(ctx,c)
    ctx.move_to(-34,0); ctx.curve_to(-30,-60,-26,-120,-18,-150); ctx.line_to(18,-150); ctx.curve_to(26,-120,30,-60,34,0); ctx.fill()
    ctx.arc(0,-168,20,0,2*math.pi); ctx.fill()
    k=rnd.random()
    if k<0.5: ctx.save(); ctx.translate(0,-186); ctx.scale(1.3,0.75); ctx.arc(0,0,22,0,2*math.pi); ctx.restore(); ctx.fill()
    else: ctx.move_to(-16,-182); ctx.line_to(16,-182); ctx.line_to(8,-214); ctx.curve_to(-10,-226,-30,-212,-44,-188); ctx.fill()
    up=math.sin(t*3+seed*1.7)
    if rnd.random()<0.5:  # raised fist
        ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(14,-140); ctx.line_to(30,-200-up*10); ctx.stroke()
    ctx.restore()
    if torch_: torch(ctx,x+sway+34*s,y-210*s*hh,t,seed,s*0.8)
def throne(ctx,x,y,s,c=None):
    c=c or PAL['gold']; ctx.save(); ctx.translate(x,y); ctx.scale(s,s)
    rgb(ctx,[v*0.75 for v in c]); ctx.move_to(-90,0); ctx.line_to(-90,-300); ctx.curve_to(-90,-380,90,-380,90,-300); ctx.line_to(90,0); ctx.fill()
    rgb(ctx,PAL['red']); ctx.move_to(-62,-90); ctx.line_to(-62,-290); ctx.curve_to(-62,-340,62,-340,62,-290); ctx.line_to(62,-90); ctx.fill()
    rgb(ctx,c); ctx.rectangle(-120,-110,240,40); ctx.fill(); ctx.rectangle(-110,-70,20,70); ctx.fill(); ctx.rectangle(90,-70,20,70); ctx.fill()
    ctx.arc(0,-365,14,0,2*math.pi); ctx.fill(); ctx.restore()

# ---------- text ----------
def text(ctx,s,x,y,size,c,align='c',bold=True,serif=False,alpha=1,stroke=0,track=0):
    ctx.select_font_face("DejaVu Serif" if serif else "DejaVu Sans",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size); ext=ctx.text_extents(s); w=ext.x_advance+track*(len(s)-1)
    x0=x-w/2 if align=='c' else (x-w if align=='r' else x)
    ctx.move_to(x0,y)
    if track: 
        for ch in s: ctx.text_path(ch); ctx.rel_move_to(track,0)
    else: ctx.text_path(s)
    if stroke: rgb(ctx,(0,0,0),0.85*alpha); ctx.set_line_width(stroke); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    rgb(ctx,c,alpha); ctx.fill(); return w
