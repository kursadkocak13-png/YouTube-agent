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
