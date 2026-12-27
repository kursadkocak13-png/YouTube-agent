# gem.py — ham taş, armut kesim elmas, kaşık, parıltı, akçe, terazi (özgün)
from kshots import *; from kshots import __dict__ as _k; from lib3 import _M
def gmats(raw=False):
    C=('#aeb2ae','#8f9691','#c9cdc8','#767d7a','#9ea39a') if raw else ('#f4fbff','#b9d3e6','#e3eef6','#5f86a8','#93b4cf','#ffffff','#2f4c68')
    return [mat(('ham%d' if raw else 'elm%d')%i,c,.22 if raw else .06,coat=1,emit=c,es=.05 if raw else .22) for i,c in enumerate(C)]
def facet(vs,fs,par,raw=False,seed=1,name='tas'):
    M=gmats(raw); o=mesh(name,vs,fs,M[0],par,smooth=False); [o.data.materials.append(m) for m in M[1:]]; r=random.Random(seed)
    for p in o.data.polygons: p.material_index=r.randrange(len(M))
    return o
def ham(par,s=.06,seed=3):   # yuvarlakça ham taş
    r=random.Random(seed); n=9; R=[]
    for i,(q,z) in enumerate(((.03,-.92),(.62,-.72),(.95,-.22),(.98,.25),(.62,.72),(.03,.95))): R.append([V((q*math.cos(2*pi*(j+.5*(i%2))/n)*r.uniform(.86,1.1),q*math.sin(2*pi*(j+.5*(i%2))/n)*r.uniform(.86,1.1),z*r.uniform(.9,1.08))) for j in range(n)])
    vs=[p for q in R for p in q]; fs=[]
    for i in range(5):
        for j in range(n):
            a=i*n+j; b=i*n+(j+1)%n; c=a+n; d=b+n; fs+=[(a,b,c),(b,d,c)] if i%2==0 else [(a,b,d),(a,d,c)]
    e=empty('hm',par); o=facet(vs,fs,e,True,seed); o.scale=(s,)*3; return e
def pearo(th): return .58*math.sin(th)*max(0,math.sin(th/2))**.75,.5*math.cos(th)+.02
def outline(n,k=1.0,off=0):   # eşit aralıklı armut çevresi
    P=[pearo(2*pi*i/600) for i in range(601)]; L=[0]
    for a,b in zip(P,P[1:]): L.append(L[-1]+math.dist(a,b))
    O=[]
    for i in range(n): d=((i+off)/n)%1*L[-1]; O.append((float(np.interp(d,L,[p[0] for p in P]))*k,float(np.interp(d,L,[p[1] for p in P]))*k))
    return O
def elmas(par,s=.3,n=16,seed=4):   # yüzü -Y, sivri ucu yukarı
    R=[]
    for i,(k,h) in enumerate(((.78,-.10),(1.0,.0),(.98,.05),(.74,.17),(.42,.25),(.02,.28))): R.append([V((x,-h,y-.03*(1-k))) for x,y in outline(n,k,.5*(i%2))])
    vs=[p for q in R for p in q]; fs=[tuple(range(n))]
    for i in range(5):
        for j in range(n): a=i*n+j; b=i*n+(j+1)%n; c=a+n; d=b+n; fs+=[(a,b,c),(b,d,c)] if i%2==0 else [(a,b,d),(a,d,c)]
    e=empty('el',par); o=facet(vs,fs,e,False,seed); o.scale=(s,)*3; return e
def minik(par,s,seed):   # küçük yuvarlak taş, yüzü -Y
    vs=[]; n=7
    for i,(k,h) in enumerate(((.9,-.2),(1,.0),(.62,.42),(.02,.52))): vs+=[(k*math.cos(2*pi*(j+.5*(i%2))/n),-h,k*math.sin(2*pi*(j+.5*(i%2))/n)) for j in range(n)]
    fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(3) for j in range(n)]; o=facet(vs,fs,par,False,seed,'mk'); o.scale=(s,)*3; return o
class Kasikci:
    """armut elmas + iki sıra 49 küçük taş + gümüş yuva"""
    def __init__(s,par,k=.3):
        s.o=empty('kasik_elmas',par); s.k=k; s.e=elmas(s.o,k); s.r=[]
        for q,(n,a) in enumerate(((23,1.20),(26,1.40))):
            for i,(x,y) in enumerate(outline(n,a,.5)): m=minik(s.o,k*(.062 if q==0 else .066),i+q*40); s.r.append((m,V((x*k,.02*k,y*k)),(i/n+q*.13)%1))
        vs=[];L=outline(60,1.52); vs=[(x*k,y0,y*k) for y0 in(.05*k,.10*k) for x,y in L]; s.p=mesh('yuva',vs,[tuple(range(60)),tuple(range(60,120))[::-1]]+[(i,i+60,(i+1)%60+60,(i+1)%60) for i in range(60)],mat('gumus','#a9adb0',.32,.95,bump=.2,bs=60),s.o,smooth=False)
    def ring(s,u):   # 0 dağınık/yok, 1 yerinde
        for o,p,f in s.r:
            q=min(1,max(0,u*1.5-f*.5)); q=ease(q); a=(1-q)*2.4; d=p*(1+1.6*(1-q)); o.location=(d.x*math.cos(a)-d.z*math.sin(a),p.y-.25*(1-q)*s.k,d.x*math.sin(a)+d.z*math.cos(a)); o.hide_render=q<=.02; o.rotation_euler=(0,3*(1-q),0)
        s.p.hide_render=u<.55; w=fr(u,.55,1); s.p.scale=(max(w,.01),1,max(w,.01))
class Glint:
    """dört kollu ışık pırıltısı: noktalar ebeveyn uzayında"""
    def __init__(s,par,n,seed=1,size=.06):
        r=random.Random(seed); m=glow('pirilti','#fff6e0',9); s.L=[]; s.size=size
        for i in range(n): e=empty('gl',par); e.rotation_mode='QUATERNION'; [sph((0,0,0),k,m,e,seg=8) for k in((1,.02,.028),(.028,.02,1),(.13,.02,.13))]; s.L.append((e,r.random(),r.uniform(.6,1.2),r.uniform(.6,1.1)))
    def at(s,t,P,cam,k=1):
        for i,(e,p,w,z) in enumerate(s.L):
            q=(t*w+p)%1; a=max(0,1-abs(q-.35)/.22)*k; a=a*a*(3-2*a); e.location=P[(i+int(t*w+p)*3)%len(P)]; e.scale=(max(1e-4,s.size*z*a),)*3; [setattr(c,'hide_render',a<.03) for c in e.children]; pq=e.parent.matrix_world.to_quaternion() if e.parent else Matrix.Identity(3).to_quaternion(); e.rotation_quaternion=pq.inverted()@cam.rotation_quaternion@__import__('mathutils').Quaternion((1,0,0),pi/2)
def tahta(i=0): return mat('kasikt%d'%i,('#b07a3e','#c08c4c','#9a6430')[i%3],.5,var=.35,vs=9,bump=.25,bs=40,coat=.25)
def kasik(par,s=1.0,i=0):   # sap -Z, kepçe +Z, ağzı -Y; boy ~.36
    e=empty('ks',par); e.scale=(s,)*3; m=tahta(i); mesh('sap',*tube([(0,.004,-.20),(0,0,-.10),(0,.002,.02),(0,.010,.075)],[.0085,.0105,.0095,.016],12,16),m,e); sph((0,.004,-.205),.0125,m,e,seg=12)
    k=mesh('kp',*lathe([(math.sin(a),-math.cos(a)) for a in [pi/2*j/9 for j in range(10)]],28,cap=False),m,e); k.data.vertices[0].co; k.rotation_euler=(pi/2,0,0); k.scale=(.045,.062,.030); k.location=(0,-.004,.128); so=k.modifiers.new('s','SOLIDIFY'); so.thickness=.10; so.offset=1; return e
def akce(par,loc,s=.034,rot=0): c=empty('ak',par,loc); g=mat('akce','#e6e8e4',.34,.55,bump=.6,bs=70); cyl((0,0,0),s,.007,g,c,n=22); torus((0,0,.007),s*.78,.0022,g,c,n=22,k=6); c.rotation_euler.z=rot; return c
def terazi(par,loc,s=1):
    o=empty('tz',par,loc); o.scale=(s,)*3; b=mat('brass','#b8862f',.3,.9); mesh('ay',*lathe([(.11,0),(.11,.015),(.03,.03),(.014,.06),(.012,.52),(.022,.54),(.001,.57)],28),b,o); k=empty('kol',o,(0,0,.52)); mesh('kl',*tube([(-.24,0,.0),(0,0,.018),(.24,0,0)],[.006,.011,.006],10,16),b,k); P=[]
    for sx in(-1,1):
        p=empty('kf',k,(sx*.24,0,0)); [mesh('ip',*tube([(0,0,0),(.07*math.cos(a),.07*math.sin(a),-.25)],.0018,5,2),b,p) for a in(.5,2.6,4.7)]; mesh('kf',*lathe([(.001,-.275),(.05,-.268),(.082,-.248),(.078,-.246),(.045,-.262),(.001,-.268)],26),b,p); P.append(p)
    def an(a): k.rotation_euler.y=a; [setattr(p.rotation_euler,'y',-a) for p in P]
    return an
