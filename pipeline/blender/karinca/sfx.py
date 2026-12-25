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
def bird(g=.05,f0=3200,n=4):   # serçe/bülbül: kısa kayan ötüşler
    d=.16*n+.1; x=np.zeros(int(d*SR))
    for i in range(n):
        t=T(.11); f=f0*rng.uniform(.85,1.25); y=np.sin(2*np.pi*(f*t+rng.uniform(-.5,.9)*f*t*t*4)+1.2*np.sin(2*np.pi*38*t))*np.sin(np.pi*t/.11)**2; s=int((i*.16+rng.uniform(0,.03))*SR); x[s:s+len(y)]+=y
    return norm(x,g)
def garden(d,a,pan=0): return [(a,wind(d,3+int(a),.05,300,2600),0)]+[(a+q+rng.uniform(0,.4),bird(rng.uniform(.018,.040),rng.uniform(2500,4100),int(rng.integers(2,6))),rng.uniform(-.7,.7)) for q in np.arange(.1,max(.2,d-.9),1.05)]
def tick(g=.05,n=1,d=1.0,rate=14):   # karınca ayağı: ince tıkırtı
    x=np.zeros(int(d*SR))
    for i in range(int(d*rate)):
        t=T(.012); y=bp(rng.standard_normal(len(t)),2200,9000)*np.exp(-t*420)*rng.uniform(.3,1); s=int((i/rate+rng.uniform(0,.02))*SR); m=min(len(y),len(x)-s); x[s:s+m]+=y[:m]
    return norm(x,g)
def quill(d,g=.07):   # kamış kalem cızırtısı
    t=T(d); return norm(bp(N(d),1500,6500)*np.clip(np.sin(2*np.pi*3.1*t)+.45*np.sin(2*np.pi*1.3*t+1),0,1)*(.5+.5*slow(d,16,8)),g)
def candle(d,g=.02): c=(rng.random(int(d*SR))<9/SR)*rng.standard_normal(int(d*SR)); return norm(bp(lfilter([1],[1,-.98],c),700,7000),g)
def chime(g=.16,f=620,d=2.2): t=T(d); return norm(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(1.7+1.3*j))/(j+1) for j,k in enumerate((1,2.01,2.76,4.1)))*np.clip(t/.004,0,1),g)
def step(g=.2): t=T(.3); return norm(lp(N(.3),240)*np.exp(-t*16)+.35*bp(N(.3),900,5000)*np.exp(-t*22),g)
def riser(d,g=.12): t=T(d); return norm(bp(N(d),90,700)*(t/d)**2.2,g)
HD=P['HD']; h=mix(HD+.4,garden(HD+.4,0)+[(.05,whoosh(1.1,.14,.4),0),(0,tick(.07,d=2.3),.1),(.12,boom(.30,46),0),(2.25,boom(.42,42),0),(2.6,tick(.05,d=HD-2.7),.3)]); sf.write(sys.argv[2],h.astype(np.float32),SR)
S={k:(a,d) for k,a,d in P['shots']}; BD=P['BD']; L=[]
a,d=S['s1']; L+=[(a,under(d,.12),0),(a,candle(d,.03),.4),(a,tick(.06,d=d*.68),.2),(a,riser(d*.72,.14),0),(a+d*.70,boom(.45,40),0)]
a,d=S['s2']; L+=garden(d,a)+[(a,tick(.07,d=d,rate=34),-.2),(a+.02,whoosh(.9,.08),0)]
a,d=S['s3']; L+=[(a,candle(d,.03),-.4),(a+.1,quill(d-.2,.045),0),(a+.3,tick(.035,d=d-.6),.4)]
a,d=S['s4']; L+=[(a,candle(d,.03),.4),(a,quill(1.9,.05),0),(a+2.0,klak(.05),.2),(a+.1,creak(d*.5,.02,80,14),-.2)]
a,d=S['s5']; L+=[(a,wind(d,7,.07),0),(a+.05,chime(.10,520),-.3),(a+d*.28,creak(d*.34,.06,95,9),0),(a+d*.60,boom(.42,42),0),(a+d*.62,chime(.17,392),.3)]
a,d=S['s6']; L+=garden(d,a)+[(a,tick(.07,d=d,rate=26),0),(a+.25,step(.22),-.1),(a+.85,step(.24),.1)]
a,d=S['s7']; L+=garden(d,a)+[(a+1.1,tick(.06,d=max(.4,d-1.3)),.1),(a+.3,whoosh(1.6,.08,.5),0)]
o=mix(BD,L); sf.write(sys.argv[3],o.astype(np.float32),SR); print('sfx',HD,BD,round(float(np.abs(o).max()),2))
