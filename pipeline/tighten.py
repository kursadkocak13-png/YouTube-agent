# tighten.py in.wav segs.json out_prefix [gap=0.18] : trim silences between and inside sentences
import sys, json, numpy as np, soundfile as sf
a,sr=sf.read(sys.argv[1]); S=json.load(open(sys.argv[2])); out=sys.argv[3]; GAP=float(sys.argv[4]) if len(sys.argv)>4 else 0.18
fr=int(sr*0.01); thr=10**(-45/20)
def squeeze(c, maxp=0.16):
    # shorten long pauses inside a sentence; every cut is a 12 ms equal-power crossfade so no clicks
    e=np.array([np.sqrt(np.mean(c[i:i+fr]**2)) for i in range(0,len(c)-fr,fr)]); quiet=e<thr
    nz=np.where(~quiet)[0]; c=c[max(0,nz[0]-3)*fr:min(len(e),nz[-1]+6)*fr]; quiet=quiet[max(0,nz[0]-3):min(len(e),nz[-1]+6)]
    runs=[]; st=None
    for i,q in enumerate(list(quiet)+[False]):
        if q and st is None: st=i
        if not q and st is not None:
            if (i-st)*0.01>maxp: runs.append((st,i))
            st=None
    xf=int(0.012*sr); out=c[:0]; pos=0
    for a0,b0 in runs:
        keep=int(maxp/2/0.01)
        cut0=(a0+keep)*fr; cut1=(b0-keep)*fr
        seg=c[pos:cut0+xf]
        if len(out)>=xf:
            w=np.sin(np.linspace(0,np.pi/2,xf)); seg=seg.copy(); seg[:xf]=out[-xf:]*w[::-1]+seg[:xf]*w; out=out[:-xf]
        out=np.concatenate([out,seg]); pos=cut1
    seg=c[pos:]
    if len(out)>=xf and len(seg)>xf:
        w=np.sin(np.linspace(0,np.pi/2,xf)); seg=seg.copy(); seg[:xf]=out[-xf:]*w[::-1]+seg[:xf]*w; out=out[:-xf]
    return np.concatenate([out,seg])
parts=[]; segs=[]; t=0.0; f=int(0.008*sr)
for i,s in enumerate(S):
    c=squeeze(a[int(max(0,s['start']-0.05)*sr):int((s['end']+0.1)*sr)].copy()); c[:f]*=np.linspace(0,1,f); c[-f:]*=np.linspace(1,0,f)
    if i: parts.append(np.zeros(int(GAP*sr))); t+=GAP
    segs.append(dict(text=s['text'],start=round(t,3),end=round(t+len(c)/sr,3))); parts.append(c); t+=len(c)/sr
sf.write(out+".wav",np.concatenate(parts),sr); json.dump(segs,open(out+".json","w"),ensure_ascii=False,indent=1); print(round(t,2),"s")
