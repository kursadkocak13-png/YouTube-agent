# sfx_gen.py <plan.json> <out.wav> : procedural sound design aligned to the shot plan (jets, flak, explosion, wind, impacts)
import sys, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
P=json.load(open(sys.argv[1])); out=sys.argv[2]; SR=44100; T=P[-1]['end']+1; N=int(T*SR); L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(2)
bp=lambda x,lo,hi: sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x); lp=lambda x,f: sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def add(t0,sig,pan=0.0,g=1.0):
    s=int(t0*SR); n=min(len(sig),N-s)
    if n<=0: return
    L[s:s+n]+=sig[:n]*g*(1-pan)/1.0; R[s:s+n]+=sig[:n]*g*(1+pan)/1.0
def env(n,a,r): e=np.ones(n); A=int(a*SR); Rr=int(r*SR); e[:A]=np.linspace(0,1,A); e[-Rr:]=np.linspace(1,0,Rr); return e
def jet(dur,peak):            # turbine roar with a doppler-like sweep around the pass
    n=int(dur*SR); t=np.arange(n)/SR; w=rng.standard_normal(n); x=lp(w,900)*0.6+bp(w,1800,5000)*0.25
    whine=np.sin(2*np.pi*np.cumsum(2400*(1.15-0.3/(1+np.exp(-(t-peak)*3))))/SR)*0.05
    a=np.exp(-((t-peak)/(dur*0.35))**2); return (x+whine)*a
def boom(dur=2.5,big=False):
    n=int(dur*SR); t=np.arange(n)/SR; w=rng.standard_normal(n)
    body=lp(w,240 if big else 400)*np.exp(-t*(2.2 if big else 4.5))*(3.0 if big else 1.4)
    crack=bp(w,1500,7000)*np.exp(-t*30)*(0.6 if big else 0.35); sub=np.sin(2*np.pi*(45*np.exp(-t*2))*t)*np.exp(-t*3)*(1.2 if big else 0.4)
    return body+crack+sub
def wind(dur,g=0.25):
    n=int(dur*SR); t=np.arange(n)/SR; w=rng.standard_normal(n); x=bp(w,150,900)*(0.6+0.4*np.sin(2*np.pi*0.3*t+rng.uniform(0,6)))
    flap=bp(rng.standard_normal(n),300,2500)*(np.abs(np.sin(2*np.pi*3.1*t))**6)*0.5; return (x+flap)*g*env(n,0.6,0.8)
def hit_drum():
    n=int(1.6*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(55*np.exp(-t*1.2)+30)*t)*np.exp(-t*2.5)*1.3+lp(rng.standard_normal(n),200)*np.exp(-t*6)*0.6
for k,p in enumerate(P):
    s,d,t0=p['set'],p['end']-p['start'],p['start']
    if k>0 and P[k-1]['set']!=s: add(t0,hit_drum(),0,0.55)                     # cinematic impact on every cut
    if s=='air' and p.get('mode')!='who': add(t0,wind(d+3.5,0.12)); add(t0+0.5,lp(rng.standard_normal(int(6*SR)),300)*0.08*env(int(6*SR),2,2))
    if s=='eren': add(t0,wind(d,0.15)); [add(t0+rng.uniform(0.5,d-1),boom(2.0)*0.25,rng.uniform(-0.6,0.6)) for _ in range(3)]
    if s=='form': add(t0,jet(d+0.5,d*0.55),-0.2,1.1); add(t0+0.15,jet(d+0.5,d*0.6),0.3,0.8)
    if s=='hit':
        add(t0,jet(d,1.4),0,0.9); hitT=t0+d*0.33
        for _ in range(6): add(t0+rng.uniform(0.1,d-1.0),boom(2.2)*0.6,rng.uniform(-0.8,0.8))
        add(hitT,boom(4.0,True),0,1.1); add(hitT+0.2,lp(rng.standard_normal(int((d-1.9)*SR)),500)*0.35*env(int((d-1.9)*SR),0.2,1.0))   # burning roar
    if s=='chute': add(t0,wind(d+0.3,0.22),0.2)
    if s=='ground': add(t0,wind(d+0.3,0.14))
    if s=='flag': add(t0,wind(d+1,0.35),0.1)
st=np.stack([L,R],1); st=st/np.abs(st).max()*0.9; sf.write(out,st,SR); print("sfx",out,round(T,1),"s")
