# music_gen.py <out.wav> <seconds> [mood=epic|somber|warm] [seed]
# Code-composed documentary underscore in makam Hicaz: string pad + ney lead + soft bendir, reverb. Free, no samples.
import sys, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
out=sys.argv[1]; DUR=float(sys.argv[2]); MOOD=sys.argv[3] if len(sys.argv)>3 else "epic"; rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 7)
SR=44100; N=int(DUR*SR); t=np.arange(N)/SR
CFG={"epic":dict(bpm=76,drum=0.55,pad=0.5,ney=0.32,root=146.83),"somber":dict(bpm=60,drum=0.25,pad=0.6,ney=0.38,root=138.59),"warm":dict(bpm=68,drum=0.4,pad=0.5,ney=0.34,root=146.83)}[MOOD]
R=CFG["root"]; beat=60/CFG["bpm"]; bar=beat*4
# Hicaz on D: D Eb F# G A Bb C D  (semitones 0 1 4 5 7 8 10 12)
SC=[0,1,4,5,7,8,10,12,13,16,17,19]
f=lambda st: R*2**(st/12)
def lp(x,fc,order=2): return sosfilt(butter(order,fc,'low',fs=SR,output='sos'),x)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def env(n,a,r):
    e=np.ones(n); A=min(n,int(a*SR)); Rr=min(n-A,int(r*SR)); e[:A]=np.linspace(0,1,A); 
    if Rr>0: e[-Rr:]=np.linspace(1,0,Rr)
    return e
L=np.zeros(N); Rch=np.zeros(N)
# --- string pad: chord every 2 bars, detuned band-limited saws
CH=[[0,7,12],[ -4+12-12, 5, 8+12-12],[1,5,8],[0,7,12],[-2,5,10],[1,4,8],[0,4,7],[0,7,12]]   # i, iv-ish, bII, i, bVII, bII, I(hicaz), i
CH=[[0,7,12,16-12+12],[5-12+12,8,12],[1,5,8],[0,7,12],[-2,2,5],[1,5,8],[0,4,7],[0,7,12]]
seg=bar*2; k=0; pos=0.0
while pos<DUR:
    s0=int(pos*SR); n=min(int((seg+1.5)*SR),N-s0); tt=np.arange(n)/SR; sig=np.zeros(n)
    for st in CH[k%len(CH)]:
        fr=f(st-12)
        for det in (-0.12,0.0,0.11):
            ph=2*np.pi*fr*2**(det/12)*tt+rng.uniform(0,6)
            sig+=sum(np.sin(h*ph)/h for h in range(1,9))*0.06
    sig=lp(sig,1400)*env(n,1.6,1.8); L[s0:s0+n]+=sig*CFG["pad"]; Rch[s0:s0+n]+=np.roll(sig,int(0.011*SR))*CFG["pad"]
    pos+=seg; k+=1
# low drone on the tonic
dr=(np.sin(2*np.pi*f(-12)*t)+0.4*np.sin(2*np.pi*f(-5)*t))*0.10*(0.8+0.2*np.sin(2*np.pi*t/9)); L+=dr; Rch+=dr
# --- ney: breathy sine with vibrato and glides, phrases on scale degrees, sparse
pos=bar*1.0; last=4
while pos<DUR-bar:
    phrase=rng.integers(3,6)
    for j in range(phrase):
        last=int(np.clip(last+rng.choice([-2,-1,-1,1,1,2]),0,len(SC)-1)); d=beat*rng.choice([1,1.5,2,3]); s0=int(pos*SR); n=min(int(d*SR),N-s0)
        if n<=0: break
        tt=np.arange(n)/SR; fr=f(SC[last]); vib=1+0.006*np.sin(2*np.pi*5.2*tt)*np.clip(tt/0.4,0,1)
        ph=2*np.cumsum(np.pi*fr*vib)/SR*1.0
        tone=np.sin(ph)+0.25*np.sin(2*ph)+0.08*np.sin(3*ph)
        breath=bp(rng.standard_normal(n),fr*0.8,fr*3)*0.35
        e=env(n,0.12,min(0.35,d*0.5))*(0.85+0.15*np.sin(np.pi*tt/d)); sig=(tone+breath)*e*CFG["ney"]*0.5
        L[s0:s0+n]+=sig*0.9; Rch[s0:s0+n]+=sig*1.1; pos+=d
    pos+=bar*rng.uniform(1.0,2.0)
# --- bendir (frame drum): düm (low) / tek (slap) pattern
pat=[("D",0),("T",1.5),("D",2),("T",3),("T",3.5)]
b=0.0
while b<DUR:
    for kind,o in pat:
        p=b+o*beat; s0=int(p*SR)
        if s0>=N: break
        n=min(int(0.5*SR),N-s0); tt=np.arange(n)/SR
        if kind=="D": hit=np.sin(2*np.pi*(62+38*np.exp(-tt*30))*tt)*np.exp(-tt*7)*0.9
        else: hit=bp(rng.standard_normal(n),900,4000)*np.exp(-tt*35)*0.35+np.sin(2*np.pi*190*tt)*np.exp(-tt*25)*0.2
        g=CFG["drum"]*min(1,max(0,(p-bar*2)/bar))       # drums enter after 2 bars
        L[s0:s0+n]+=hit*g; Rch[s0:s0+n]+=hit*g*0.9
    b+=bar
# --- reverb (synthetic hall IR) and master
ir_n=int(2.6*SR); ir=rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/SR*2.4); ir=lp(ir,5000); ir/=np.abs(ir).sum()**0.5*8
L=L+0.5*fftconvolve(L,ir)[:N]; Rch=Rch+0.5*fftconvolve(Rch,ir[::-1].copy()*0+np.roll(ir,97))[:N]
import os
if os.environ.get('LOOP')=='1':
    # seamless loop: the last 1.5 s cross-fade into the opening, so the track's end flows straight into its start
    X=int(1.5*SR); w=np.linspace(0,1,X)
    for ch in (L,Rch): ch[:X]=ch[:X]*w+ch[N-X:N]*(1-w)
    fade=np.ones(N); fade[N-X:]=1.0
    L=np.concatenate([L[:N-X]]); Rch=np.concatenate([Rch[:N-X]]); t=t[:N-X]; fade=fade[:N-X]
else:
    fade=np.clip(t/2.5,0,1)*np.clip((DUR-t)/3.0,0,1)
st=np.stack([L*fade,Rch*fade],1); st=st/np.abs(st).max()*0.9
sf.write(out,st,SR); print("music",out,DUR,"s",MOOD)
