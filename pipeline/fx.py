# fx.py - element animation over painted stills: flying jet cut-out, flak, hit flash, smoke trail, rising smoke, waving flag.
import numpy as np, math
from PIL import Image
def _blob(fr,x,y,r,col,a):
    H,W=fr.shape[:2]; R=int(r*2.2); x0,x1,y0,y1=int(x-R),int(x+R),int(y-R),int(y+R)
    if x1<0 or y1<0 or x0>=W or y0>=H or a<=0: return
    xs,ys=max(0,x0),max(0,y0); xe,ye=min(W,x1),min(H,y1)
    gy,gx=np.mgrid[ys:ye,xs:xe]; g=np.exp(-((gx-x)**2+(gy-y)**2)/(r*r))[...,None]*a
    fr[ys:ye,xs:xe]=fr[ys:ye,xs:xe]*(1-g)+np.array(col,np.float32)*g
_CACHE={}
def jet_shot(fr,t,d,cut_path,seed=3):
    H,W=fr.shape[:2]
    if cut_path not in _CACHE:
        im=Image.open(cut_path); im=im.crop(im.getbbox()); w=int(W*0.62); im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); _CACHE[cut_path]=im
    jet=_CACHE[cut_path]; hit=d*0.33; rng=np.random.default_rng(seed)
    def pos(tt):   # path: enters left, flies right; after the hit it sinks and rolls
        u=tt/d; x=-0.35*W+u*1.35*W; y=0.30*H+max(0,tt-hit)**1.6*0.035*H; ang=-4-max(0,tt-hit)*9; return x,y,ang
    # flak bursts: dark puffs with a brief orange core
    for k in range(9):
        tb=rng.uniform(0,d*0.8); bx=rng.uniform(0.1,0.95)*W; by=rng.uniform(0.15,0.45)*H; age=t-tb
        if age>0: r=12+age*38; _blob(fr,bx,by,r,(35,32,30),max(0,0.75-age*0.18))
        if 0<age<0.18: _blob(fr,bx,by,16,(255,190,90),0.9*(1-age/0.18))
    # smoke trail behind the jet after the hit
    if t>hit:
        for k in range(55):
            tt=hit+(t-hit)*k/55; age=t-tt; x,y,a=pos(tt); tail=(x-jet.width*0.5,y+jet.height*0.05)
            wob=np.sin(tt*7+k)*(6+age*14)
            g=int(40+30*np.sin(k*1.3)); _blob(fr,tail[0]+wob,tail[1]+age*22+np.cos(tt*5+k)*(4+age*10),10+age*42,(g,g-3,g-6),max(0,0.42-age*0.09))
    x,y,ang=pos(t); j=jet.rotate(ang,resample=Image.BICUBIC,expand=True); ja=np.asarray(j,np.float32)
    px,py=int(x-j.width/2),int(y-j.height/2); xs,ys=max(0,px),max(0,py); xe,ye=min(W,px+j.width),min(H,py+j.height)
    if xe>xs and ye>ys:
        sub=ja[ys-py:ye-py,xs-px:xe-px]; al=sub[...,3:4]/255; rgb=sub[...,:3]*0.92+np.array([255,170,110])*0.08   # warm grade to match the painting
        fr[ys:ye,xs:xe]=fr[ys:ye,xs:xe]*(1-al)+rgb*al
    if t>hit:   # flames at the tail
        for k in range(6): _blob(fr,x-j.width*0.45+np.sin(t*40+k)*6,y+np.cos(t*33+k)*5,10+k*2,(255,120+k*15,40),0.5)
    if abs(t-hit)<0.25: _blob(fr,x+j.width*0.1,y,90,(255,225,170),0.85*(1-abs(t-hit)/0.25))
    return fr
def rising_smoke(fr,t,points,seed=5):
    rng=np.random.default_rng(seed); H,W=fr.shape[:2]
    for (px,py) in points:
        for k in range(26):
            ph=rng.uniform(0,6); life=6.0; age=(t+ph*life/6)%life
            x=px*W+np.sin(age*0.8+ph)*12+age*10; y=py*H-age*55; _blob(fr,x,y,10+age*16,(70,66,64),max(0,0.55-age*0.09))
    return fr
_MASK={}
def wave_flag(img,t,key):
    """displacement field for the red flag area of the image"""
    if key not in _MASK:
        a=img/255.0; m=((a[...,0]>0.45)&(a[...,1]<0.3)&(a[...,2]<0.3)).astype(np.float32)
        from PIL import ImageFilter
        m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(14)),np.float32)/255
        _MASK[key]=m
    m=_MASK[key]; H,W=m.shape; gy,gx=np.mgrid[0:H,0:W].astype(np.float32)
    dx=np.sin(gx*0.035-t*6.0+gy*0.01)*7*m; dy=np.sin(gx*0.03-t*5.0)*9*m
    return dx,dy
