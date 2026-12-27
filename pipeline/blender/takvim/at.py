# at.py — özgün 3B at (yüz -Y), binici, çamur ve kaftan kumaşı
from gshots import *; from mathutils.bvhtree import BVHTree
class Horse:
    H=1.52
    def __init__(s,par,loc=(0,0,0),rot=0,col='#5a3018',mane='#140d09',cloth='#7d1622',sock=False,key=''):
        s.o=o=empty('at',par,loc); o.rotation_euler.z=rot; s.b=b=empty('govde',o); c=s.c=mat('at'+col,col,.42,var=.22,vs=3.2,bump=.10,bs=90,sheen=.25,coat=.12); k=s.mk=mat('yele'+mane,mane,.5,var=.4,vs=30,bump=.7,bs=70); hf=mat('toynak','#1b1512',.35,coat=.3); s.hf=hf; go=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); lea=mat('lea','#5a1712',.45,var=.25,vs=9,bump=.3,coat=.15); s.lea=lea
        bake(sculpt([((0,.02,1.12),(.285,.60,.315)),((0,-.46,1.16),(.235,.27,.325)),((0,-.60,1.10),(.19,.17,.21)),((0,.50,1.20),(.275,.34,.30)),((0,.70,1.12),(.20,.20,.25)),((0,-.34,1.36),(.10,.30,.13)),((0,.05,1.34),(.15,.5,.10)),((0,.45,1.40),(.17,.27,.10)),
            ((-.15,-.46,.98),(.105,.17,.27)),((.15,-.46,.98),(.105,.17,.27)),((-.16,.60,.98),(.125,.21,.29)),((.16,.60,.98),(.125,.21,.29)),((0,-.62,1.33),(.135,.20,.22),(.6,0,0)),((0,.1,.92),(.2,.45,.17))],c,b,.013,9,'atg'))
        n=s.n=empty('boyun',b,(0,-.58,1.28))   # boyun + baş (yerel: kök boyun dibi)
        P=[V((0,.10,-.10)),V((0,-.10,.16)),V((0,-.25,.42)),V((0,-.33,.64))]; R=[(.185,.27),(.140,.225),(.108,.175),(.090,.130)]; pts=[]; CR=[]
        for i in range(30):
            f=i/29*3; j=min(2,int(f)); u=f-j; p=P[j].lerp(P[j+1],u); r=[lerp(R[j][q],R[j+1][q],u) for q in(0,1)]; pts.append((p,(r[0],r[1],.105),(.42,0,0))); CR.append(p+V((0,r[1]*.86,r[1]*.36)))
        h=s.h=empty('bas',n,(0,-.36,.70)); bake(sculpt(pts,c,n,.011,14,'boy'))
        D=lambda q,z:V((0,-math.cos(.98)*0-q*.60,-q*.80+z))   # baş ekseni: öne-aşağı
        hp=[((0,-.01,.0),(.088,.115,.115)),((0,-.05,-.055),(.090,.10,.12)),((0,-.125,-.14),(.066,.075,.10),(-.6,0,0)),((0,-.19,-.23),(.054,.064,.09),(-.6,0,0)),((0,-.245,-.315),(.052,.058,.062)),((0,-.262,-.355),(.047,.045,.040)),((-.058,.0,-.09),(.034,.075,.08)),((.058,.0,-.09),(.034,.075,.08)),((-.062,-.085,-.012),(.026,.034,.026)),((.062,-.085,-.012),(.026,.034,.026)),((-.034,-.285,-.315),(.020,.022,.026)),((.034,-.285,-.315),(.020,.022,.026)),((0,-.215,-.375),(.034,.045,.024))]
        bake(sculpt(hp,c,h,.0075,7,'bs')); s.ear=[]; bl=mat('atgoz','#0d0705',.06,coat=1)
        for sx in(-1,1):
            sph((sx*.076,-.086,-.018),(.015,.024,.020),bl,h,seg=16); sph((sx*.090,-.092,-.010),.0035,glow('spec','#ffffff',2.5),h,seg=8); sph((sx*.041,-.303,-.318),(.0075,.007,.013),mat('burun','#120a08',.6),h,seg=12,rot=(0,0,sx*.5)); mesh('kpk',*tube([(sx*.070,-.062,-.004),(sx*.086,-.086,.007),(sx*.074,-.112,-.005)],[.006,.009,.005],8,8),c,h)
            e=empty('kulak',h,(sx*.050,.018,.085)); mesh('kl',*tube([(0,0,0),(sx*.012,-.012,.05),(sx*.014,-.012,.10),(sx*.004,-.004,.155)],[.022,.034,.026,.003],12,12,flat=.5),c,e); mesh('ki',*tube([(sx*.002,-.012,.03),(sx*.013,-.028,.07),(sx*.010,-.018,.12)],[.012,.018,.003],8,8,flat=.4),k,e); s.ear.append((e,sx))
        if sock: mesh('ak',*tube([(0,-.125,.02),(0,-.180,-.12),(0,-.262,-.26),(0,-.300,-.315)],[.006,.020,.014,.012],10,14,flat=.3),mat('akis','#e9e2d6',.5),h)
        r=random.Random(3)   # yele, perçem, kuyruk
        for i in range(46):
            f=i/45; p=CR[min(29,int(3+26*f))]; L=r.uniform(.20,.32)*(1-.35*f); sx=1; mesh('yl',*tube([p+V((0,-.01,-.02)),p+V((sx*.05,.012,.008)),p+V((sx*(.120+.04*(1-f)),-.02+r.uniform(-.02,.03),-L*.5)),p+V((sx*(.128+.055*(1-f)),-.05+r.uniform(-.05,.05),-L))],[.012,.019,.017,.002],7,10,flat=.6),k,n)
        for i in range(9): mesh('pr',*tube([(r.uniform(-.02,.02),.02,.09),(r.uniform(-.03,.03),-.075,.10),(r.uniform(-.045,.045),-.135,.0),(r.uniform(-.05,.05),-.155,-.075)],[.010,.014,.010,.002],7,9,flat=.6),k,h)
        s.tl=empty('kuyruk',b,(0,.86,1.28))
        for i in range(34): a=r.uniform(-1,1); d=r.uniform(0,1); mesh('ky',*tube([(0,0,0),(a*.03,.09+.03*d,.0),(a*.075,.14+.06*d,-.25),(a*.085,.12+.08*d,-.55),(a*.05,.10+.09*d,-.72-.14*r.random())],[.016,.026,.026,.018,.002],7,14),k,s.tl)
        # takım: eyer örtüsü, dizgin, göğüslük
        cl=mat('ortu'+cloth,cloth,.8,var=.22,vs=6,bump=.4,bs=60,sheen=.4); G=[]
        for j in range(15):
            y=lerp(-.33,.50,j/14); ring=[]
            for q in range(25): a=lerp(-1.95,1.95,q/24); ring.append(V((.315*math.sin(a),y+.03*abs(a)*(j/14-.4),1.12+.345*math.cos(a)-(.10*max(0,abs(a)-1.3)))))
            G.append(ring)
        q=mesh('ortu',*rings(G,False,False),cl,b); so=q.modifiers.new('s','SOLIDIFY'); so.thickness=.012
        for L in([g[0] for g in G],[g[-1] for g in G],G[0],G[-1]): mesh('sr',*tube(L,.0125,8),go,b)
        for sx in(-1,1): [sph((sx*.318,-.2+.115*i,.985),(.012,.034,.034),go,b,seg=10) for i in range(6)]
        mesh('eyr',*tube([(0,-.27,1.52),(0,-.17,1.475),(0,.10,1.47),(0,.26,1.56)],[.10,.17,.19,.13],18,16,flat=.35,up=(0,0,1)),lea,b)
        mesh('gog',*tube([V((.30*math.sin(a),-.50-.265*math.cos(a),1.16-.09*math.cos(a))) for a in [lerp(-1.75,1.75,i/24) for i in range(25)]],.017,8),lea,b); [sph((.302*math.sin(a),-.505-.275*math.cos(a),1.145-.09*math.cos(a)),(.022,.022,.030),go,b,seg=10) for a in [lerp(-1.2,1.2,i/8) for i in range(9)]]
        for z,y,rx,ry in((.045,-.03,.094,.120),(-.215,-.165,.064,.080)): mesh('kay',*tube([V((rx*math.sin(a),y-ry*math.cos(a)*.86,z-ry*math.cos(a)*-.42)) for a in [2*pi*i/22 for i in range(23)]],.0075,8),lea,h)
        for sx in(-1,1): mesh('yan',*tube([(sx*.090,-.015,.03),(sx*.096,-.045,-.09),(sx*.066,-.155,-.215)],.0070,8,10),lea,h); sph((sx*.067,-.165,-.215),.013,go,h,seg=10)
        sph((0,-.118,.055),(.022,.012,.028),mat('ruby','#b00016',.1,coat=1),h,seg=14)
        for sx in(-1,1): mesh('uz',*tube([(sx*.13,-.18,-.17),(sx*.16,-.05,-.62),(sx*.17,.02,-.66)],.011,8,8),lea,b).location=(sx*.17,.05,1.42); torus((sx*.345,.06,.70),.062,.011,go,b,(0,pi/2,0),20,8)
        s.dyn={}; s.sock=sock; s.pose([(0,0)]*4)
    def _d(s,key,vf,m):
        if key not in s.dyn: s.dyn[key]=mesh(key,*vf,m,s.o)
        else: setmesh(s.dyn[key].data,*vf)
    def pose(s,F,bob=0,nod=0,yaw=0,ear=0,tail=0):
        """F: 4 ayak (ön sol, ön sağ, arka sol, arka sağ) için (ileri, kalkış)"""
        s.b.location.z=bob; s.n.rotation_euler=(nod,0,yaw); s.h.rotation_euler=(-nod*.4,0,yaw*.6); s.tl.rotation_euler=(.05,0,tail); [setattr(e,'rotation_euler',(-.1-.9*ear,0,sx*.12)) for e,sx in s.ear]
        for i,(fw,up) in enumerate(F):
            sx=(-1,1)[i%2]; fr_=i<2; top=V((sx*.155,-.45 if fr_ else .60,1.00+bob)); foot=V((sx*.150,(-.47 if fr_ else .66)-fw,.10+up)); 
            k=ik(top,foot+V((0,.0,.17)),.46 if fr_ else .44,.37 if fr_ else .40,(sx*.16,-4 if fr_ else 4,.6) if fr_ else (sx*.16,4,.8)); tilt=min(1,up*3.2); fet=foot+V((0,.035+.09*tilt,.055)); m=s.c
            can=k.lerp(fet,.5); s._d('bk%d'%i,tube([top+V((0,0,.10)),top,top.lerp(k,.55),k,can,fet,foot+V((0,0,.005))],[.10,.115,.082,.057,.037,.043,.040] if fr_ else [.12,.145,.098,.063,.041,.045,.041],14,26),m)
            d=V((0,-1,-.25+.0)).lerp(V((0,.25,-1)),tilt).normalized(); s._d('ty%d'%i,tube([foot+V((0,.006,.028)),foot+V((0,-.012,-.030))+V((0,.05*tilt,-.01*tilt)),foot+V((0,-.028,-.098))+V((0,.10*tilt,-.01*tilt))],[.047,.058,.068],16),s.hf)
            if s.sock: s._d('sk%d'%i,tube([can.lerp(fet,.45),fet,foot+V((0,0,.02))],[.044,.0475,.045],14),mat('akis','#e9e2d6',.5))
    def walk(s,t,sp=1.0,amp=.24,ph=0,**k):
        F=[]
        for i,o in enumerate((0,.5,.75,.25)): u=(t*sp+o+ph)%1; F.append((lerp(amp,-amp,u/.62),0) if u<.62 else (lerp(-amp,amp,ease((u-.62)/.38)),.17*math.sin(pi*(u-.62)/.38)))
        s.pose(F,.014*math.sin(4*pi*(t*sp+ph)),.05*math.sin(4*pi*(t*sp+ph)+.8)+k.pop('nod',0),tail=.12*math.sin(t*2.2+ph*6),**k)

MUD=lambda: mat('camur','#3a2212',.22,var=.35,vs=9,bump=.5,bs=40,coat=.7)
def blob(seed,n=72):   # düzensiz çamur lekesi (birim çap, +Z normal)
    r=random.Random(seed); a,b,c=[r.uniform(0,6.28) for _ in range(3)]; return lathe([(1,0),(.93,.10),(.70,.17),(.35,.20),(.001,.21)],n,lambda t,z:1+.09*math.sin(2*t+a)+.11*math.sin(3*t+b)+.09*math.sin(5*t+c)+.04*math.sin(8*t+a),cap=False)
def splat(par,p,nr,size,seed,m=None,flow=V((0,0,-1))):
    r=random.Random(seed); o=empty('leke',par,p); o.rotation_mode='QUATERNION'; o.rotation_quaternion=V(nr).to_track_quat('Z','Y'); m=m or MUD(); q=mesh('lk',*blob(seed),m,o); q.scale=(size,size,min(size,.05)*.9)
    for i in range(6): a=r.uniform(0,6.28); d=size*r.uniform(1.15,2.1); k=size*r.uniform(.10,.30); w=mesh('lk',*blob(seed*7+i,20),m,o); w.location=(d*math.cos(a),d*math.sin(a),0); w.scale=(k,k,min(k,.03)*.9)
    return o
def bvh(o): return BVHTree.FromPolygons([v.co[:] for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])
class MudHit:
    """su birikintisinden kaftana çamur: damlalar balistik uçar, değdiği yerde leke açılır"""
    def __init__(s,root,su,src,n=11,seed=4,x=(-.20,.22),z=(.72,1.36),big=.062):
        sk=[c for c in su.o.children if c.name.startswith('sk')][0]; T=bvh(sk); r=random.Random(seed); s.src=V(src); s.L=[]; m=MUD(); M=Matrix.Translation(su.o.location)@su.o.rotation_euler.to_matrix().to_4x4()
        for i in range(n):
            for _ in range(20):
                p=V((r.uniform(*x),2,r.uniform(*z))); h,nn,_i,_d=T.ray_cast(p,V((0,-1,0)))
                if h and all((h-q[4]).length>.10 for q in s.L): break
            o=splat(su.o,h+nn*.012,nn,big*(1 if i<3 else r.uniform(.35,.75)),seed+i*3,m); d=sph((0,0,0),.02,m,root,seg=12); s.L.append((o,d,M@h,r.uniform(0,.16),h,r.uniform(.40,.62),r.uniform(.011,.021)))
        s.free=[(sph((0,0,-9),.01,m,root,seg=10),[r.random() for _ in range(6)]) for _ in range(230)]; s.crown=mesh('tac',[(0,0,0)],[],m,root)
    def at(s,t,t0,slow=1.0):
        for o,d,W,dl,h,T,k in s.L:
            u=(t-t0-dl)*slow/T; f=lambda u:s.src.lerp(W,u)+V((0,-.10*math.sin(pi*u),.42*4*u*(1-u)*.5)); d.hide_render=not 0<u<1; o.hide_render=u<1; e=min(1,max(0,(u-1)*T/.10)); q=max(1e-3,e*(1.18-.18*min(1,max(0,(u-1.25))/.3))); o.scale=(q,q,max(.2,q)); [setattr(c,'hide_render',u<1) for c in o.children]
            if 0<u<1: p=f(u); v=f(min(1,u+.02))-p; d.location=p; d.scale=(k*.8,k*.8,k*(1.5+.8*(1-u))); d.rotation_mode='QUATERNION'; d.rotation_quaternion=v.to_track_quat('Z','Y')
        for o,q in s.free:
            d=(t-t0-.10*q[0])*slow; a=q[1]*2*pi; vr=.35+1.25*q[2]; vz=1.4+3.1*q[3]**1.3; p=s.src+V((math.cos(a)*(.08+vr*d),math.sin(a)*(.08+vr*d),vz*d-4.9*d*d))
            if d<0 or p.z<0: o.location=(0,0,-9); continue
            v=V((math.cos(a)*vr,math.sin(a)*vr,vz-9.8*d)); k=.006+.020*q[4]**3; o.location=p; o.scale=(k,k,k*(1.1+.28*v.length)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=v.to_track_quat('Z','Y')
        d=(t-t0)*slow
        if 0<d<.42:
            h=.13*math.sin(pi*d/.42); R0=.10+.50*d; setmesh(s.crown.data,*lathe([(R0*(1+.55*f),h*f) for f in (0,.2,.4,.6,.8,1)],110,lambda a,z:1+.05*math.sin(5*a)+.07*math.sin(9*a+2)*(z/max(h,.01)),cap=False)); 
            for v in s.crown.data.vertices:
                a=math.atan2(v.co.y,v.co.x)
                v.co.z*=1+(v.co.z/max(h,.01))**2*(.30*math.sin(9*a+1)+.14*math.sin(17*a))
            s.crown.location=s.src; s.crown.hide_render=False
        else: s.crown.hide_render=True
class Kaftan:
    """kumaş: düz desen koordinatı (X enine, Y aşağı 0..1.5) → F(X,Y) uzay konumu"""
    W=staticmethod(lambda y:float(np.interp(y,[0,.10,.35,.62,1.5],[.13,.25,.245,.235,.50]))); LEN=1.42
    def __init__(s,par,seed=2,blots=9,motif=True):
        s.par=par; k=s.k=mat('skaf','#8e1420',.55,var=.2,vs=4,bump=.3,bs=50,sheen=.5); s.g=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); s.f=mat('fur','#2b1a10',.9,var=.5,vs=25,bump=1,bs=60); nx,ny=34,46; s.P=[]
        A=[(s.W(s.LEN*j/ny)*(2*i/nx-1),s.LEN*j/ny) for j in range(ny+1) for i in range(nx+1)]; s.parts=[(A,nx,ny)]
        for sx in(-1,1): nx2,ny2=26,14; s.parts.append(([(sx*(.215+.60*i/nx2),.075+(.215+.05*i/nx2)*j/ny2+.05*(i/nx2)) for j in range(ny2+1) for i in range(nx2+1)],nx2,ny2))
        s.o=[]
        for A,a,b in s.parts: o=mesh('kumas',[(x,0,-y) for x,y in A],[(j*(a+1)+i,j*(a+1)+i+1,(j+1)*(a+1)+i+1,(j+1)*(a+1)+i) for j in range(b) for i in range(a)],k,par); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.012; so.offset=0; s.o.append(o)
        s.a=[]; r=random.Random(seed)   # çintemani üçlüleri + lekeler
        if motif:
            for j in range(8):
                for i in range(-3,4):
                    y=.17+.165*j; x=(i+.5*(j%2))*.15
                    if abs(x)<s.W(y)-.05: [s.a.append((sph((0,0,0),(.021,.021,.008),s.g,par,seg=36),x+.034*math.cos(q*2.094+pi/2),y-.034*math.sin(q*2.094+pi/2),1)) for q in range(3)]
            for sx in(-1,1):
                for i in range(3): [s.a.append((sph((0,0,0),(.018,.018,.008),s.g,par,seg=12),sx*(.35+.17*i)+.03*math.cos(q*2.094+pi/2),.20+.02*i-.03*math.sin(q*2.094+pi/2),1)) for q in range(3)]
        s.bl=[]; Q=[(-.03,.62,.075),(.12,.86,.058),(.19,.50,.045)]+[(r.uniform(-.2,.2),r.uniform(.35,1.25),r.uniform(.018,.040)) for _ in range(blots)]
        for i,(x,y,z) in enumerate(Q[:blots]): o=splat(par,(0,0,0),(0,0,1),z,seed+i*5); s.a.append((o,x,y,2)); s.bl.append(o)
        s.tr=[(mesh('sr',[(0,0,0)],[],s.g,par),[(s.W(s.LEN)*(2*i/30-1),s.LEN-.012) for i in range(31)],.013),(mesh('yk',[(0,0,0)],[],s.f,par),[(.14*math.sin(a),.012+.045*(1-math.cos(a))) for a in [lerp(-1.9,1.9,i/18) for i in range(19)]],.043)]+[(mesh('ks',[(0,0,0)],[],s.f,par),[(sx*.80,.125+.265*i/8) for i in range(9)],.032) for sx in(-1,1)]
    def at(s,F,side=1):
        """F(X,Y)->V ; side: dış yüzün normal yönü işareti"""
        for o,(A,a,b) in zip(s.o,s.parts): o.data.vertices.foreach_set('co',[c for x,y in A for c in F(x,y)]); o.data.update()
        h=.012
        for o,x,y,k in s.a:
            p=F(x,y); n=((F(x+h,y)-F(x-h,y)).cross(F(x,y+h)-F(x,y-h))).normalized()*side; o.location=p+n*(.0075 if k==1 else .013); o.rotation_mode='QUATERNION'; o.rotation_quaternion=n.to_track_quat('Z','Y')
        for o,L,r in s.tr: setmesh(o.data,*tube([F(x,y) for x,y in L],r,10))

def duzelt(su):   # padişah: boyun boşluğu kapanır, benekler kumaşa yatar
    cyl((0,-.01,1.50),.078,.20,mats()['skin'],su.o,n=20); cyl((0,-.005,1.44),.135,.12,mat('fur','#2b1a10',.9,var=.5,vs=25,bump=1,bs=60),su.o,r2=.108,n=24); cyl((0,-.005,1.53),.112,.075,mat('fur','#2b1a10'),su.o,r2=.095,n=24)
    for o in list(su.o.children):
        if o.name.split('.')[0]=='s' and abs(o.scale.x-.021)<1e-4: n=V((o.location.x,o.location.y*1.64,0)).normalized(); o.rotation_mode='QUATERNION'; o.rotation_quaternion=n.to_track_quat('Z','Y'); o.scale=(.024,.024,.008)
def stander(par,loc,rot=0,hem=True,hk=1.22):
    b=empty('st',par,(loc[0],loc[1],loc[2]+.86)); b.rotation_euler.z=rot; m=Man(b,hk)
    for sx in(-1,1): m.leg(sx,(sx*.14,.02,-.80),(sx*.3,-2,0),(sx*.25,-1,-.1),skirt=not hem)
    if hem: [setattr(o,'hide_render',True) for o in b.children_recursive if o.name.startswith('sal')]   # etek örtüyor; altından taşan şalvar siyah leke yapıyordu
    if hem: mk=mesh('hem',*lathe([(.33,-.74),(.29,-.4),(.225,0),(.2,.1)],60,lambda a,z:(1+.05*max(0,-z)*2*math.sin(11*a),.8+.05*max(0,-z)*2*math.sin(11*a)),cap=False),m.M['kaf'],b); so=mk.modifiers.new('s','SOLIDIFY'); so.thickness=.012
    return b,m

_FA=np.linspace(.25,.85,121); _PH=np.array([lerp(pi/2,.16,ease((a-.25)/.15)) for a in _FA]); _SX=np.concatenate([[0],np.cumsum(np.sin(_PH[:-1])*np.diff(_FA))]); _SZ=np.concatenate([[0],np.cumsum(np.cos(_PH[:-1])*np.diff(_FA))])
def sarkik(X,Y):   # asılı kaftan: düz desen → (x, derinlik, aşağı); yenler omuzdan aşağı döner
    a=abs(X); s_=1 if X>0 else -1
    if a<=.25 or Y>.42: return s_*a,0,Y
    ph=float(np.interp(a,_FA,_PH)); w=Y-.075; return s_*(.25+float(np.interp(a,_FA,_SX))-math.cos(ph)*w*.9),.035*min(1,(a-.25)*9),.075+float(np.interp(a,_FA,_SZ))+math.sin(ph)*w
