# stills2frames.py <plan.json> <shots_dir> <depth.onnx> <out_frames_dir> [fps]
# Cinematic 2.5D camera moves over Blender stills: depth parallax push/pan, drifting dust, light flicker.
import sys, json, os, numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter
from multiprocessing import Pool
PLAN,SHOTS,MODEL,OUT=sys.argv[1:5]; FPS=int(sys.argv[5]) if len(sys.argv)>5 else 30; LAND=os.environ.get('ORIENT')=='land'; OW,OH=int(os.environ.get('OUT_W',1920 if LAND else 1080)),int(os.environ.get('OUT_H',1080 if LAND else 1920)); SC=max(OW,OH)/1280; EXT=os.environ.get('FRAME_EXT','png')
P=json.load(open(PLAN)); os.makedirs(OUT,exist_ok=True)
sess=ort.InferenceSession(MODEL); inp=sess.get_inputs()[0].name
def depth(im):
    x=np.asarray(im.resize((518,518),Image.BICUBIC),np.float32)/255.0; x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]
    d=sess.run(None,{inp:x.transpose(2,0,1)[None].astype(np.float32)})[0][0]; lo,hi=np.percentile(d,[2,98]); d=np.clip((d-lo)/(hi-lo+1e-6),0,1)
    return np.asarray(Image.fromarray((d*255).astype(np.uint8)).resize(im.size,Image.BICUBIC).filter(ImageFilter.GaussianBlur(4)),np.float32)/255
import map_anim, fx, cutout
LY={}
D={}
# Hikâye Reel: clips.json (çalışma klasöründe) {"sN": "klip.mp4"} varsa o sahne gerçek animasyon klibinden alınır
CLIPS=json.load(open('clips.json')) if os.path.exists('clips.json') else {}
CF={}
def _load_clip(path):
    import subprocess
    w,h=[int(v) for v in subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',path],capture_output=True,text=True).stdout.strip().split(',')[:2]]
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,h,w,3)
for k,v in CLIPS.items(): CF[k]=_load_clip(v)
def clip_frame(name,t,dur):
    fr=CF[name]; n=len(fr); i=min(n-1,max(0,int(t*min(1.0,(n/24.0)/max(dur,1e-3))*24)))   # sahne uzunsa klip yavaşlatılır
    im=Image.fromarray(fr[i]); w,h=im.size; s=max(OW/w,OH/h); im=im.resize((int(w*s+0.5),int(h*s+0.5)),Image.LANCZOS)
    L=(im.width-OW)//2; T=(im.height-OH)//2; return np.asarray(im.crop((L,T,L+OW,T+OH)),np.float32)
for p in P:
    if p['set'] in CF: continue
    if p['set']=='map':
        pf=[f"{SHOTS}/{n}.png" for n in ("parch","map") if os.path.exists(f"{SHOTS}/{n}.png")]
        if pf: bg=np.asarray(Image.open(pf[0]).convert('RGB').resize((720,1280),Image.LANCZOS),np.uint8)
        else:   # prosedürel parşömen (Hikâye Reel rota sahnesi)
            r=np.random.default_rng(4); n=np.asarray(Image.fromarray((r.random((16,9))*255).astype(np.uint8)).resize((720,1280),Image.BICUBIC),np.float32)/255
            yy,xx=np.mgrid[0:1280,0:720]; v=1-0.45*(((xx-360)/420)**2+((yy-640)/760)**2)
            bg=np.clip(np.stack([226,205,160],-1)[None,None,:]*(0.86+0.14*n[...,None])*v[...,None],0,255).astype(np.uint8)
        D['map']=(bg,None); continue
    if p['set'] not in D:
        im=Image.open(f"{SHOTS}/{p['set']}.png").convert("RGB").resize((OW,OH),Image.LANCZOS); D[p['set']]=(np.asarray(im,np.float32),depth(im))
    if p.get('anim') and p['set'] not in LY: LY[p['set']]=cutout.layers(*D[p['set']])
def bil(a,x,y):
    h,w=a.shape[:2]; x=np.clip(x,0,w-1.001); y=np.clip(y,0,h-1.001); x0=x.astype(np.int32); y0=y.astype(np.int32)
    fx=(x-x0)[...,None] if a.ndim==3 else x-x0; fy=(y-y0)[...,None] if a.ndim==3 else y-y0
    return a[y0,x0]*(1-fx)*(1-fy)+a[y0,x0+1]*fx*(1-fy)+a[y0+1,x0]*(1-fx)*fy+a[y0+1,x0+1]*fx*fy
gy,gx=np.mgrid[0:OH,0:OW].astype(np.float32); nx,ny=gx/OW-0.5,gy/OH-0.5
ease=lambda t: t*t*(3-2*t)
MOVES={"push":(1.04,1.16,0,0),"pull":(1.18,1.05,0,0),"panL":(1.12,1.14,0.04,-0.04),"panR":(1.12,1.14,-0.04,0.04),"rise":(1.10,1.16,0,0)}
rng=np.random.default_rng(1); DUST=rng.random((70,4))
def shot_frame(p,t):
    if p['set'] in CF: return clip_frame(p['set'],t,p['end']-p['start'])
    if p['set']=='map':
        m=np.asarray(map_anim.render_route(t,p['end']-p['start'],D['map'][0],p['route']) if p.get('route') else (map_anim.render_cyprus if p.get('map')=='cyprus' else map_anim.render)(t,p['end']-p['start'],D['map'][0]))
        return np.asarray(Image.fromarray(m.astype(np.uint8)).resize((OW,OH),Image.LANCZOS),np.float32) if SC!=1 else m
    img,d=D[p['set']]; dur=p['end']-p['start']; q=ease(min(1,max(0,t/dur)))
    if p.get('anim'): img=cutout.animate(img,*LY[p['set']],t,dur,p['anim'],SC)
    z0,z1,x0,x1=MOVES[p.get('move','push')]; z=z0+(z1-z0)*q; cx=0.5+x0+(x1-x0)*q; cy=0.5-(0.03*q if p.get('move')=='rise' else 0)
    bx=(cx+nx/z)*OW; by=(cy+ny/z)*OH; dd=bil(d,bx,by)
    par=(q-0.5)*0.018; sx=bx+par*OW*(dd-0.5)*(-1 if x1<x0 else 1) - nx*OW/z*0.05*q*dd; sy=by-ny*OH/z*0.05*q*dd
    if p.get('fx')=='flag': dx,dy=fx.wave_flag(img,t,p['set']); sx=sx+bil(dx,bx,by); sy=sy+bil(dy,bx,by)
    fr=bil(img,sx,sy)
    if p.get('fx')=='jet': fr=fx.jet_shot(fr,t,dur,p['cutout'])
    if p.get('fx')=='smoke': fr=fx.rising_smoke(fr,t,p['points'])
    if p.get('flicker'): fr=fr*(1+0.04*np.sin(t*13)*np.sin(t*5.3))
    if p.get('pfx'): fr=cutout.particles(fr,t,p['pfx'],SC)
    if p.get('dust',True):        # sunlit dust motes drifting in front of the lens
        for i,(a,b,s,o) in enumerate(DUST):
            x=((a+t*0.012*(0.5+s))%1)*OW; y=((b-t*0.02*(0.3+s)+0.03*np.sin(t+o*6))%1)*OH; r=(1.2+s*2.4)*SC; PS=int(12*SC); hp=PS//2
            x0_,y0_=int(x-hp),int(y-hp); patch=np.exp(-(((gx[y0_:y0_+PS,x0_:x0_+PS]-x)**2+(gy[y0_:y0_+PS,x0_:x0_+PS]-y)**2)/(r*r)))[...,None]
            if patch.shape[:2]==(PS,PS): fr[y0_:y0_+PS,x0_:x0_+PS]+=patch*np.array([255,220,170])*0.35*(0.5+0.5*np.sin(t*2+o*9))
    return fr
def frame(i):
    t=i/FPS; k=next((j for j,p in enumerate(P) if p['start']<=t<p['end']),len(P)-1); p=P[k]; fr=shot_frame(p,t-p['start'])
    XF=0.4
    if k+1<len(P) and t>p['end']-XF: a=ease((t-(p['end']-XF))/XF); n=P[k+1]; fr=fr*(1-a)+shot_frame(n,t-n['start'])*a
    im=Image.fromarray(np.clip(fr,0,255).astype(np.uint8))
    if EXT=='jpg': im.save(f"{OUT}/f{i:05d}.jpg",quality=95)
    else: im.save(f"{OUT}/f{i:05d}.png",compress_level=1)
if __name__=='__main__':
    N=int(P[-1]['end']*FPS)
    with Pool(4) as pool: pool.map(frame,range(N),chunksize=16)
    print("frames",N)
