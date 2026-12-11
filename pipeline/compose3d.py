# compose3d.py plan|preview|video <episode3d_module> <segments.json> <voice.wav> <frames_dir> <out>
import sys,json,subprocess,importlib,glob,numpy as np,cairo,soundfile as sf
from multiprocessing import Pool
sys.path.insert(0,__file__.rsplit('/',1)[0])
from anim_lib import *
MODE,EPM,SEGF,VOICE,FR,OUT=sys.argv[1:7]; FPS=int(__import__('os').environ.get('FPS',30)); TAIL=1.2
S=float(__import__('os').environ.get('RENDER_SCALE',1.5)); FW,FH=int(W*S),int(H*S)
ep=importlib.import_module(EPM); SEG=json.load(open(SEGF)); voice,sr=sf.read(VOICE); TOTAL=len(voice)/sr+TAIL
PLAN=ep.plan(SEG,TOTAL)
import os
WORDS=[]
if os.environ.get('WORDS'): WORDS=[tuple(w) for w in json.load(open(os.environ['WORDS']))]
for si,s in enumerate(SEG if not WORDS else []):
    ws=s['text'].split(); L=sum(len(w)+1 for w in ws); t=s['start']
    for w in ws: dt=(s['end']-s['start'])*(len(w)+1)/L; WORDS.append((si,w,t,t+dt)); t+=dt
LANDS=W>H; CAP_FS,CAP_W,CAP_Y=(38,1000,600) if LANDS else (44,600,1000)
def caption(ctx,T):
    cur=[s for s in range(len(SEG)) if SEG[s]['start']-0.05<=T<=SEG[s]['end']+0.3]
    if not cur or cur[0] in ep.NO_CAPTION: return
    ws=[w for w in WORDS if w[0]==cur[0]]
    ctx.select_font_face("DejaVu Sans",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(CAP_FS)
    lines=[[]]
    for w in ws:
        if ctx.text_extents(' '.join(x[1] for x in lines[-1]+[w])).x_advance>CAP_W and lines[-1]: lines.append([w])
        else: lines[-1].append(w)
    pages=[lines[i:i+2] for i in range(0,len(lines),2)]; pg=pages[0]
    for p in pages:
        if T>=p[0][0][2]-0.05: pg=p
    for li,ln in enumerate(pg):
        x=W/2-ctx.text_extents(' '.join(x[1] for x in ln)).x_advance/2; y=CAP_Y+li*CAP_FS*1.32
        for w in ln:
            c=PAL['gold'] if w[2]<=T<w[3] else (PAL['white'] if w[2]<=T else (0.78,0.78,0.78))
            ctx.move_to(x,y); ctx.text_path(w[1]); rgb(ctx,(0,0,0),0.9); ctx.set_line_width(7); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); rgb(ctx,c); ctx.fill()
            x+=ctx.text_extents(w[1]+' ').x_advance
def frame(i):
    T=i/FPS
    if os.path.exists(f"{FR}/f{i:05d}.png"): surf=cairo.ImageSurface.create_from_png(f"{FR}/f{i:05d}.png")
    else:
        from PIL import Image as _I
        a=np.asarray(_I.open(f"{FR}/f{i:05d}.jpg").convert('RGB')); h,w=a.shape[:2]; b=np.empty((h,w,4),np.uint8); b[...,0]=a[...,2]; b[...,1]=a[...,1]; b[...,2]=a[...,0]; b[...,3]=255
        surf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h); np.ndarray((h,w,4),np.uint8,surf.get_data())[:]=b; surf.mark_dirty()
    ctx=cairo.Context(surf)
    if surf.get_width()!=W: ctx.scale(surf.get_width()/W,surf.get_height()/H)
    p=next((p for p in PLAN if p['start']<=T<p['end']),PLAN[-1]); ep.overlay(ctx,p,T-p['start'],p['end']-p['start']); caption(ctx,T)
    if T>TOTAL-0.8 and not os.environ.get("NOFADE"): rgb(ctx,(0,0,0),ease((T-(TOTAL-0.8))/0.8)); ctx.paint()
    return np.ndarray((surf.get_height(),surf.get_width(),4),np.uint8,surf.get_data())[:,:,[2,1,0]].tobytes()
def music(n):
    t=np.arange(n)/sr; out=np.zeros(n)
    for f,a in ((73.4,0.5),(110,0.3),(146.8,0.2)): out+=a*np.sin(2*np.pi*f*t+0.3*np.sin(2*np.pi*0.2*t))
    out*=0.6+0.4*np.sin(2*np.pi*0.07*t); hic=[293.7,311.1,370,392,440,466.2,523.3,587.3]; rng=np.random.default_rng(3); pos=0.5; idx=4
    while pos<n/sr-2:
        idx=int(np.clip(idx+rng.integers(-2,3),0,7)); dur=rng.uniform(0.9,1.8); s0=int(pos*sr); m=min(int(dur*sr),n-s0); tt=np.arange(m)/sr; env=np.sin(np.pi*tt/dur)**2
        out[s0:s0+m]+=0.22*env*np.sin(2*np.pi*hic[idx]*tt+0.4*np.sin(2*np.pi*5*tt)); pos+=dur*rng.uniform(1.0,1.6)
    for p in PLAN:
        s0=int(p['start']*sr); m=min(int(0.8*sr),n-s0); tt=np.arange(m)/sr; out[s0:s0+m]+=1.2*np.sin(2*np.pi*(55+40*np.exp(-tt*20))*tt)*np.exp(-tt*6)
    return out/np.abs(out).max()
if __name__=='__main__':
    N=int(TOTAL*FPS)
    if MODE=='plan': json.dump(PLAN,open(OUT,'w')); print(round(TOTAL,2)); sys.exit()
    for f in sorted(glob.glob(FR+'/*.jpg')):   # jpg -> png for cairo
        pass
    if not os.environ.get('KEEP_JPG'): subprocess.run(f"cd {FR} && for f in *.jpg; do [ -f ${{f%.jpg}}.png ] || ffmpeg -v error -i $f ${{f%.jpg}}.png; done",shell=True)
    if MODE=='preview':
        from PIL import Image
        fs=sorted(glob.glob(FR+'/*.png')); sheet=Image.new('RGB',(240*5,427*((len(fs)+4)//5)))
        for k,f in enumerate(fs):
            i=int(f[-9:-4]); sheet.paste(Image.frombytes('RGB',(FW,FH),frame(i)).resize((240,427)),((k%5)*240,(k//5)*427))
        sheet.save(OUT); sys.exit()
    n=int(TOTAL*sr); v=np.zeros(n); v[:len(voice)]=voice if voice.ndim==1 else voice.mean(1)
    if os.environ.get('MUSIC'):
        sf.write(OUT+'.v.wav',v,sr)
        mg=os.environ.get('MUSIC_DB','-17')
        SFXF=os.environ.get('SFX'); fxin=['-i',SFXF] if SFXF else []
        fxf=f"[2:a]aresample=44100,aformat=channel_layouts=stereo,volume={os.environ.get('SFX_DB','-14')}dB[fx];" if SFXF else ""
        subprocess.run(['ffmpeg','-v','error','-y','-i',OUT+'.v.wav','-i',os.environ['MUSIC']]+fxin+['-filter_complex',
          f"[0:a]aresample=44100,aformat=channel_layouts=stereo,asplit=2[v][sc];[1:a]aresample=44100,volume={mg}dB[m];"+fxf+
          "[m][sc]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=600:makeup=1[md];"
          +("[v][md][fx]amix=inputs=3" if SFXF else "[v][md]amix=inputs=2")+":duration=first:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1:LRA=9",'-ar','48000',OUT+'.wav'],check=True)
    else:
        mix=v*0.95+music(n)*0.13; sf.write(OUT+'.wav',mix/np.abs(mix).max()*0.95,sr)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{FW}x{FH}','-r',str(FPS),'-i','-','-i',OUT+'.wav','-vf',f'scale={FW}:{FH}:flags=lanczos',
        '-c:v','libx264','-crf',os.environ.get('CRF','16'),'-preset',os.environ.get('PRESET','slow'),'-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as p:  # sınırlı parti: imap ffmpeg'i beklemez, 1080p karelerde bellek taşar (OOM)
        for b in range(0,N,64):
            for fr in p.imap(frame,range(b,min(N,b+64)),chunksize=4): ff.stdin.write(fr)
    ff.stdin.close(); ff.wait(); print('done',OUT)
