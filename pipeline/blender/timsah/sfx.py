# sfx.py <plan.json> <hook.wav> <body.wav> — tamamı sentez (telifsiz) efektler
import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,lfilter
SR=48000; rng=np.random.default_rng(7); P=json.load(open(sys.argv[1]))
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,min(b,23000)],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def N(d): return rng.standard_normal(int(d*SR))
def T(d): return np.arange(int(d*SR))/SR
def env(d,a,r):
    t=T(d); return np.clip(t/max(a,1e-3),0,1)*np.clip((d-t)/max(r,1e-3),0,1)
def slow(d,f,seed):
    r=np.random.default_rng(seed); k=int(d*f)+3; return np.interp(T(d)*f,np.arange(k),r.random(k))
def norm(x,g): return x/max(np.abs(x).max(),1e-6)*g
def hiss(d):   # fitil
    x=bp(N(d),2500,11000)*(.35+.65*slow(d,30,1)); c=(rng.random(int(d*SR))<35/SR)*rng.standard_normal(int(d*SR)); return norm(x,.12)+norm(bp(lfilter([1],[1,-.985],c),900,9000),.16)
def waves(d,s=2): return norm(bp(N(d),120,1400)*(.25+.75*slow(d,.55,s)**1.5),.10)
def wind(d,s=3,g=.16,lo=180,hi=900): return norm(bp(N(d),lo,hi)*(.3+.7*slow(d,1.3,s)),g)
def boom(g=.6,f=48,d=1.6): t=T(d); return norm(np.sin(2*np.pi*(f*t+22*(1-np.exp(-t*7))/7*3))*np.exp(-t*3.2)+.5*lp(N(d),240)*np.exp(-t*5),g)
def roar(d,g=.42): t=T(d); return norm((lp(N(d),260)*1.5+.55*bp(N(d),300,2600)*(.6+.4*slow(d,24,5)))*(1+.25*slow(d,9,6)),g)
def crowd(d,g=.05):
    x=np.zeros(int(d*SR))
    for i in range(14):
        f=rng.uniform(110,230); t=T(d); ph=2*np.pi*np.cumsum(f*(1+.06*np.interp(t*3,np.arange(int(d*3)+3),rng.standard_normal(int(d*3)+3))))/SR; saw=np.sign(np.sin(ph))*.3+np.sin(ph); x+=bp(saw,350+60*i%500,1500+90*i)*slow(d,4.5,40+i)**2
    return norm(x,g)
def fw(g=.16): d=1.5; t=T(d); return norm(lp(N(d),700)*np.exp(-t*9)+.35*np.where(t>.18,bp(N(d),3000,9000)*(rng.random(len(t))<.03)*np.exp(-(t-.18)*3.5),0)*6,g)
def whoosh(d,g=.25,a=.45): t=T(d); e=np.exp(-((t-a*d)/(d*.2))**2); return norm(bp(N(d),200,2400)*e,g)
def flap(g=.2): d=.34; t=T(d); return norm(lp(N(d),650)*np.sin(np.pi*t/d)**2*(1+.5*np.sin(2*np.pi*34*t)),g)
def splash(g=.35): d=1.6; t=T(d); return norm(bp(N(d),350,6500)*np.clip(t/.02,0,1)*np.exp(-t*3.4)+.5*lp(N(d),300)*np.exp(-t*7),g)
def coins(g=.2):
    d=1.1; x=np.zeros(int(d*SR))
    for i in range(16):
        s=int((rng.random()**1.6*.55)*SR); t=T(.32); f=rng.uniform(3100,6900); y=sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(16+9*j))/(j+1) for j,k in enumerate((1,1.47,2.09)))*rng.uniform(.3,1); x[s:s+len(y)]+=y[:len(x)-s]
    return norm(x,g)
def drip(g=.05): t=T(.12); return norm(np.sin(2*np.pi*(900+1500*t/.12)*t)*np.exp(-t*38),g)
def mix(D,L):
    o=np.zeros((int(D*SR),2))
    for t0,x,pan in L:
        s=int(max(0,t0)*SR); n=min(len(x),len(o)-s)
        if n>0: x=x[:n].copy(); f=min(240,n//2); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); o[s:s+n]+=x[:,None]*np.array([1-max(0,pan)*.6,1+min(0,pan)*.6])
    return o
def davul(d,g=.12,bpm=112):   # düğün davulu: düm-tek
    x=np.zeros(int(d*SR)); q=60/bpm/2; pat='D.tDt.tt'
    for i in range(int(d/q)):
        c=pat[i%8]
        if c=='.': continue
        t=T(.3); y=(np.sin(2*np.pi*(72+30*np.exp(-t*30))*t)*np.exp(-t*13)+.12*lp(N(.3),900)*np.exp(-t*40)) if c=='D' else .45*bp(N(.3),700,3200)*np.exp(-t*48); s=int(i*q*SR); n=min(len(y),len(x)-s); x[s:s+n]+=y[:n]
    return norm(x,g)
def klak(g=.3): t=T(.25); return norm(sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((310,28),(720,42),(1380,60)))+.6*lp(N(.25),1800)*np.exp(-t*60),g)
def bubbles(d,g=.10):
    x=np.zeros(int(d*SR))
    for i in range(int(d*13)):
        t=T(.10); f=rng.uniform(260,900); y=np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*34)*rng.uniform(.2,1); s=int(rng.random()*(len(x)-len(y))); x[s:s+len(y)]+=y
    return norm(x,g)
def creak(d,g=.05,f=70,s=5): t=T(d); return norm(bp(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.35*slow(d,3,s)))/SR)),250,1600)*slow(d,2.2,s+1)**3,g)
def under(d,g=.16): return norm(lp(N(d),170)*(.5+.5*slow(d,.8,31)),g)
HD=P['HD']; h=mix(HD+.4,[(0,waves(HD+.4),-.2),(.16,splash(.62),0),(.14,boom(.42,42),0),(.45,roar(1.3,.16)*np.exp(-T(1.3)*1.6),0),(1.40,splash(.30),.15),(1.42,klak(.22),0),(1.0,crowd(HD-.6,.035),-.3)]); sf.write(sys.argv[2],h.astype(np.float32),SR)
S={k:(a,d) for k,a,d in P['shots']}; BD=P['BD']; L=[]
a,d=S['s1']; L+=[(a,waves(d,4),-.1),(a+.2,creak(d-.2,.05),.2)]+[(a+.3+.5*i,drip(.04),(-1)**i*.4) for i in range(int(d/.5)-1)]
a,d=S['s2']; L+=[(a,under(d,.10),0),(a,creak(d,.09,58,9),-.2)]+[(a+.35+2.17*i,whoosh(1.0,.09),0) for i in range(int(d/2.17)+1)]+[(a+.25+.55*i,drip(.06),.3) for i in range(int(d/.55)-1)]
a,d=S['s3']; L+=[(a,waves(d,6),-.1),(a,crowd(d,.05),0),(a,davul(d,.17),.3)]
a,d=S['s4']; L+=[(a,creak(d,.045,90,14),.2)]+[(a+q,klak(.09),.2) for q in(1.62,3.5) if q<d-.3]
a,d=S['s5']; td=min(d-2.2,2.55); L+=[(a,waves(d,8),0),(a+.93,klak(.42),0),(a+.95,splash(.16),0),(a+1.83,klak(.46),0),(a+1.85,splash(.18),0),(a+td+.55,splash(.36),0),(a+td+1.2,bubbles(max(.6,d-td-1.2),.14),0)]
a,d=S['s6']; L+=[(a,under(d+.1,.22),0),(a,bubbles(d,.10),.2),(a+.4,creak(d-.4,.05,44,21),-.2)]
a,d=S['s7']; L+=[(a,waves(d,12),0),(a+.10,splash(.62),0),(a+.10,boom(.45,42),0),(a+1.32,splash(.26),.15),(a+1.3,crowd(d-1.3,.07),0),(a+1.7,davul(d-1.7,.17),.2)]
a,d=S['s8']; L+=[(a,waves(d,14),0),(a,crowd(d,.045),0),(a,davul(d,.15),.2)]
o=mix(BD,L); sf.write(sys.argv[3],o.astype(np.float32),SR); print('sfx',HD,BD,round(float(np.abs(o).max()),2))
