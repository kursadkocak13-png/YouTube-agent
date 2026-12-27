# shots.py — "Karınca fetvası" sahneleri (hepsi kodla özgün 3B)
import sys,time,os; from croc import *; from mathutils import Matrix
def fr(t,a,b): return ease((t-a)/(b-a))
def bump_(t,a,w): return max(0,1-abs(t-a)/w)
def lamp(e=60,par=None,loc=(0,0,0),size=1.5,col='#ffd9b8',to=(0,0,0)): l=light('AREA',loc,e,col,size,par); aim(l,to); l.visible_glossy=False; return l
class Ant:
    """yüz -Y; boy 1 birim (ölçeklenir)"""
    def __init__(s,par,k=.06,hero=False,col='#5a1d0c'):
        s.o=o=empty('ant',par); o.scale=(k,)*3; o.rotation_mode='QUATERNION'; m=mat('antm'+col,col,.22,var=.35,vs=3,bump=.12,bs=30,coat=.9,sub=.05); d=mat('antd','#2c0d06',.3,coat=.6); e=mat('ante','#0a0504',.06,coat=1); n=28 if hero else 14
        s.b=empty('ab',o); H=s.h=empty('hd',s.b,(0,-.30,.33)); sph((0,-.13,.0),(.155,.17,.135),m,H,seg=n); [sph((sx*.115,-.19,.045),(.045,.055,.06),e,H,seg=max(10,n//2)) for sx in(-1,1)]
        if hero: [sph((sx*.13,-.232,.072),.011,glow('aspec','#ffffff',3),H,seg=8) for sx in(-1,1)]
        sph((0,-.10,.30),(.12,.22,.12),m,s.b,seg=n); sph((0,.14,.27),(.045,.07,.055),m,s.b,seg=12); s.g=empty('gs',s.b,(0,.20,.29)); sph((0,.27,.06),(.20,.31,.19),m,s.g,seg=n); [torus((0,q,.06),r,.008,d,s.g,(pi/2,0,0),28,6) for q,r in((.12,.176),(.27,.197),(.42,.168))]
        for sx in(-1,1): mesh('md',*tube([(sx*.05,-.27,-.04),(sx*.10,-.35,-.06),(sx*.015,-.41,-.06)],[.035,.03,.006],8,10),d,H)
        s.an=[]
        for sx in(-1,1): a=empty('at',H,(sx*.05,-.26,.07)); mesh('a1',*tube([(0,0,0),(sx*.12,-.14,.17),(sx*.17,-.36,.10),(sx*.19,-.50,.02)],[.016,.013,.014,.018],7,14),d,a); s.an.append((a,sx))
        s.L=[]; 
        for i,(y,fy) in enumerate(((-.20,-.50),(-.10,-.08),(.0,.42))):
            for sx in(-1,1): e_=empty('lg',s.b,(sx*.09,y,.27)); mesh('l',*tube([(0,0,0),(sx*.16,(fy-y)*.35,.20),(sx*.30,(fy-y)*.75,-.08),(sx*.38,fy-y,-.262),(sx*.44,(fy-y)*1.12,-.268)],[.030,.030,.018,.012,.010],7,16),d,e_); s.L.append((e_,sx,(i+(sx>0))%2))
    def walk(s,t,sp=1,ph=0,look=0,nod=0):
        a=t*13*sp+ph
        for e,sx,q in s.L: p=a+q*pi; e.rotation_euler=(0,-sx*.22*max(0,math.cos(p))*min(1,sp),sx*.26*math.sin(p)*min(1,sp))
        s.b.location.z=.012*math.sin(2*a)*min(1,sp); s.h.rotation_euler=(nod+.05*math.sin(t*3+ph),0,look+.10*math.sin(t*1.7+ph)); s.g.rotation_euler.x=.08*math.sin(t*2+ph)
        for e,sx in s.an: e.rotation_euler=(.22*math.sin(t*7+ph+sx),0,sx*.18*math.sin(t*5.3+ph*2+sx))
    def put(s,p,fwd,up):
        f=V(fwd).normalized(); u=(V(up)-f*V(up).dot(f)).normalized(); x=f.cross(u)*-1; R=Matrix((x,-f,u)).transposed(); 
        if R.determinant()<0: x=-x; R=Matrix((x,-f,u)).transposed()
        s.o.location=p; s.o.rotation_quaternion=R.to_quaternion()
def path(P,n=160): return [V(q) for q in spline(P,n)]
def on(Q,rad,u,upd):   # yol üstünde konum: u 0..1
    n=len(Q)-1; x=min(max(u,0),.9999)*n; i=int(x); f=x-i; p=Q[i].lerp(Q[i+1],f); d=(Q[min(n,i+2)]-Q[max(0,i-1)]).normalized(); up=(V(upd)-d*V(upd).dot(d)).normalized(); r=rad(u) if callable(rad) else rad; return p+up*r*.97,d,up
bark=lambda: mat('bark','#6b4a30',.9,var=.55,vs=7,bump=1,bs=16)
def leafm(i): return mat('leaf%d'%i,('#4f7f2a','#6d9a35','#3c6a26','#8aa83a')[i%4],.55,var=.25,vs=9,sub=.12,coat=.2)
def leaf(par,p,d,s=.13,seed=0):
    r=random.Random(seed); vs=[];fs=[]; n=7
    for i in range(n+1): f=i/n; w=.30*math.sin(pi*f**.8)**.9*(1-f*.12); [vs.append((x*w*s,f*s,(.10*abs(x)-.22*f*f)*s)) for x in(-1,-.5,0,.5,1)]
    fs=[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(n) for j in range(4)]; o=mesh('lf',vs,fs,leafm(seed),par); o.location=p; o.rotation_mode='QUATERNION'; o.rotation_quaternion=V(d).to_track_quat('Y','Z')@__import__('mathutils').Quaternion((0,1,0),r.uniform(-.9,.9)); return o
def _prof(P,k=6):   # armut kesiti: Catmull-Rom ile yumuşak
    Q=[P[0]]+P+[P[-1]]; O=[]
    for i in range(1,len(Q)-2):
        for j in range(k):
            t=j/k; O.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a,b,c,d in zip(*Q[i-1:i+3])))
    O.append(P[-1]); return [(max(.001,r),z) for r,z in O]
PROF=_prof([(.001,-2.45),(.25,-2.42),(.62,-2.2),(.82,-1.75),(.76,-1.3),(.50,-.85),(.34,-.5),(.22,-.3),(.001,-.25)])
def pear(par,p,s=.075,seed=0):
    r=random.Random(seed); m=mat('pear%d'%(seed%3),('#d9b23a','#c9a02c','#b9b53c')[seed%3],.38,var=.35,vs=5,bump=.12,bs=50,coat=.4,sub=.12); o=empty('pe',par,p); mesh('p',*lathe(PROF,48),m,o).scale=(s,)*3; mesh('st',*tube([(0,0,0),(.05*s,0,-.15*s),(0,0,-.32*s)],[.05*s,.04*s,.05*s],6,8),bark(),o); o.rotation_euler=(r.uniform(-.1,.1),r.uniform(-.1,.1),r.random()*6); return o
def branch(par,P,r0,r1,leaves=26,pears=5,seed=0,ls=.13,ps=.062,avoid=None):
    r=random.Random(seed); Q=path(P); n=len(Q)-1; mesh('br',*tube(P,[r0,r0*.85,(r0+r1)/2,r1],16,60),bark(),par); rad=lambda u:float(np.interp(u,[0,.33,.66,1],[r0,r0*.85,(r0+r1)/2,r1])); A=[]
    for i in range(leaves):
        u=.12+.88*r.random(); p=Q[int(u*n)]; a=r.uniform(0,2*pi); d=V((math.cos(a),math.sin(a)*.7,r.uniform(-.5,.35)))
        if avoid and avoid(p,d): continue
        b=p+d.normalized()*r.uniform(.05,.11); mesh('tw',*tube([p,p.lerp(b,.5)+V((0,0,.01)),b],[.006,.005,.003],5,5),bark(),par); A.append((leaf(par,b,d+V((0,0,-.25)),ls*r.uniform(.75,1.2),seed*50+i),r.random()*6)); 
        if r.random()<.6: A.append((leaf(par,b,V((-d.y,d.x,d.z-.2)),ls*r.uniform(.6,1),seed*50+i+7),r.random()*6))
    for i in range(pears): u=.25+.7*(i+r.random()*.6)/pears; k=pear(par,Q[int(min(.98,u)*n)]-V((0,0,rad(u)*.9)),ps*r.uniform(.85,1.1),seed*9+i); A.append((k,r.random()*6))
    return Q,rad,A
def sway(A,t,k=.05):
    for i,(o,p) in enumerate(A):
        if o.rotation_mode=='QUATERNION':
            if 'q' not in o: o['q']=tuple(o.rotation_quaternion)
            q=__import__('mathutils').Quaternion(o['q']); o.rotation_quaternion=q@__import__('mathutils').Quaternion((1,0,0),k*math.sin(t*2.2+p))
        else: o.rotation_euler.x=k*.8*math.sin(t*1.6+p)
def garden(root,far=True,seed=3):
    """güneşli has bahçe: çim, taş yol, ağaçlar, köşk, uzakta kubbeler"""
    r=random.Random(seed); g=mat('grass','#5f8a34',.95,var=.45,vs=1.4,bump=.8,bs=9,haze=True); box((0,20,-.5),(160,90,1),g,root); box((0,14,-.02),(2.4,44,.08),stone(),root)
    lm=[mat('can%d'%i,c,.9,var=.5,vs=2.6,bump=1,bs=5,haze=True) for i,c in enumerate(('#4f7f2a','#5f8f30','#3f6f28'))]
    for i in range(26):
        sx=r.choice((-1,1)); x=sx*r.uniform(3.2,15); y=r.uniform(6,34); h=r.uniform(1.6,2.4); cyl((x,y,0),.16,h,bark(),root,r2=.11,n=10)
        for j in range(5): sph((x+r.uniform(-.8,.8),y+r.uniform(-.6,.6),h+r.uniform(.2,1.3)),(r.uniform(.7,1.1),)*3,r.choice(lm),root,seg=12)
    fm=[mat('fl%d'%i,c,.7) for i,c in enumerate(('#c2272d','#e6b422','#e8e0d0','#b03a6a'))]
    for i in range(150): sx=r.choice((-1,1)); x=sx*r.uniform(1.35,3.2); y=r.uniform(1.5,30); h=r.uniform(.25,.42); cyl((x,y,0),.008,h,leafm(2),root,n=5); sph((x,y,h+.04),(.042,.042,.06),r.choice(fm),root,seg=8)
    if far: kiosk(root,(0,40,0),0) if 0 else mosque(root,(-9,95,-4),.9,4); [cypress(root,(x,y,0),h,i) for i,(x,y,h) in enumerate(((-11,44,9),(-7,48,11),(8,45,10),(12,50,12),(16,46,9),(-17,47,10)))]
def morning(sc,k=1.0,sun=3.4,fill=1.6): sunset(sc,k,sun,fill)
def desk(root):
    w=mat('desk','#5a3318',.5,var=.45,vs=2.2,bump=.3,bs=9,coat=.25); box((0,-.35,.86),(3.4,1.15,.08),w,root,bev=.01); box((0,-.35,.40),(3.2,.95,.8),mat('plk','#4a2a14',.7,var=.45,vs=3,bump=.5,bs=18),root)
def candle(root,loc,e=9):
    o=empty('c',root,loc); br=mat('brass','#b8862f',.3,.9); mesh('cb',*lathe([(.09,0),(.09,.012),(.03,.03),(.02,.08),(.05,.1),(.045,.108)],30),br,o); cyl((0,0,.1),.024,.2,mat('wax','#f0dfb8',.4,sub=.4),o,n=20); fl=sph((0,0,.345),(.011,.011,.036),glow('cf','#ffb040',22),o); L=light('POINT',(0,-.02,.36),e,'#ff9c4a',.012,o)
    def an(t): q=MN.noise(V((t*6,0,0))); L.data.energy=e*(1+.22*q); fl.rotation_euler=(.1*q,.1*q,0)
    return an
def paper(root,c,rot,wd,hd,lines=0,z=.903,name='kagit'):
    pa=mat(name,'#e6d3a6',.85,var=.1,vs=4); ink=mat('murek','#2a1a12',.9); vs=[];n=16;m=12; T=lambda x,y,h=0:V((c[0]+x*math.cos(rot)-y*math.sin(rot),c[1]+x*math.sin(rot)+y*math.cos(rot),z+h)); bow=lambda x,y:.014*max(0,abs(y/hd*2)-.72)**1.5*12+.004*math.sin(x*9)
    for j in range(m+1):
        for i in range(n+1): x=(i/n-.5)*wd; y=(j/m-.5)*hd; vs.append(T(x,y,.004+bow(x,y)))
    mesh('pp',vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)],pa,root).modifiers.new('s','SOLIDIFY').thickness=.002
    r=random.Random(int(wd*1000)); S=[]   # okunmayan, süs niteliğinde yazı izleri
    for q in range(lines):
        y=hd*(.30-.60*q/max(1,lines-1)) if lines>1 else 0; x=wd*.40; g=[]
        while x>-wd*.40:
            l=r.uniform(.03,.075); P=[T(x-l*f,y+r.uniform(-.008,.014),.0065+bow(x-l*f,y)) for f in(0,.3,.6,1)]; g.append((mesh('yz',*tube(P,[.0012,.0035,.002,.001],6,12),ink,root),x))
            if r.random()<.6: g.append((sph(T(x-l*.5,y+r.choice((-.022,.024)),.006+bow(x,y)),(.0032,.0032,.0012),ink,root,seg=8),x))
            x-=l+.014
        S.append(g)
    return T,S
def hokka(root,loc): mesh('hk',*lathe([(.06,0),(.075,.03),(.07,.08),(.04,.1),(.045,.115),(.035,.115),(.033,.06)],32),mat('hokka','#1f6f7c',.15,coat=.8),root).location=loc
# ---------------------------------------------------------------- 0 kanca: padişahın omzundan dala, karıncaya
def tree0(root,seed=5):
    mesh('gv',*tube([(1.55,1.15,-.2),(1.42,1.1,.7),(1.25,1.0,1.4),(1.3,1.1,2.6),(1.2,1.2,4)],[.34,.24,.2,.17,.14],24,40),bark(),root)
    P=[(1.3,1.02,1.5),(.75,.55,1.72),(.10,.18,1.70),(-.75,-.02,1.86)]; Q=branch(root,P,.075,.028,34,5,seed,avoid=lambda p,d:p.x<.9 and (d.y<.05 or d.z>.2) and p.x>-.45); r=random.Random(9); A=[]
    for i in range(5): z=2.2+.25*i; a=r.uniform(2.2,4.4); A+=branch(root,[(1.25,1.1,z),(1.25+.7*math.cos(a),1.1+.5*math.sin(a),z+.25),(1.25+1.5*math.cos(a),1.1+.9*math.sin(a),z+.3),(1.25+2.2*math.cos(a),1.1+1.3*math.sin(a),z+.1)],.06,.015,46,4,20+i,.16,.06)[2]
    return Q,A
def s0(sc,cam,D):
    morning(sc); root=empty('r'); garden(root); (Q,rad,B),A=tree0(root); su=Sultan(root,(-.42,-1.15,0),pi+.25); lamp(130,root,(-1.6,-2.6,3.2),1.4,to=(.1,.3,1.7)); N=9; an=[Ant(root,.062 if i==4 else r_,i==4) for i,r_ in enumerate((.055,.05,.058,.052,.062,.05,.056,.053,.05))]; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=2.8
    def up(t):
        stop=fr(t,2.2,2.6)
        for i,a in enumerate(an):
            u=.20+.075*i+.040*(t if i!=4 else min(t,2.2+.0)+.0*t); 
            if i<4: u=min(u,.20+.075*4+.04*2.2-.068*(4-i)) if t>2.2 else u
            p,d,n=on(Q,rad,u,(.0,-.62,1)); a.put(p,d,n); w=1 if (i>4 or t<2.2) else 0; a.walk(t,w,i*1.3,(-1.0*stop if i==4 else 0),(-.25*stop if i==4 else 0))
        sway(A+B,t); su.o.rotation_euler=(-.02+.05*fr(t,.3,2),0,pi+.25+.03*math.sin(t*1.2)); e=ease(t/D); h=an[4].o.location; cam.location=mixv((-.02,-3.6,2.05),h+V((-.20,-.52,.17)),e**1.15); aim(cam,mixv((.10,.2,1.62),h+V((.0,0,.012)),fr(t,0,D*.75))); cam.data.lens=lerp(30,42,e); cam.data.dof.focus_distance=(cam.location-h).length
    return up
# ---------------------------------------------------------------- 1 mum ışığında karıncanın dev gölgesi
def dark(sc,c=(.006,.008,.014)): w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*c,1)
def s1(sc,cam,D):
    dark(sc,(.012,.014,.022)); root=empty('r'); desk(root); wl=mat('duvar','#a88a60',.95,var=.2,vs=2,bump=.25,bs=14); box((0,.62,2),(8,.1,5),wl,root); a=Ant(root,.15,True); box((-.02,-.47,.955),(.92,.24,.11),mat('sandik','#7a4320',.45,var=.35,vs=4,bump=.2,bs=20,coat=.3),root,bev=.012); [box((x,-.47,.955),(.02,.25,.116),mat('trim','#d9a441',.38,.75,bump=.3,bs=90),root) for x in(-.40,.36)]; lamp(7,root,(-1.3,-2,1.9),.7,'#9db8ff',to=(0,0,1.2)); br=mat('brass','#b8862f',.3,.9); o=empty('kandil',root,(.235,-.80,.9)); mesh('kd',*lathe([(.05,0),(.055,.008),(.035,.014),(.052,.024),(.062,.040),(.056,.042),(.03,.026)],32),br,o); fl=sph((0,0,.066),(.010,.010,.030),glow('cf','#ffb040',22),o); L=light('POINT',(0,0,.070),17,'#ff9c4a',.006,o); fl.visible_shadow=False
    def up(t):
        u=t/D; q=MN.noise(V((t*6,0,0))); L.data.energy=17*(1+.16*q); L.location=(.004*q,0,.070+.004*math.sin(t*5)); fl.rotation_euler=(.1*q,.12*q,0); st=1-fr(t,D*.66,D*.78); x=lerp(.27,.175,min(u,.72)/.72); y=-.47; a.put(V((x,y,1.011)),(-1,.10,0),(0,0,1)); a.walk(t,st,0,.35*(1-st),-.40*(1-st)); cam.location=(lerp(-.30,-.20,u),lerp(-2.0,-2.45,u),lerp(1.10,1.24,u)); aim(cam,(lerp(.02,-.10,u),.1,lerp(1.24,1.42,u))); cam.data.lens=lerp(30,28,u)
    return up
# ---------------------------------------------------------------- 2 ağaçları saran karıncalar
def s2(sc,cam,D):
    morning(sc); root=empty('r'); garden(root); P=[(1.25,.5,.75),(.55,.12,1.25),(-.05,.0,1.62),(-.75,.15,2.05)]; Q,rad,B=branch(root,P,.10,.04,30,0,31,.15,avoid=lambda p,d:d.y<.15); P2=[(1.2,.7,1.0),(.6,.55,1.5),(.1,.45,1.75),(-.9,.5,1.9)]; Q2,r2,B2=branch(root,P2,.07,.03,44,6,32,.15,.07); pr=pear(root,(-.02,-.05,1.55),.092,1); pr.rotation_euler=(0,0,0); lamp(110,root,(-1.4,-2.4,2.8),1.4,to=(.1,.1,1.5)); N=22; r=random.Random(4); A=[Ant(root,r.uniform(.052,.07),i%5==0) for i in range(N)]; C=[Ant(root,.05,True) for i in range(5)]; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.2
    def up(t):
        for i,a in enumerate(A): lane=i%2; u=((i/N)+.045*t*(1 if lane else .8))%1; p,d,n=on(Q,rad,u if lane else 1-u,(-.35,-1,.35) if lane else (.35,-.75,.95)); a.put(p,d if lane else -d,n); a.walk(t,1,i*1.7)
        for i,c in enumerate(C):   # armudun üstünde
            z=-1.55+.35*math.sin(i*2.1+t*.5); th=-pi/2+(-1.0+.5*i)+.10*t*(-1)**i; R=.092*float(np.interp(z,[-2.45,-2.2,-1.75,-1.3,-.85,-.5],[0,.62,.82,.76,.5,.34])); n=V((math.cos(th),math.sin(th),.1)); c.put(V((-.02,-.05,1.55))+V((math.cos(th)*R,math.sin(th)*R,z*.092)),V((-math.sin(th)*(-1)**i,math.cos(th)*(-1)**i,.55)),n); c.walk(t,1,i*2.2)
        sway(B+B2,t); e=ease(t/D); cam.location=mixv((.62,-1.02,1.18),(-.18,-1.28,1.66),e); aim(cam,mixv((.38,.1,1.22),(-.05,.1,1.56),e)); cam.data.lens=lerp(33,30,e); cam.data.dof.focus_distance=(cam.location-V((.1,-.05,1.45))).length
    return up
# ---------------------------------------------------------------- 3 padişah (arkadan) şiirini yazar; karınca kâğıtta yürür
def room(root,win=True):
    wl=mat('wallr','#6b5238',.85,var=.3,vs=3,bump=.3); fw=mat('wood2','#7a4d27',.55,var=.3,vs=6); [box(p,s,wl,root) for p,s in(((-2.05,2.4,1.6),(2.5,.3,4.4)),((2.75,2.4,1.6),(2.5,.3,4.4)),((.35,2.36,.55),(2.7,.3,1.3)),((.35,2.4,3.6),(2.4,.3,1.2)))]; [box((x,2.20,2.1),(.09,.13,1.9),fw,root) for x in(-.82,.35,1.52)]; [box((.35,2.22,z),(2.4,.1,.08),fw,root) for z in(1.2,2.1,3.0)]
def tiles(root,x0=-3,x1=3,y=1.6,z0=.0,z1=2.3):
    W_=mat('cinib','#e6e2d4',.16,coat=.8,var=.08,vs=6); B_=mat('cinim','#1c4a8c',.16,coat=.8); T_=mat('cinit','#1b8289',.16,coat=.8); R_=mat('cinik','#b3322a',.16,coat=.8); N_=int((x1-x0)/.3); M_=int((z1-z0)/.3); box(((x0+x1)/2,y+.03,(z0+z1)/2),(x1-x0,.04,z1-z0),mat('derz','#9a9484',.9),root)
    for i in range(N_):
        for j in range(M_):
            cx,cz=x0+.15+.3*i,z0+.15+.3*j; box((cx,y,cz),(.294,.04,.294),W_,root,bev=.004); cyl((cx,y-.021,cz),.032,.008,R_,root,n=14,rot=(pi/2,0,0))
            for q in range(8): an=q*pi/4; sph((cx+.078*math.cos(an),y-.02,cz+.078*math.sin(an)),(.040 if q%2 else .046,.004,.017),B_ if q%2==0 else T_,root,seg=12,rot=(0,-an,0))
            for sx in(-1,1):
                for sz in(-1,1): sph((cx+sx*.128,y-.02,cz+sz*.128),(.034,.004,.013),B_,root,seg=10,rot=(0,-math.atan2(sz,sx),0))
def EL(k,kc):   # kaftan yenli yazan SAĞ el (yüz ve beden görünmez)
    mesh('el',*hand(None,V((.018,-.128,.118)),V((-.32,.85,-.42)),V((.45,.25,.85)),-1,.85),mats()['skin'],k); mesh('yen',*tube([(.033,-.168,.113),(.15,-.40,.16),(.38,-.80,.26),(.66,-1.3,.46)],[.062,.095,.14,.17],24,30,fold=.05),kc,k); mesh('kur',*tube([(.028,-.153,.109),(.045,-.188,.117)],[.072,.076],20,3),mat('fur','#2b1a10',.9,var=.5,vs=25,bump=1,bs=60),k)
def s3(sc,cam,D):
    dark(sc,(.02,.022,.03)); root=empty('r'); d=empty('d',root); d.location=(0,.5,0); desk(d); tiles(root,-3,3,1.75,0,3.3); T,S_=paper(d,(-.02,-.36),0,.95,.55,3); an=candle(d,(.78,-.05,.9),16); an2=candle(d,(-.82,-.02,.9),12); hokka(d,(.62,-.42,.9)); a=Ant(d,.075,True); k=empty('kal',d); kc=mat('skaf','#8e1420',.55,var=.2,vs=4,bump=.3,bs=50,sheen=.5); mats(); [mesh('el',*q_[:1][0],q_[1],k) if 0 else None for q_ in ()]; EL(k,kc); mesh('q',*tube([(0,0,0),(-.01,-.02,.04),(-.03,-.07,.15),(-.04,-.09,.20)],[.003,.010,.011,.011],10,12),mat('kamis','#a87436',.4,var=.3,vs=30),k); lamp(34,root,(1.7,-1.6,3.2),1.0,'#ffc48c',to=(0,.3,1)); allg=[(o,x) for g in S_ for o,x in g]; NN=len(allg)
    cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.6
    def up(t):
        an(t); an2(t+4); u=t/D; n1=len(S_[0]); n2=n1+len(S_[1]); P=lambda i:V(np.array([q.co[:] for q in allg[i][0].data.vertices[:4]]).mean(0)) if allg[i][0].location.length<1e-6 else allg[i][0].location.copy(); ta,tb=2.35,2.85
        i=n1+int((n2-1-n1)*min(1,(t+.12)/(ta+.12))) if t<tb else min(NN-1,n2+int(.62*(t-tb)*(n2-1-n1)/(ta+.12)))
        for j,(o,x) in enumerate(allg): o.hide_render=j>i
        z=fr(t,ta,tb); v=P(i) if t<=ta or t>=tb else P(n2-1).lerp(P(n2),z)+V((0,-.02,.075))*math.sin(pi*z); k.location=v+V((0,.004*math.sin(t*22),.004+.006*abs(math.sin(t*9)))); k.rotation_euler=(.05*math.sin(t*13),.06*math.sin(t*9),0)
        q=fr(t,.3,D*.85); st=1 if t<D*.85 else 0; a.put(T(lerp(.44,.16,q),lerp(.20,.12,q),.008),(-1,-.25,0),(0,0,1)); a.walk(t,st*.8,0,-.3*fr(t,D*.8,D),-.2*fr(t,D*.8,D));
        e=ease(u); cam.location=mixv((.30,-1.55,2.25),(.20,-.98,1.74),e); aim(cam,mixv((.02,.4,1.0),(-.02,.32,.93),e)); cam.data.lens=lerp(27,31,e); cam.data.dof.focus_distance=(cam.location-V((.12,.25,.92))).length
    return up
# ---------------------------------------------------------------- 4 Ebussuud Efendi cevabı yazar
def elder(root,loc=(0,.62,.02)):
    recol(kaf='#e9e2d0',sash='#2f5a3a',turb='#f6f1e4',hair='#e8e4da',skin='#c99a74',capm='#f6f1e4'); b=empty('st',root,(loc[0],loc[1],loc[2]+.86)); m=Man(b,1.22); [m.leg(sx,(sx*.14,.02,-.80),(sx*.3,-2,0),(sx*.25,-1,-.1),skirt=True) for sx in(-1,1)]
    t=m.M['turb']; bd=m.M['hair']; H=m.head.o   # ulema sarığı (biraz yüksek) + uzun ak sakal
    rn=random.Random(3); [torus((0,.012,.178+.030*i),.158-.010*i,.034,t,H,(rn.uniform(-.12,.12),rn.uniform(-.12,.12),0),48,10) for i in range(4)]; sph((0,.012,.262),(.140,.140,.070),t,H,seg=30)
    mesh('sk',*tube([(0,-.085,-.115),(0,-.125,-.16),(0,-.135,-.23),(0,-.115,-.31)],[.066,.074,.052,.008],20,24,flat=.6,fold=.05),bd,H); g=mat('kurk','#b7a888',.95,var=.4,vs=25,bump=1,bs=60); return b,m
def s4(sc,cam,D):
    sunset(sc,.8,2.6,.25); root=empty('r'); desk(root); room(root); b,m=elder(root,(0,.47,.02)); T,S_=paper(root,(-.01,-.34),-.06,.72,.46,2); an=candle(root,(.72,-.25,.9),9); hokka(root,(.45,-.50,.9)); a=Ant(root,.07,True); lamp(60,root,(-1.8,-2.4,2.9),1.0,'#ffd0a0',to=(0,.4,1.4)); lamp(16,root,(1.6,-1.9,2.0),.8,'#ffb070',to=(0,.4,1.5)); k=empty('kal',root); PD=V((-.22,.34,.90)).normalized(); mesh('q',*tube([(0,0,0),PD*.05,PD*.16,PD*.26],[.003,.009,.010,.010],10,12),mat('kamis','#a87436',.4,var=.3,vs=30),k); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=2.6; allg=[(o,x) for g in S_ for o,x in g]; NN=len(allg)
    def up(t):
        an(t); u=t/D; n0=len(S_[0]); f=(n0+(NN-1-n0)*min(1,(t+.1)/2.0)+.01)/NN; 
        for i,(o,x) in enumerate(allg): o.hide_render=i>f*NN
        lift=fr(t,1.9,2.5); i=min(NN-1,int(f*NN)); c=allg[i][0]; v=V(np.array([q.co[:] for q in c.data.vertices[:4]]).mean(0)) if c.location.length<1e-6 else c.location.copy(); tip=v+V((0,.004*math.sin(t*22),.004+.006*abs(math.sin(t*9))))+V((.03,.10,.13))*lift; k.location=tip; bend=lerp(.26,.16,lift); RI=Matrix.Rotation(-bend,3,'X'); m.t.rotation_euler=(bend,0,0); loc=lambda p:RI@(V(p)-b.location)
        d=V((.34,-.74,-.58)).normalized(); up_=V((-.25,-.55,.80)); up_=(up_-d*up_.dot(d)).normalized(); W=tip+PD*.060-d*.122+up_*.030; m.arm(-1,loc(W),RI@d,RI@up_,1.0,(-.9,.1,-.1)); m.arm(1,loc((.36,-.10,.955)),RI@V((-.25,-1,-.10)),RI@V((0,0,1)),.12,(.9,.1,-.1)); h=m.head; h.o.rotation_euler=(.30-.42*lift,0,-.10*(1-lift)); h.look(.05,.25*(1-lift)); h.face(.2+.45*lift,.15*(1-lift),.02+.06*lift); h.blink(.36-.12*lift+.6*bump_(t,2.0,.1)); a.put(V((lerp(-.47,-.31,u),-.44,.912)),(1,.15,0),(0,0,1)); a.walk(t,.8*(1-lift),0,.4*lift,-.35*lift); e=ease(u); cam.location=mixv((-.30,-1.70,1.30),(.0,-2.35,1.66),e); aim(cam,mixv((-.08,-.1,1.14),(0,.2,1.42),e)); cam.data.lens=lerp(31,30,u); cam.data.dof.focus_distance=lerp((cam.location-V((-.1,-.5,.92))).length,(cam.location-V((0,.45,1.75))).length,fr(t,1.2,2.2))
    return up
# ---------------------------------------------------------------- 5 terazi: kavuk ile karınca
def s5(sc,cam,D):
    HAZE.update(col=(.62,.36,.20),H=34.0); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes; L=nt.links; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0]); cr=N.new('ShaderNodeValToRGB'); q=cr.color_ramp.elements; q[0].position=.42; q[0].color=(.62,.33,.16,1); q[1].position=1; q[1].color=(.05,.08,.22,1); x=q.new(.56); x.color=(.85,.50,.24,1); x=q.new(.66); x.color=(.30,.22,.32,1); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[2].default_value=1; L.new(sp.outputs[2],mr.inputs[0]); L.new(mr.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.75
    root=empty('r'); go=mat('trz','#e0ab45',.22,.95,bump=.12,bs=60); dk=mat('ctrim','#d9a441',.35,.8,bump=.2,bs=40); r=random.Random(6); cm=mat('bulut','#d9bfa6',1,var=.08,vs=1,bump=.7,bs=2.0,sub=.25,haze=True); C=[]
    for i in range(80): a_=r.uniform(-1.1,1.1); d=r.uniform(3,22); x=math.sin(a_)*d; y=d*math.cos(a_)-1; o=sph((x,y,-1.0-r.uniform(0,.5)+.012*d),(r.uniform(.7,1.7),r.uniform(.7,1.4),r.uniform(.35,.65)),cm,root,seg=16); C.append((o,x,r.random()*6))
    for i in range(14): o=sph((r.uniform(-2.6,2.6),r.uniform(-1.3,.8),-.95),(r.uniform(.5,.9),r.uniform(.4,.7),r.uniform(.25,.42)),cm,root,seg=18); C.append((o,o.location.x,r.random()*6))
    mesh('dir',*lathe([(.55,-.8),(.5,-.65),(.18,-.55),(.08,-.4),(.07,0),(.11,.05),(.07,.10),(.055,1.0),(.09,1.05),(.055,1.1),(.045,2.0),(.09,2.05),(.05,2.12),(.02,2.3),(.001,2.42)],40),go,root); be=empty('kol',root,(0,-.02,2.08)); mesh('bk',*tube([(-.70,0,.05),(-.47,0,.10),(-.2,0,.03),(0,0,.07),(.2,0,.03),(.47,0,.10),(.70,0,.05)],[.022,.034,.04,.06,.04,.034,.022],14,60),go,be); [sph((sx*.70,0,.05),.045,go,be) for sx in(-1,1)]
    pans=[]
    for sx in(-1,1):
        p=empty('pan',root); p.scale=(.86,)*3; mesh('kf',*lathe([(.001,-.10),(.20,-.085),(.36,-.03),(.44,.03),(.445,.045),(.35,-.012),(.19,-.062),(.001,-.075)],56,cap=False),go,p); [mesh('zn',*tube([(.43*math.cos(a_),.43*math.sin(a_),.04),(.2*math.cos(a_),.2*math.sin(a_),.55),(0,0,1.05)],.007,6,12),dk,p) for a_ in(pi/2,pi/2+2.094,pi/2+4.189)]; pans.append((p,sx))
    kv=empty('kvk',pans[0][0],(0,0,-.03)); t=mat('turb','#efe6d2',.8); k_=mat('capm','#9c2018',.7); mesh('kv',*lathe([(.12,.0),(.14,.05),(.13,.3),(.11,.46),(.05,.52),(.001,.53)],36),k_,kv); rn=random.Random(8); [torus((0,0,.05+.27*(i/14)),.165+.055*math.sin(pi*((i/14)*.85+.15)),.036,t,kv,(rn.uniform(-.2,.2),rn.uniform(-.2,.2),rn.uniform(0,6)),56,12) for i in range(15)]; mesh('sg',*tube([(.06,-.22,.30),(.07,-.24,.52),(.10,-.22,.70),(.17,-.17,.84)],[.009,.034,.038,.004],10,20,flat=.3),mat('plume','#f4efe2',.8,bump=.6,bs=80),kv); sph((.06,-.235,.27),(.042,.024,.055),mat('ruby','#b00016',.1,coat=1),kv)
    a=Ant(pans[1][0],.46,True); a.put(V((.02,-.02,-.050)),(-.75,-1,0),(0,0,1)); s=light('SUN',(0,0,0),2.6,'#ffc98a',.05); aim(s,(.5,.75,-.75)); lamp(120,root,(-2.0,-3.4,2.8),1.5,'#fff0dc',to=(0,0,1)); du=Sparks(60,root,4,'#ffe6b0',2.5,'toz'); bk=light('AREA',(0,3.2,2.6),260,'#ffd08a',2.5,root); aim(bk,(0,0,1.2)); bk.visible_camera=False
    def up(t):
        k=fr(t,D*.30,D*.62); wob=.045*math.sin((t-D*.62)*4.2)*math.exp(-max(0,t-D*.62)*1.1)*(t>D*.62); th=lerp(-.20,.24,k)+wob+.012*math.sin(t*1.4)*(1-k); be.rotation_euler=(0,th,0)
        for p,sx in pans: p.location=V((0,-.02,2.08))+V((sx*.70*math.cos(th)+.05*math.sin(th),0,-sx*.70*math.sin(th)+.05))-V((0,0,.90)); p.rotation_euler=(0,.05*math.sin(t*1.7+sx)*(.3+.7*k*(1-k)*4),0)
        a.walk(t,.7*(1-fr(t,.4,.9)),0,.25*math.sin(t*.9),-.18); du.at(t,(0,-.3,.6),(0,0,1),.5,3.5,2.4,-.05,.006)
        for o,x,p in C: o.location.x=x+.05*math.sin(t*.5+p)
        e=ease(t/D); cam.location=mixv((1.0,-2.0,2.05),(.05,-5.4,2.6),fr(t,.5,D*.70)); aim(cam,mixv((.66,0,1.32),(0,0,1.42),fr(t,.5,D*.70))); cam.data.lens=lerp(30,32,e)
    return up
# ---------------------------------------------------------------- 6 padişah karıncanın önünde durur
def s6(sc,cam,D):
    morning(sc); root=empty('r'); garden(root); su=Sultan(root,(0,2.2,.02),pi); st=stone(); r=random.Random(3); lamp(60,root,(-1.2,-1.6,1.6),1,to=(0,.1,.1)); A=[Ant(root,.075 if i else .10,i==0) for i in range(8)]; lf=[leaf(a.o,(0,-.30,.62),(.2,1,.5),.95,i+3) for i,a in enumerate(A)]; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.5; [sph((r.uniform(-1.1,1.1),r.uniform(-.7,1.5),.02),(r.uniform(.012,.03),)*3,st,root,seg=8) for i in range(50)]
    def up(t):
        for i,a in enumerate(A): x=.14-.15*t+.16*i; y=-.10+.05*math.sin(i*2.0)+.04*math.sin(x*3); a.put(V((x,y,.022)),(-1,.08*math.cos(x*3),0),(0,0,1)); a.walk(t,1,i*1.6)
        w=ease(t/1.5); su.o.location=(0,lerp(1.9,1.35,0),.02); su.o.rotation_euler=(lerp(0,.16,fr(t,1.4,2.6)),.02*math.sin(t*1.3),pi+.0); e=ease(t/D); f=lerp(.30,.95,e); cam.location=(lerp(.10,-.05,e),lerp(-1.05,-1.55,e),lerp(.16,.24,e)); aim(cam,(0,.8,lerp(.50,.80,e))); cam.data.lens=lerp(24,22,e); cam.data.dof.focus_distance=lerp(1.0,1.9,fr(t,1.2,2.4))
    return up
# ---------------------------------------------------------------- 7 kapanış: karınca dalda, geri çekiliş (döngü)
def s7(sc,cam,D):
    morning(sc); root=empty('r'); garden(root); (Q,rad,B),A=tree0(root); su=Sultan(root,(-.42,-1.15,0),pi+.25); lamp(130,root,(-1.6,-2.6,3.2),1.4,to=(.1,.3,1.7)); an=[Ant(root,.062 if i==4 else .054,i==4) for i in range(9)]
    def up(t):
        go_=fr(t,.9,1.3); t2=max(0,t-1.1)
        for i,a in enumerate(an):
            u=(.588 if i==4 else .20+.075*i+.088)+.040*(t2 if i<=4 else t)-(.068*(4-i)-.075*(4-i) if i<4 else 0); p,d,n=on(Q,rad,u,(0,-.62,1)); a.put(p,d,n); a.walk(t,1 if (i>4 or t>1.1) else 0,i*1.3,(-1.0*(1-go_) if i==4 else 0),(-.25*(1-go_) if i==4 else 0))
        sway(A+B,t+5); su.o.rotation_euler=(.03,0,pi+.25+.03*math.sin(t*1.2)); e=ease(t/D); h=on(Q,rad,.588,(0,-.62,1))[0]; cam.location=mixv(h+V((-.20,-.52,.17)),(-.02,-3.6,2.05),e); aim(cam,mixv(h+V((0,0,.012)),(.10,.2,1.62),fr(t,D*.2,D))); cam.data.lens=lerp(42,30,e)
    return up
ALL=dict(s0=s0,s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6,s7=s7)
def go(name,D,times,scale,spp,out,step=None):
    sc,cam=start(spp,scale); up=ALL[name](sc,cam,D); im=sc.render.image_settings; im.file_format='PNG'; im.compression=15
    [setattr(m.cycles,'emission_sampling','NONE') for m in bpy.data.materials]
    if times: up(times[0][1]); bpy.context.view_layer.update()   # ısınma: ilk karede bayat duruş olmasın
    for i,t in times:
        fn=f'{out}{i:04d}.png'
        if os.path.exists(fn): continue
        a=time.time(); up(t); tp=out+'tmp%d.png'%os.getpid(); sc.render.filepath=tp; bpy.ops.render.render(write_still=True); os.rename(tp,fn); print('T',name,i,round(time.time()-a,1),flush=True)
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
