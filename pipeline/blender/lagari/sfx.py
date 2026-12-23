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
HD=P['HD']; h=mix(HD,[(0,hiss(HD),.25),(0,waves(HD),-.2)]); sf.write(sys.argv[2],h.astype(np.float32),SR)
S={k:(a,d) for k,a,d in P['shots']}; BD=P['BD']; L=[]
g0=S['s1'][0]; L+=[(g0,waves(S['s4'][0]-g0,4),-.1)]
a,d=S['s1']; L+=[(a,wind(d,8,.05),0)]
a,d=S['s2']; L+=[(a,crowd(d,.05),0)]+[(a+max(0,q-.05),fw(.13),p) for q,p in((0,.4),(.65,-.4),(1.65,.5),(2.75,0),(3.75,.3)) if q<d-.4]
a,d=S['s3']; L+=[(a,crowd(d,.025),0),(a+d-1.3,hiss(1.3)*.8,0)]
a,d=S['s4']; a5,d5=S['s5']; r=roar(d+d5+.7); e=np.interp(T(d+d5+.7),[0,.12,d+d5-.1,d+d5+.35,d+d5+.7],[0,1,.8,.25,0]); L+=[(a+.03,boom(.62),0),(a+.05,r[:len(e)]*e,0),(a+.35,whoosh(1.4,.3,.3),.2),(a5,whoosh(1.0,.22,.4),-.3)]
a,d=S['s6']; L+=[(a,wind(d,9,.17,140,700),0)]+[(a+q,norm(lp(N(.13),900)*np.exp(-T(.13)*22),.22),0) for q in(.36,.52,.78,1.02)]
a,d=S['s7']; L+=[(a,wind(d,10,.13,250,1300),0),(a+.05,whoosh(1.0,.34,.4),0)]+[(a+1.25+.75*i,flap(.13),(-1)**i*.3) for i in range(int((d-2)/.75))]+[(a+d-.75,splash(.2),0),(a+d-.4,splash(.3),.1)]
a,d=S['s8']; L+=[(a,waves(d,12),0)]+[(a+.25+.41*i,drip(.045),(-1)**i*.4) for i in range(int(d/.45))]+[(a+1.86,coins(.2),0),(a+1.86,boom(.14,90,.4),0)]
a,d=S['s9']; r=roar(d,.05); L+=[(a,bp(r,150,1800)*1.0,0),(a,hiss(d)*.28,.1)]
o=mix(BD,L); sf.write(sys.argv[3],o.astype(np.float32),SR); print('sfx',HD,BD,round(float(np.abs(o).max()),2))
