# hikaye_sfx.py <plan.json> <out.wav>: sahne geçişlerinde sayfa çevirme/kaydırma (swish), ilk ve son sahnede mühür vuruşu. Prosedürel, telifsiz.
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
P=json.load(open(sys.argv[1])); SR=44100; N=int((P[-1]['end']+1)*SR); L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(7)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def add(t0,sig,g,pan=0):
    s=int(max(0,t0)*SR); n=min(len(sig),N-s)
    if n>0: L[s:s+n]+=sig[:n]*g*(1-pan); R[s:s+n]+=sig[:n]*g*(1+pan)
def swish():
    n=int(0.4*SR); t=np.arange(n)/SR; w=rng.standard_normal(n); e=np.sin(np.pi*t/0.4)**2
    return (bp(w,1500,6000)*0.6+bp(w,300,900)*0.4)*e
def seal():
    n=int(0.9*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(70*np.exp(-t*8)+40)*t)*np.exp(-t*7)*1.4+bp(rng.standard_normal(n),600,3000)*np.exp(-t*40)*0.5
for k,p in enumerate(P):
    if k>0: add(p['start']-0.05,swish(),0.5,rng.uniform(-0.4,0.4))
add(0.15,seal(),0.9)
add(P[-1]['start']+0.1,seal(),0.7)
st=np.stack([L,R],1); st=st/max(np.abs(st).max(),1e-6)*0.9; sf.write(sys.argv[2],st,SR); print("sfx ok")
