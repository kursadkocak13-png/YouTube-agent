# usage: render_anim.py <episode_module> <segments.json> <voice.wav> <out.mp4>
import sys, json, math, subprocess, importlib, numpy as np, cairo, soundfile as sf
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit('/',1)[0])
from anim_lib import *
EPM, SEGF, VOICE, OUT = sys.argv[1:5]; EXTRA=sys.argv[5:]; FPS=30; XF=0.35; TAIL=1.2
SEG=json.load(open(SEGF)); sys.argv=[EPM,SEGF]; ep=importlib.import_module(EPM)
voice,sr=sf.read(VOICE); TOTAL=len(voice)/sr+TAIL
starts=[0 if i==0 else SEG[i]['start']-0.15 for i,_ in ep.SCENES]+[TOTAL]
SC=[(starts[k],starts[k+1],fn) for k,(_,fn) in enumerate(ep.SCENES)]
# word timings: spread each sentence's words by character length
WORDS=[]
for si,s in enumerate(SEG):
    ws=s['text'].split(); L=sum(len(w)+1 for w in ws); t=s['start']
    for w in ws: dt=(s['end']-s['start'])*(len(w)+1)/L; WORDS.append((si,w,t,t+dt)); t+=dt
def caption(ctx,T):
    cur=[s for s in range(len(SEG)) if SEG[s]['start']-0.05<=T<=SEG[s]['end']+0.3]
    if not cur: return
    si=cur[0]
    if si in getattr(ep,'NO_CAPTION',()): return
    ws=[w for w in WORDS if w[0]==si]
    ctx.select_font_face("DejaVu Sans",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(44)
    # chunk into pages of <=2 lines, show the page containing the current word
    lines=[[]]; 
    for w in ws:
        test=' '.join(x[1] for x in lines[-1]+[w])
        if ctx.text_extents(test).x_advance>600 and lines[-1]: lines.append([w])
        else: lines[-1].append(w)
    pages=[lines[i:i+2] for i in range(0,len(lines),2)]
    pg=pages[0]
    for p in pages:
        if T>=p[0][0][2]-0.05: pg=p
    for li,ln in enumerate(pg):
        full=' '.join(x[1] for x in ln); x=W/2-ctx.text_extents(full).x_advance/2; y=1000+li*58
        for w in ln:
            on=w[2]<=T; c=PAL['gold'] if (w[2]<=T<w[3]) else (PAL['white'] if on else (0.75,0.75,0.75))
            ctx.move_to(x,y); ctx.text_path(w[1]); rgb(ctx,(0,0,0),0.9); ctx.set_line_width(7); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); rgb(ctx,c); ctx.fill()
            x+=ctx.text_extents(w[1]+' ').x_advance
def draw_scene(fn,t,d):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); fn(c,t,d); return s
def frame(i):
    T=i/FPS; surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); ctx=cairo.Context(surf)
    for k,(a,b,fn) in enumerate(SC):
        if a<=T<b:
            ctx.set_source_surface(draw_scene(fn,T-a,b-a)); ctx.paint()
            if k+1<len(SC) and T>b-XF:   # crossfade into next
                na,nb,nfn=SC[k+1]; ctx.set_source_surface(draw_scene(nfn,0,nb-na)); ctx.paint_with_alpha(ease((T-(b-XF))/XF))
            break
    caption(ctx,T)
    if T>TOTAL-0.8: rgb(ctx,(0,0,0),ease((T-(TOTAL-0.8))/0.8)); ctx.paint()
    return bytes(np.ndarray((H,W,4),np.uint8,surf.get_data())[:,:,[2,1,0]].tobytes())
def music(n):
    t=np.arange(n)/sr; out=np.zeros(n)
    for f,a in ((73.4,0.5),(110,0.3),(146.8,0.2)): out+=a*np.sin(2*np.pi*f*t+0.3*np.sin(2*np.pi*0.2*t))
    out*=0.6+0.4*np.sin(2*np.pi*0.07*t)
    hic=[293.7,311.1,370,392,440,466.2,523.3,587.3]; rng=np.random.default_rng(3); pos=0.5; idx=4
    while pos<n/sr-2:      # slow ney-like hicaz phrase
        idx=int(np.clip(idx+rng.integers(-2,3),0,7)); dur=rng.uniform(0.9,1.8); s0=int(pos*sr); m=min(int(dur*sr),n-s0)
        tt=np.arange(m)/sr; env=np.sin(np.pi*tt/dur)**2
        out[s0:s0+m]+=0.22*env*(np.sin(2*np.pi*hic[idx]*tt+0.02*np.sin(2*np.pi*5*tt)*20)+0.15*rng.standard_normal(m)*env); pos+=dur*rng.uniform(1.0,1.6)
    for a,_,_ in SC:        # davul hit on every cut
        s0=int(a*sr); m=min(int(0.8*sr),n-s0); tt=np.arange(m)/sr
        out[s0:s0+m]+=1.2*np.sin(2*np.pi*(55+40*np.exp(-tt*20))*tt)*np.exp(-tt*6)
    return out/np.abs(out).max()
if __name__=='__main__' and OUT.endswith('.png'):
    from PIL import Image
    ts=[float(x) for x in EXTRA[0].split(',')]; sheet=Image.new('RGB',(240*5,427*((len(ts)+4)//5)))
    for i,T in enumerate(ts): sheet.paste(Image.frombytes('RGB',(W,H),frame(int(T*FPS))).resize((240,427)),((i%5)*240,(i//5)*427))
    sheet.save(OUT); sys.exit()
if __name__=='__main__':
    N=int(TOTAL*FPS); n=int(TOTAL*sr)
    v=np.zeros(n); v[:len(voice)]=voice if voice.ndim==1 else voice.mean(1)
    mix=v*0.95+music(n)*0.13; mix=mix/np.abs(mix).max()*0.95
    sf.write(OUT+'.wav',mix,sr)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',OUT+'.wav',
        '-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for k,fr in enumerate(p.imap(frame,range(N),chunksize=8)):
            ff.stdin.write(fr)
            if k%150==0: print(k,'/',N,flush=True)
    ff.stdin.close(); ff.wait(); print('done',OUT)
