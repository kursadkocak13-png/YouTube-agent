# map_anim.py - animated historical map on a parchment background (pycairo), returns RGB float array
import cairo, math, numpy as np
from anim_lib import ease, PAL
W,H=720,1280
LON0,LON1,LAT0,LAT1=27.9,30.7,39.75,41.3
def P(lon,lat):
    x=(lon-LON0)/(LON1-LON0)*W; y=300+(LAT1-lat)/(LAT1-LAT0)*660; return x,y
MARMARA=[(26.65,40.42),(27.1,40.62),(27.55,40.98),(28.2,40.98),(28.65,41.0),(28.98,41.02),(29.08,40.92),(29.35,40.8),(29.95,40.73),(29.9,40.68),(29.35,40.62),(29.05,40.52),(28.9,40.38),(28.4,40.4),(27.8,40.36),(27.45,40.32),(27.1,40.36),(26.65,40.42)]
BLACK=[(28.0,41.45),(28.0,41.25),(28.6,41.3),(29.1,41.22),(29.6,41.18),(30.3,41.2),(31.0,41.1),(31.0,41.45)]
AEGEAN=[(26.4,40.0),(26.4,40.3),(26.6,40.45),(26.2,40.6),(26.4,41.0),(26.4,39.55)]
PLACES={"Söğüt":(30.18,40.02),"Bursa":(29.06,40.19),"İznik":(29.72,40.43),"İstanbul":(28.98,41.02)}
def poly(c,pts,fill):
    c.move_to(*P(*pts[0])); [c.line_to(*P(*p)) for p in pts[1:]]; c.close_path(); c.set_source_rgba(*fill); c.fill_preserve()
    c.set_source_rgba(0.25,0.18,0.1,0.55); c.set_line_width(2.2); c.stroke()
def label(c,s,x,y,size,col,a=1,bold=True):
    c.select_font_face("DejaVu Serif",0,1 if bold else 0); c.set_font_size(size); e=c.text_extents(s); c.move_to(x,y); c.text_path(s)
    c.set_source_rgba(0.98,0.93,0.8,0.8*a); c.set_line_width(4); c.stroke_preserve(); c.set_source_rgba(*col,a); c.fill()
def render(t,d,bg):
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(surf)
    img=np.zeros((H,W,4),np.uint8); img[...,2]=bg[...,0]; img[...,1]=bg[...,1]; img[...,0]=bg[...,2]
    src=cairo.ImageSurface.create_for_data(img,cairo.FORMAT_RGB24,W,H); c.set_source_surface(src); c.paint()
    z=1+0.06*ease(t/d); c.translate(W/2,H/2); c.scale(z,z); c.translate(-W/2,-H/2)
    for pts in (MARMARA,BLACK,AEGEAN): poly(c,pts,(0.42,0.55,0.6,0.55))
    label(c,"MARMARA",*P(28.15,40.72),26,(0.2,0.3,0.35),0.8,False); label(c,"KARADENİZ",*P(29.0,41.27),26,(0.2,0.3,0.35),0.8,False)
    sx,sy=P(*PLACES["Söğüt"]); bx,by=P(*PLACES["Bursa"])
    g=ease(t/(d*0.7))                     # territory spreading from Söğüt toward Bursa
    c.save(); c.new_path()
    for k in range(40):
        f=k/39*g; cx,cy=sx+(bx-sx)*f,sy+(by-sy)*f; r=(28+70*g)*(0.7+0.3*math.sin(k*1.7))
        c.new_sub_path(); c.arc(cx,cy,r,0,2*math.pi)
    c.set_source_rgba(0.62,0.08,0.08,0.38); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.fill(); c.restore()
    c.set_source_rgba(0.55,0.05,0.05,0.9); c.set_line_width(4); c.set_dash([14,9])
    c.move_to(sx,sy); c.line_to(sx+(bx-sx)*g,sy+(by-sy)*g); c.stroke(); c.set_dash([])
    for n,(lo,la) in PLACES.items():
        x,y=P(lo,la); a=1 if n!="Bursa" else ease((t-d*0.55)/0.4)
        c.set_source_rgba(0.2,0.1,0.05,a); c.arc(x,y,7,0,2*math.pi); c.fill()
        label(c,n,(x+14) if n!="Bursa" else (x-118),y-12,28 if n!="Bursa" else 36,(0.25,0.12,0.05) if n!="Bursa" else (0.55,0.05,0.05),a)
    label(c,"1299",sx-30,sy+42,24,(0.3,0.15,0.05),1,False)
    a=ease((t-d*0.6)/0.4)
    if a>0:   # capital star
        c.save(); c.translate(bx,by); c.rotate(t*0.6); c.set_source_rgba(0.85,0.6,0.15,a)
        for i in range(10):
            r=22 if i%2==0 else 9; ang=i*math.pi/5; (c.move_to if i==0 else c.line_to)(r*math.cos(ang),r*math.sin(ang))
        c.close_path(); c.fill(); c.restore(); label(c,"BAŞKENT · 1326",bx-95,by+62,28,(0.55,0.05,0.05),a)
    arr=np.ndarray((H,W,4),np.uint8,surf.get_data()); return arr[:,:,[2,1,0]].astype(np.float32)

# ---- Cyprus 1964: flight route from Anatolia to Erenköy ----
CY=[(32.27,35.09),(32.45,35.20),(32.62,35.18),(32.80,35.17),(32.95,35.38),(33.30,35.35),(33.70,35.36),(33.95,35.45),(34.30,35.55),(34.58,35.69),(34.25,35.45),(33.95,35.30),(33.92,35.05),(33.70,34.97),(33.30,34.70),(33.02,34.56),(32.75,34.65),(32.45,34.75),(32.30,34.90),(32.27,35.09)]
TR_COAST=[(30.6,37.6),(30.6,36.88),(31.0,36.85),(31.5,36.65),(32.0,36.52),(32.5,36.12),(32.83,36.05),(33.3,36.15),(33.7,36.2),(34.1,36.33),(34.6,36.78),(35.0,36.75),(35.6,36.65),(35.8,37.6)]
def render_cyprus(t,d,bg):
    global LON0,LON1,LAT0,LAT1
    save=(LON0,LON1,LAT0,LAT1); LON0,LON1,LAT0,LAT1=31.0,35.2,34.3,37.6
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(surf)
    img=np.zeros((H,W,4),np.uint8); img[...,2]=bg[...,0]; img[...,1]=bg[...,1]; img[...,0]=bg[...,2]
    c.set_source_surface(cairo.ImageSurface.create_for_data(img,cairo.FORMAT_RGB24,W,H)); c.paint()
    z=1+0.05*ease(t/d); c.translate(W/2,H/2); c.scale(z,z); c.translate(-W/2,-H/2)
    # sea tint over the whole map, then land shapes
    c.set_source_rgba(0.42,0.55,0.6,0.35); c.rectangle(0,300,W,660); c.fill()
    poly(c,TR_COAST,(0.86,0.78,0.6,0.85)); poly(c,CY,(0.86,0.78,0.6,0.9))
    label(c,"ANADOLU",*P(32.4,37.1),30,(0.3,0.18,0.08),0.9); label(c,"KIBRIS",*P(33.2,35.05),30,(0.3,0.18,0.08),0.9)
    label(c,"AKDENİZ",*P(31.3,35.6),26,(0.2,0.3,0.35),0.8,False)
    ex,ey=P(32.62,35.17); sx,sy=P(32.0,37.6)
    g=ease((t-0.3)/(d*0.75))
    c.set_source_rgba(0.55,0.05,0.05,0.95); c.set_line_width(5); c.set_dash([16,10])
    cx,cy=sx+(ex-sx)*g,sy+(ey-sy)*g; c.move_to(sx,sy); c.line_to(cx,cy); c.stroke(); c.set_dash([])
    if 0<g<1:   # jet marker
        ang=math.atan2(ey-sy,ex-sx); c.save(); c.translate(cx,cy); c.rotate(ang); c.set_source_rgba(0.15,0.1,0.08,1)
        c.move_to(16,0); c.line_to(-12,-11); c.line_to(-6,0); c.line_to(-12,11); c.close_path(); c.fill(); c.restore()
    a=ease((t-d*0.7)/0.4); pulse=1+0.25*math.sin(t*6)
    c.set_source_rgba(0.75,0.08,0.05,0.5*a); c.arc(ex,ey,22*pulse,0,2*math.pi); c.fill()
    c.set_source_rgba(0.2,0.08,0.04,1); c.arc(ex,ey,7,0,2*math.pi); c.fill()
    label(c,"ERENKÖY",ex+14,ey+40,32,(0.55,0.05,0.05),max(a,0.0001))
    label(c,"TÜRKİYE'DEN",sx+14,sy+40,24,(0.3,0.15,0.05),1,False)
    LON0,LON1,LAT0,LAT1=save
    arr=np.ndarray((H,W,4),np.uint8,surf.get_data()); return arr[:,:,[2,1,0]].astype(np.float32)

# ---- Hikâye Reel: generic route map (sade parşömen, noktalı rota) ----
def render_route(t,d,bg,route):
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(surf)
    img=np.zeros((H,W,4),np.uint8); img[...,2]=bg[...,0]; img[...,1]=bg[...,1]; img[...,0]=bg[...,2]
    c.set_source_surface(cairo.ImageSurface.create_for_data(img,cairo.FORMAT_RGB24,W,H)); c.paint()
    z=1+0.05*ease(t/d); c.translate(W/2,H/2); c.scale(z,z); c.translate(-W/2,-H/2)
    la0=sum(p[1] for p in route)/len(route); k=math.cos(math.radians(la0))
    xs=[p[0]*k for p in route]; ys=[p[1] for p in route]
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); sc=min(560/max(x1-x0,1e-3),560/max(y1-y0,1e-3),9999)
    cx0,cy0=(x0+x1)/2,(y0+y1)/2
    pts=[(W/2+(x*1-cx0)*sc,H/2-(y-cy0)*sc) for x,y in zip(xs,ys)]
    seg=[math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)]; tot=sum(seg) or 1
    g=ease((t-0.1)/(d*0.55))*tot
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(0.55,0.05,0.05,0.92); c.set_line_width(9); c.set_dash([1,20])
    run=0; head=pts[0]
    c.move_to(*pts[0])
    for i,s in enumerate(seg):
        if run+s<=g: c.line_to(*pts[i+1]); head=pts[i+1]
        else:
            f=max(0,(g-run)/s); head=(pts[i][0]+(pts[i+1][0]-pts[i][0])*f,pts[i][1]+(pts[i+1][1]-pts[i][1])*f); c.line_to(*head); break
        run+=s
    c.stroke(); c.set_dash([])
    run=0
    for i,p in enumerate(pts):
        if i>0: run+=seg[i-1]
        if g>=run-1:
            c.set_source_rgba(0.2,0.08,0.04,1); c.arc(*p,11 if i in(0,len(pts)-1) else 8,0,2*math.pi); c.fill()
            c.set_source_rgba(0.95,0.85,0.6,1); c.arc(*p,4,0,2*math.pi); c.fill()
    if g<tot:
        c.set_source_rgba(0.75,0.08,0.05,0.5); c.arc(*head,16*(1+0.25*math.sin(t*8)),0,2*math.pi); c.fill()
    arr=np.ndarray((H,W,4),np.uint8,surf.get_data()); return arr[:,:,[2,1,0]].astype(np.float32)
