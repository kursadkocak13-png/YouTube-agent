import sys,time,os; from env import *; from actor import *; from lib3 import _M
Z=2.72   # oturma yüksekliği
def fr(t,a,b): return ease((t-a)/(b-a))
def stand(par):
    w=mat('timb','#6b4526',.7,var=.35,vs=3,bump=.5,bs=20); ir=mat('iron','#4a4743',.42,.85); rp=mat('rope','#a88654',.85,bump=.8,bs=120)
    for i in range(9): box((-.88+.22*i,0,.42),(.205,2.0,.07),w,par,(0,0,.006*((i*7)%3-1)),.008)
    for x in(-.85,.85):
        for y in(-.85,.85): box((x,y,.95),(.12,.12,1.9),w,par,bev=.01); torus((x,y,1.72),.09,.02,rp,par,n=20)
    for y in(-.85,.85): box((0,y,1.55),(1.9,.08,.1),w,par,(0,0,0),.01); box((0,y,.95),(2.05,.06,.09),w,par,(0,.6*(1 if y>0 else -1),0),.01)
    for x in(-.85,.85): box((x,0,1.55),(.08,1.9,.1),w,par,bev=.01)
def quay(root,T,crowd=True,far=True):
    st=stone(); paving(-70,70,-40,3,0,st); box((0,2.7,.12),(140,.6,.24),st,root)
    if far: kiosk(root,(-11,-31,0),pi); wall(root,-160,-18,-31,towers=(-60,-110)); wall(root,-4,160,-31,towers=(34,85)); palace(root)
    r=random.Random(3); C=[]
    if crowd:
        for i in range(34):
            x=r.uniform(-7,8); y=-5.2-abs(r.gauss(0,1.5))
            if abs(x+1.5)<1.45: continue
            C.append(person(root,(x,y,0),pi+r.uniform(-.35,.35)+x*.05,r.choice(['#3a5f3a','#7a3a22','#2d3f6b','#8a6a2a','#5a2a4a','#2f6a6a']),r.choice(['#efe6d2','#d8d0bd','#c9b48a']),r.uniform(.94,1.06),i))
    return C
def rider(root,z=Z):
    b=empty('b',root,(0,0,z)); R=Rocket(b); m=Man(b)
    def hold(sx): m.arm(sx,(sx*.135,-.30,.16),(-sx*.25,-.35,-.8),(0,-.85,.5),1.25)
    for sx in(-1,1): hold(sx); m.leg(sx,(sx*.33,-.36,-.66),(sx*1,-1.6,.2),(sx*.3,-1,-.2))
    W=Wings(m.t); W.set(0); return b,R,m,W,hold
def burst(par,c,col,t,t0,R=16,n=90,seed=1,store={}):
    key=(seed,)
    if key not in store:
        r=random.Random(seed); m=glow('fw%d'%seed,col,14); L=[]
        for i in range(n):
            d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*r.uniform(.75,1); L.append((sph((0,0,-99),.01,m,par,seg=8),d))
        store[key]=L
    u=(t-t0)/1.5
    for o,d in store[key]:
        if u<=0 or u>=1: o.location=(0,0,-99); continue
        k=1-(1-u)**3; p=V(c)+d*R*k+V((0,0,-5*u*u)); o.location=p; s=.17*(1-u)**.7; o.scale=(s,s,s*(1+5*(1-u)**2)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
def torches(root,L): return [torch(root,p) for p in L]
# ---------------------------------------------------------------- sahneler: her biri update(t) döndürür
def s0(sc,cam,D):
    world(sc); _,sa=sea(3,z=-1.2); root=empty('r'); quay(root,0,False,False); stand(root); b,R,m,W,hold=rider(root); T=torches(root,[(-2.6,1.2,0),(2.9,.6,0)])
    sp=Sparks(110,b); core=sph((0,0,0),.02,glow('core','#fff0c0',60),b,seg=24); fl=light('POINT',(0,0,0),14,'#ff9a45',.03,b); key=light('AREA',(2.2,-3.4,3.2),60,'#ffb57a',1.0,root); aim(key,(0,0,Z+.7)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=1.6
    def up(t):
        sa(t); [f(t) for f in T]; k=R.burn(.06+.62*min(1,t/D)); core.location=k; core.scale=(.013+.004*MN.noise(V((t*20,0,0))),)*3; fl.location=k+V((0,-.05,.05)); fl.data.energy=16*(1+.5*MN.noise(V((t*17,1,0)))); sp.at(t,k,(0,-.3,1),1.7,.42,1.15,3.2,.0021,4.5)
        q=fr(t,.75,2.5); w=b.location+k; P=mixv(w+V((.42,-1.25,.28)),V((.52,-2.15,Z+.62)),q); A=mixv(w+V((-.1,.1,.12)),V((.0,-.1,Z+.6)),q); cam.location=P+V((.12*t/D,.22*max(0,t-2.5)/2,0)); aim(cam,A,.05*(1-q)); cam.data.lens=lerp(26,32,q); cam.data.dof.focus_distance=(cam.location-mixv(w,V((0,-.12,Z+.75)),q)).length
        h=m.head; dn=1-fr(t,2.5,3.0); h.o.rotation_euler=(.33*dn-.05,0,-.13*dn+.12*(1-dn)); h.look(.1*(1-dn),.32*dn); h.face(.4+.6*(1-dn),.1,.25*(1-dn)); bl=max(0,1-abs(t-2.62)/.09); h.blink(.3+.65*bl-.12*(1-dn),0); m.t.rotation_euler=(.1*dn,.012*math.sin(t*3),0)
    return up
def s1(sc,cam,D):
    world(sc); _,sa=sea(3,z=-1.2); root=empty('r'); quay(root,0,False,False); stand(root); b,R,m,W,hold=rider(root); T=torches(root,[(-3.0,1.4,0),(3.1,1.2,0),(-5.5,1.8,0),(5.8,1.8,0)]); key=light('AREA',(-3,-4,2.6),260,'#ffbd86',1.6,root); aim(key,(0,0,2.6))
    sp=Sparks(30,b); core=sph((0,0,0),.02,glow('core','#fff0c0',60),b,seg=12)
    def up(t):
        u=t/D; sa(t+7); [f(t+3) for f in T]; k=R.burn(.7); core.location=(0,0,-99); sp.at(t,(0,0,-99)); R.burn(0)
        a=lerp(-.52,.38,ease(u*.9+.05)); r=lerp(4.9,4.3,u); cam.location=(r*math.sin(a),-r*math.cos(a),lerp(.55,.95,u)); aim(cam,(0,0,lerp(1.75,2.15,u))); cam.data.lens=23
        g=fr(t,.9,2.3); m.head.o.rotation_euler=(-.42*g+.02,0,.25*math.sin(u*2)*.6); m.head.look(0,-.28*g); m.head.face(.3+.7*g,0,.3*g); m.head.blink(.3-.18*g+.65*max(0,1-abs(t-.8)/.09)); m.t.rotation_euler=(-.07*g,0,0)
    return up
def s2(sc,cam,D):
    world(sc); _,sa=sea(3,z=-1.2); root=empty('r'); C=quay(root,0,True,False); stand(root); b,R,m,W,hold=rider(root); T=torches(root,[(-3.4,1.2,0),(3.4,1.2,0),(-4.6,-6.5,0),(3.6,-6.5,0),(-9,1.6,0),(9,1.6,0)])
    box((-1.5,-9.6,.35),(5,4,.7),stone(),root); box((-1.5,-9.6,.72),(4.2,3.4,.05),mat('halı','#7d1622',.9,var=.3,vs=5),root); [box((-1.5+q*1.95,-9.6,.73),(.12,3.3,.06),mat('gold','#d9a441',.35,.9),root) for q in(-1,1)]
    su=Sultan(root,(-1.5,-8.9,.74),pi); key=light('AREA',(-5,-12.5,4.6),230,'#ffb27a',1.4,root); aim(key,(-1.5,-8.9,2.1)); k4=light('AREA',(2.5,-5,5),220,'#ffbd86',1.5,root); aim(k4,(0,0,2.4))
    F=[((13,95,40),'#ffb040',.0,13,1),((-6,105,34),'#ff5a2c',1.0,12,2),((17,110,47),'#ffd070',2.0,15,3),((0,100,42),'#ff7a30',3.1,14,4),((14,100,36),'#ffc050',4.1,13,5)]
    def up(t):
        u=t/D; sa(t+15); [f(t+9) for f in T]; [burst(root,c,co,t+.35,t0,R_,seed=s) for c,co,t0,R_,s in F]
        cam.location=(lerp(-.1,-.75,u),lerp(-14.6,-13.4,u),lerp(3.3,3.55,u)); aim(cam,(lerp(-.95,-.62,u),0,lerp(3.25,3.1,u))); cam.data.lens=lerp(25,28,u)
        for i,c in enumerate(C): c.location.z=max(0,.07*math.sin(t*5+i*1.7)) if i%3==0 else 0
        su.o.rotation_euler.z=pi+.05*math.sin(t*1.1)
    return up
def s3(sc,cam,D):
    world(sc); _,sa=sea(3,z=-1.2); root=empty('r'); quay(root,0,False,False); stand(root); b,R,m,W,hold=rider(root); T=torches(root,[(-2.8,1.4,0),(2.8,1.4,0),(-6,1.8,0),(6.5,1.6,0)]); key=light('AREA',(2.6,-3.6,4.6),180,'#ffbd86',1.4,root); aim(key,(0,0,Z+.4)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=2.2
    def up(t):
        u=t/D; sa(t+25); [f(t+19) for f in T]; g=fr(t,1.5,2.5); n=fr(t,2.7,3.3)-fr(t,4.1,4.7)
        W0=V((-.135,-.30,.16)); W1=V((-.02,-.235,.37)); p=W0.lerp(W1,g)+V((-.06,-.12,.02))*math.sin(pi*g); m.arm(-1,p,V((.25,-.35,-.8)).lerp(V((1,.05,.22)),g),V((0,-.85,.5)).lerp(V((.1,-1,.1)),g),lerp(1.25,.18,g),(-.9,.1,-.35)); 
        q=ease(u); cam.location=mixv((-1.5,-3.6,Z+2.0),(-.42,-1.95,Z+.72),q); aim(cam,mixv((0,-.05,Z-.45),(0,-.05,Z+.56),q)); cam.data.lens=lerp(27,33,q); cam.data.dof.focus_distance=(cam.location-V((0,-.12,Z+.7))).length
        m.head.o.rotation_euler=(.05+.3*n,0,-.12); m.head.look(-.05,.12*n); m.head.blink(.3+.62*n); m.head.face(.35*(1-n),0,.18*max(0,math.sin(t*9))*(1 if t<2.6 else 0)); m.t.rotation_euler=(.13*n,0,0)
    return up
def s4(sc,cam,D):   # ateşleme
    world(sc); _,sa=sea(3,z=-1.2); root=empty('r'); quay(root,0,False,False); stand(root); b,R,m,W,hold=rider(root); T=torches(root,[(-3.6,1.4,0),(3.6,1.4,0)]); R.fo.hide_render=True
    F=[Flame(b,n,.1,1.5) for n in R.noz]+[Flame(b,(0,0,-R.H-.02),.2,2.3)]; P=Puffs(120,'#a39a90',root); L=light('POINT',(0,0,.8),900,'#ff9040',.25,root); sp=Sparks(150,root,5); key=light('AREA',(2.2,-4,1.2),190,'#ffbd86',1.4,b); aim(key,(0,0,.3))
    def up(t):
        sa(t+35); [f(t+29) for f in T]; g=max(0,t-.42); z=min(60,2.2*g**2*2.4+1.0*g**3); b.location=(0,0,Z+z); sh=.012*(1 if t>.12 else 0); b.location.x=sh*math.sin(t*90); k=min(1,max(0,t-.04)/.22); [f.at(t,k*(1+min(1,z/6))) for f in F]
        e=V((0,0,max(.4,Z+z-R.H-.9))); L.location=e+V((0,-.25,0)); L.data.energy=1500*k*(1+.4*MN.noise(V((t*19,0,0)))); sp.at(t,e+V((0,0,.3)),(0,0,-.6),5.5*k+.01,.6,1.5,6,.022)
        for i,o in enumerate(P.o):
            q=o['q']; b0=.08+ (i/120)*(D-.1); a=q[1]*2*pi; age=t-b0
            if age<=0: o.location=(0,0,-99); continue
            zb=max(0,2.2*max(0,b0-.42)**2*2.4+max(0,b0-.42)**3); hi=zb+.35
            if zb>1.4 and i%2: d=.18+.5*q[2]; o.location=(d*math.cos(a)*(1+age),d*math.sin(a)*(1+age),hi+Z-R.H-.6-.3*age); s=.2+.55*age**.6
            else: rr=(2.2+1.3*q[2])*(1-math.exp(-age*1.9)); o.location=(rr*math.cos(a),rr*math.sin(a),.12+.5*q[3]*age+.25*age); s=.16+.62*age**.6*(.7+.6*q[4])
            o.scale=(s,s,s)
        fo=fr(t,.5,D); j=.02*k*math.exp(-max(0,t-.6)*1.2); cam.location=(1.9+j*math.sin(t*83),-7.6+j*math.sin(t*71),.62+j*math.sin(t*97)); aim(cam,(0,0,lerp(2.1,2.3+z*.92,min(1,g*2.2)))); cam.data.lens=24
        m.head.o.rotation_euler=(-.25,0,0); m.head.face(1,0,.9); m.head.blink(.1); m.t.rotation_euler=(-.05,0,0)
    return up
def s5(sc,cam,D):   # yükseliş, altta şehir
    HAZE['H']=520; world(sc); _,sa=sea(3,z=-1.2,amp=1.6); root=empty('r'); quay(root,0,False,True); T=torches(root,[(-3.6,1.4,0),(3.6,1.4,0),(-9,1.6,0),(9,1.6,0),(-14,-12,0),(8,-13,0)]); b,R,m,W,hold=rider(root); R.fo.hide_render=True
    F=[Flame(b,n,.1,2.4) for n in R.noz]+[Flame(b,(0,0,-R.H-.02),.2,3.4)]; P=Puffs(90,'#8d8893',root); L=light('POINT',(0,0,-2.6),2600,'#ff9040',.4,b); sp=Sparks(130,root,6); k2=light('AREA',(-2.5,-4.5,3.2),420,'#ffc79a',2,b); aim(k2,(0,0,.3))
    def zt(t): return 36+26*t+3*t*t
    def up(t):
        sa(t+45); [f(t+39) for f in T]; z=zt(t); b.location=(.05*math.sin(t*60),14,z); b.rotation_euler=(.10,.05*math.sin(t*2),pi-.35+.25*t); [f.at(t,1.2) for f in F]; L.data.energy=2600*(1+.35*MN.noise(V((t*19,0,0)))); sp.at(t,(0,14,z-2.6),(0,0,-1),16,.8,.7,5,.05)
        for i,o in enumerate(P.o):
            age=(i+.5)/90*2.6; tb=t-age; q=o['q']; zz=zt(tb)-3.6; a=q[1]*2*pi; w=.12+.75*age**.8*(.4+q[2]); s=.28+1.05*age**.75
            o.location=(w*math.cos(a),14+w*math.sin(a),zz); o.scale=(s,s,s)
            if zz<2: o.location=(0,0,-99)
        u=t/D; c=V((5.2-1.4*u,14+10.6-1.4*u,z+4.6+1.2*u)); cam.location=c+V((.03*math.sin(t*47),0,.03*math.sin(t*59))); aim(cam,(0,14-.6,z-.7-.3*u),-.09); cam.data.lens=24
        m.head.o.rotation_euler=(-.3,0,0); m.head.face(1,0,.8); m.head.blink(.15)
    return up
def s6(sc,cam,D):   # barut biter, altta kara deniz
    HAZE['H']=900; HAZE['col']=(.02,.035,.085); world(sc); o,sa=sea(-600,z=0,amp=2.2); root=empty('r'); b,R,m,W,hold=rider(root,0); R.fo.hide_render=True; F=[Flame(b,n,.1,1.6) for n in R.noz]+[Flame(b,(0,0,-R.H-.02),.2,2.0)]; L=light('POINT',(0,0,-2.4),260,'#ff9040',.3,b); P=Puffs(46,'#8d8893',root); key=light('AREA',(-3,-3,4.5),230,'#a9c4ff',2,b); aim(key,(0,0,.4)); k2=light('AREA',(2,-3.5,1),60,'#ffcf9f',1.2,b); aim(k2,(0,0,.6)); sp=Sparks(40,b,7)
    # kıyı ışıkları çok aşağıda
    r=random.Random(9); g=glow('kiyi','#ffa040',9); [sph((r.uniform(-95,95),-78-r.random()*26,.6),r.uniform(.25,.5),g,root,seg=8) for _ in range(80)]; mesh('land',[(-300,-70+5*math.sin(0),.2),(300,-74,.2),(300,-700,.2),(-300,-700,.2)],[(0,3,2,1)],mat('landm','#0a0f14',.95,haze=True),root)
    def up(t):
        sa(t+55); z=92+3.2*t-1.9*t*t; b.location=(0,0,z); b.rotation_euler=(.10-.30*fr(t,1.2,D),.08*math.sin(t*1.7),.12*t); on=1-fr(t,.35,1.1); fl=on*(.55+.6*abs(math.sin(t*23))*(1 if math.sin(t*9)>-.4 else .1)); [f.at(t,max(.001,fl)) for f in F]; [setattr(f.o,'hide_render',on<.03) for f in F]; L.data.energy=420*fl; sp.at(t,(0,0,-2.3) if t<1.6 else (0,0,-999),(0,0,-1),2.2,.7,1,4,.016)
        for i,p in enumerate(P.o):
            q=p['q']; tb=i/46*1.9; age=t-tb+.5
            if age<=0 or tb>1.7: p.location=(0,0,-99); continue
            a=q[1]*6.28; w=(.35+.5*q[2])*(1+.6*age); p.location=(w*math.cos(a),w*math.sin(a),92+3.2*tb-1.9*tb*tb-2.4+.75*age); s=(.12+.30*age**.6)*max(0,1-age/3.4)*ease((-.45-(p.location.z-z))/1.3); p.scale=(s,s,s)
        u=ease(t/D); cam.location=(lerp(1.7,.9,u),lerp(-2.7,-2.1,u),z+lerp(2.3,2.0,u)); aim(cam,(lerp(0,.05,u),lerp(-.05,0,u),z+lerp(.1,.18,u)),.14*u); cam.data.lens=lerp(21,20,u)
        n=fr(t,1.1,1.7); h=m.head; h.o.rotation_euler=(-.25*(1-n)+.18*n,0,-.3*n+.35*math.sin(max(0,t-1.9)*2.4)*n); h.look(.1,.3*n); h.face(1,.15,.35+.5*n); h.blink(.12)
    return up
def s7(sc,cam,D):   # süzülüş
    HAZE['H']=900; HAZE['col']=(.02,.035,.085); world(sc,k=1.15); o,sa=sea(-600,z=0,amp=1.7); root=empty('r'); b=empty('b',root); m=Man(b); W=Wings(m.t); key=light('AREA',(2.5,1.0,-3.5),150,'#ffc79a',2.4,b); aim(key,(0,0,.4)); k3=light('AREA',(-2.5,-4,1.5),480,'#9fbcff',2,b); aim(k3,(0,0,.4)); key.visible_glossy=False; k3.visible_glossy=False; kf=light('AREA',(0,0,0),60,'#ffdcb8',1.6,root); kf.visible_glossy=False; drops=[Sparks(80,root,8+i,'#cfe2ff',.9,'drop') for i in(0,1)]
    def up(t):
        sa(t+65); u=t/D; op=fr(t,.05,.95); gl=fr(t,.2,1.0); z=lerp(20,1.15,ease(u)*.55+.45*u); y=lerp(26,-6,u); b.location=(1.2*math.sin(t*.9),y,z); pit=lerp(.55,1.22,gl)-.42*fr(t,D-1.1,D); b.rotation_euler=(pit,.16*math.sin(t*1.3+.4),0); W.set(op,.12*math.sin(t*4.2)-.02,.0)
        for sx in(-1,1): m.arm(sx,V((sx*.135,-.30,.16)).lerp(V((sx*.66,.05,.60)),op),(sx*1,0,.15),(0,-.4,1),.5,(sx*.4,.5,-.3)); m.leg(sx,V((sx*.33,-.36,-.66)).lerp(V((sx*.14,.10+.03*math.sin(t*5+sx),-.84)),gl),(sx*.4,-1.5,.1),V((sx*.1,-1,-.3)).lerp(V((0,-.25,-1)),gl),True)
        h=m.head; h.o.rotation_euler=(lerp(-.2,-.95,gl)+.4*fr(t,D-1.1,D),0,.12*math.sin(t*1.5)); h.look(0,-.15); h.face(1-.3*gl,0,.75*(1-gl)+.3); h.blink(.12)
        w=V((b.location.x,y+.75,.02)); [d.at(t,w+V((.17*(2*i-1),0,0)) if z<1.95 else (0,0,-99),(.5*(2*i-1),.9,.75),3.3,.6,1.0,8,.02) for i,d in enumerate(drops)]
        cam.location=(lerp(-2.7,1.4,u),y-lerp(4.6,4.9,u),z+lerp(-1.6,.15,ease(u))); aim(cam,(b.location.x*.8,y,z+lerp(.45,.28,u)),.12*math.sin(t)); cam.data.lens=lerp(22,24,u); kf.location=cam.location+V((1.5,.6,.9)); kf.data.energy=lerp(30,210,fr(t,D*.45,D*.85)); aim(kf,(b.location.x,y-.3,z+.5))
    return up
def s8(sc,cam,D):   # kese
    world(sc); _,sa=sea(3,z=-1.2); root=empty('r'); quay(root,0,False,False); T=torches(root,[(-2.1,1.5,0),(2.5,1.3,0),(5.5,1.8,0),(-6,1.8,0)]); b=empty('b',root,(0,0,.86)); m=Man(b); W=Wings(m.t); W.set(.03); key=light('AREA',(2.2,-3.2,2.9),105,'#ffbd86',1.3,root); aim(key,(0,0,1.3)); kp=light('AREA',(-.7,-2.2,1.9),22,'#ffd9b0',.7,root); aim(kp,(0,-.55,1.25)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=2.4
    for n in('kaf','salvar','turb','sash','hair','boot'): q=_M[n].node_tree.nodes['Principled BSDF']; q.inputs['Roughness'].default_value=.34; q.inputs['Coat Weight'].default_value=.3; q.inputs['Sheen Weight'].default_value=0
    for sx in(-1,1): m.leg(sx,(sx*.14,.02,-.83),(sx*.3,-2,0),(sx*.25,-1,-.1))
    mk=mesh('hem',*lathe([(.29,-.52),(.27,-.3),(.225,0),(.2,.1)],60,lambda a,z:(1+.05*max(0,-z)*2*math.sin(11*a),.8+.05*max(0,-z)*2*math.sin(11*a)),cap=False),m.M['kaf'],b); so=mk.modifiers.new('s','SOLIDIFY'); so.thickness=.012
    pu=empty('purse',root); vel=mat('vel','#a3121f',.62,bump=.18,bs=70); g=mat('gold','#d9a441',.35,.9); si=mat('silv','#eef0f2',.4,.45)
    mesh('pb',*lathe([(.012,-.095),(.06,-.09),(.088,-.045),(.082,.005),(.05,.045),(.026,.062),(.04,.085),(.056,.108),(.03,.1)],110,lambda a,z:1+.06*math.sin(11*a)*(1 if z>.0 else .35)),vel,pu); torus((0,0,.062),.031,.009,g,pu,n=28); [sph((.05*x,-.03,.02-.05*abs(x)),.012,g,pu,seg=10) for x in(-1,1)]
    # padişahın eli (yalnız kol girer)
    sl=empty('sl',root); K=mat('skaf','#8e1420',.55,var=.2,vs=4,bump=.3,bs=50,sheen=.5); fu=mat('fur','#2b1a10',.9,var=.5,vs=25,bump=1,bs=60); mesh('sv',*tube([(-.95,-.75,.25),(-.6,-.42,.13),(-.24,-.14,.075)],[.2,.17,.135],24,18,fold=.03),K,sl); mesh('sfu',*tube([(-.255,-.155,.078),(-.205,-.112,.07)],[.152,.152],24,4),fu,sl); mesh('sh',*hand(None,(-.115,-.045,.055),(.9,.35,-.25),(-.1,-.1,1),1,.62,m.M['skin'],1.2),m.M['skin'],sl)
    mesh('wr',*tube([(-.32,-.2,.09),(-.2,-.11,.07),(-.105,-.038,.055)],[.036,.034,.029],14,8),m.M['skin'],sl)
    ring=torus((-.02,-.01,.03),.02,.005,g,sl,(0,1.2,.4),20,8)
    coins=[(cyl((0,0,0),.017,.004,si,root,n=20),[random.Random(i).random() for _ in range(6)]) for i in range(16)]; dr=Sparks(14,root,9,'#9fc0e8',.45,'drop2')
    def up(t):
        u=t/D; sa(t+75); [f(t+69) for f in T]; g_=fr(t,.5,1.3); drop=1.72; q=max(0,t-drop); hz=1.19; fall=min(.17,.5*9.8*q*q*.8); sag=.03*math.exp(-max(0,q-.2)*5)*math.sin(max(0,q-.18)*22) if q>.18 else 0
        for sx in(-1,1): m.arm(sx,mixv((sx*.24,-.25,.02),(sx*.075,-.45,.255-sag),g_),mixv((0,-.4,-1),(-sx*.32,-1,.12),g_),mixv((sx,0,0),(sx*.12,0,-1),g_),lerp(.4,.35,g_),(sx*.9,.2,-.5))
        inn=ease(t/1.25); out=fr(t,2.3,3.2); sl.location=mixv((-.55,-.95,1.5),(-.0,-.555,1.40),inn)+V((-.7,-.5,.1))*out; ph=V((.02,-.57,1.375)); pu.location=(sl.location+V((.02,-.015,-.045))) if q<=0 else V((.02,-.57,1.355-fall-sag)); pu.rotation_euler=(0,.12*math.sin(t*3),.3)
        for c,k in coins:
            a=t-drop-.2-.25*k[0]
            if a<=0: c.location=(0,0,-99); continue
            vx,vy,vz=(k[1]-.5)*.7,-.25-.3*k[2],.9+.6*k[3]; c.location=(.02+vx*a,-.57+vy*a,1.27+vz*a-4.9*a*a); c.rotation_euler=(k[4]*20*a,k[5]*17*a,0)
        dr.at(t,(.0,-.16,1.2),(0,-.2,-1),.25,.6,.9,6,.0038)
        cam.location=mixv((.95,-2.35,1.78),(.45,-1.72,1.72),ease(u)); aim(cam,mixv((0,-.2,1.36),(0,-.2,1.43),u)); cam.data.lens=27; cam.data.dof.focus_distance=(cam.location-V((0,-.25,1.45))).length
        n=fr(t,.9,1.6)-.6*fr(t,2.5,3.1); h=m.head; h.o.rotation_euler=(.24*n,0,.10-.2*n*(1-fr(t,2.2,2.7))); h.look(0,.3*n); h.face(.5+.5*fr(t,1.8,2.2),0,.55*fr(t,1.8,2.2)); h.blink(.28+.6*max(0,1-abs(t-1.5)/.09)-.12*fr(t,1.8,2.2))
    return up
def s9(sc,cam,D):   # Evliya'nın kitabı
    world(sc,False,.55); root=empty('r'); w=mat('desk','#4e2c16',.5,var=.45,vs=2.2,bump=.3,bs=9,coat=.25); box((0,0,-.05),(6,4,.1),w,root)
    # oda: karanlık çini duvar
    wl=mat('wallr','#2b5563',.6,var=.35,vs=5,bump=.2); tl=mat('tile2','#1f7f95',.2,var=.4,vs=14,coat=.6); wx,wr=.12,.62
    n=24; vs=[];fs=[]; arch=[(wx-wr,.55)]+[(wx+wr*math.cos(pi-pi*i/n),1.75+.78*math.sin(pi*i/n)**.9) for i in range(n+1)]+[(wx+wr,.55)]
    N_=len(arch); outer=[]
    for x,z in arch: outer.append((-5 if x<wx-wr*.99 else 5 if x>wx+wr*.99 else x*6, .55 if z<.6 else 6))
    for (x,z) in arch: vs.append((x,2.0,z))
    for (x,z) in outer: vs.append((x,2.0,z))
    for i in range(N_-1): fs.append((i,i+1,N_+i+1,N_+i))
    wo=mesh('wall',vs,fs,wl,root,smooth=False); so=wo.modifiers.new('s','SOLIDIFY'); so.thickness=.35; so.offset=1; box((0,2.15,.25),(10,.35,.62),wl,root)
    mesh('fram',*tube([(x,1.97,z) for x,z in arch],.035,10),mat('gold','#d9a441',.35,.9),root); [box((wx-1.05-.2*(i%2),1.98,.7+.2*i),(.19,.03,.19),tl,root) for i in range(12)]; [box((wx+1.05+.2*(i%2),1.98,.7+.2*i),(.19,.03,.19),tl,root) for i in range(12)]
    mm=glow('moon2','#fff3d2',1.5); sph((.55,9,2.5),.42,mm,root,seg=40); l9=light('AREA',(1.4,3.6,3.2),130,'#9dbcff',1.2,root); aim(l9,(0,0,.1)); l8=light('POINT',(-1.6,1.0,1.2),7,'#ff9c4a',.2,root)
    for i in range(7): box((-1.75+.13*i,1.7,.18+.02*(i%3)),(.11,.3,.36+.04*(i%3)),mat('bk%d'%(i%3),('#6b1f1a','#1f4a3a','#6a4a1c')[i%3],.5,var=.2),root,(0,.02*(i%2),0),.01)
    pap=mat('pap','#e6d3a5',.85,var=.1,vs=5,bump=.12,bs=30); ink=mat('ink','#2a1a10',.8); g=mat('gold','#d9a441',.35,.9); lap=mat('lap','#1d3f8f',.5); red=mat('kirm','#a02318',.6); lea=mat('lea2','#5e1f14',.45,var=.2,vs=8,coat=.2)
    def pg(x,y): return .012+.13*(abs(x)/.62)**.45*(1-(abs(x)/.62)**1.6*.75)  # sayfa kavisi
    def sheet(sx,x0,x1,y0,y1,dz,m,nx=26,ny=2):
        vs=[V((sx*lerp(x0,x1,i/nx),lerp(y0,y1,j/ny),pg(lerp(x0,x1,i/nx),0)+dz)) for j in range(ny+1) for i in range(nx+1)]; fs=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; return mesh('pg',vs,fs if sx>0 else [f[::-1] for f in fs],m,root)
    box((0,0,.006),(1.36,.98,.014),lea,root,bev=.004)
    for sx in(-1,1):
        for k in range(7): sheet(sx,.004,.615-.003*k,-.445,.445,-.0055*k+.004,pap)
        for y0,y1,x0,x1,mt in((-.39,-.382,.07,.555,g),(.382,.39,.07,.555,g),(-.39,.39,.07,.077,g),(-.39,.39,.548,.555,g),(-.375,-.371,.085,.54,lap),(.371,.375,.085,.54,lap)): sheet(sx,x0,x1,y0,y1,.0058,mt)
        r=random.Random(4+sx)
        for i in range(13):   # satırlar: soyut mürekkep dalgaları (okunur yazı değil)
            y=.33-.052*i
            if sx<0 and i<3: continue
            x=.53
            while x>.1:
                l=r.uniform(.025,.075); n=7; P=[]
                for q in range(n): xx=max(.09,x-l*q/(n-1)); P.append(V((sx*xx if sx>0 else -(.625-xx),y+.009*math.sin(q*1.9+r.random()*3),0)))
                for p in P: p.z=pg(abs(p.x),0)+.0062
                mesh('ink',*tube(P,[.0012,.0034,.002,.0036,.0014],6,10),ink if r.random()>.08 else red,root); x-=l+r.uniform(.012,.024)
        if sx<0: sheet(sx,.1,.525,.2,.36,.0060,lap); sheet(sx,.115,.51,.215,.345,.0066,g); sheet(sx,.13,.495,.23,.33,.0072,lap)
    # mum, hokka, kamış kalem
    def candle(x,y,h):
        o=empty('c',root,(x,y,0)); br=mat('brass','#b8862f',.3,.9); mesh('cb',*lathe([(.13,0),(.13,.015),(.04,.04),(.025,.1),(.045,.14),(.03,.18),(.07,.2),(.06,.21)],36),br,o); cyl((0,0,.2),.032,h,mat('wax','#f0dfb8',.4,sub=.4),o,n=24); fl=[sph((0,0,.2+h+.05),(.013*k,.013*k,.045*k),glow('cf%d'%i,c,e),o,seg=14) for i,(k,c,e) in enumerate(((1,'#ff8a20',7),(.6,'#ffe2a0',30)))]; l=light('POINT',(0,0,.2+h+.06),9,'#ff9c4a',.025,o)
        def an(t):
            q=MN.noise(V((t*6+x*9,0,0))); l.data.energy=9*(1+.25*q)
            for f in fl: f.rotation_euler=(.12*q,.15*MN.noise(V((t*5,x*4,0))),0)
        return an
    C=[candle(-.86,.42,.34),candle(.95,.55,.24)]
    mesh('hk',*lathe([(.06,0),(.075,.03),(.07,.08),(.04,.1),(.045,.115),(.035,.115),(.033,.06)],32),mat('hokka','#1f6f7c',.15,coat=.8),root).location=(.82,-.05,0); mesh('kal',*tube([(.6,-.62,.012),(.82,-.36,.016),(.95,-.21,.02)],[.004,.011,.011],10,10),mat('kamis','#a87436',.4,var=.3,vs=30),root)
    mini=empty('mini',root,(0,.02,.3)); b,R,m,W,hold=rider(mini,0); R.fo.hide_render=True; mini.scale=(.125,)*3; F=[Flame(b,n,.1,1.7) for n in R.noz]+[Flame(b,(0,0,-R.H-.02),.2,2.4)]; L=light('POINT',(0,0,.1),2.2,'#ff9a50',.03,root); sp=Sparks(90,root,11); P=Puffs(54,'#b8aa98',root); key=light('AREA',(.8,-1.5,1.5),13,'#ffd2a0',.6,root); aim(key,(0,0,.4)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=5.6
    def up(t):
        u=t/D; [c(t) for c in C]; z=.36+.30*ease(u)+.02*math.sin(t*2.2); mini.location=(.02*math.sin(t*1.7),.02,z); mini.rotation_euler=(0,.06*math.sin(t*1.3),-.35+.5*u); [f.at(t,.95) for f in F]; e=V((mini.location.x,.02,z-.27)); L.location=e+V((0,-.05,0)); L.data.energy=2.2*(1+.35*MN.noise(V((t*17,0,0)))); sp.at(t,e,(0,0,-1),.55,.8,.8,.9,.0032)
        for i,o in enumerate(P.o):
            q=o['q']; age=((i/54*1.9+t)%1.9); a=q[1]*6.28+age*.4; f=age/1.9; r_=.015+.23*f**1.2*(.5+q[2]*.7); o.location=(e.x+r_*math.cos(a),.02+r_*.8*math.sin(a),lerp(e.z-.02,.17,min(1,f*1.7))+.05*q[3]*f); s=(.018+.062*f**.7)*min(1,(1-f)*3.2); o.scale=(s,s,s)
        a=lerp(.42,-.18,ease(u)); r_=lerp(2.05,1.45,ease(u)); cam.location=(r_*math.sin(a),-r_*math.cos(a),lerp(1.12,.80,u)); aim(cam,(0,.02,lerp(.30,.56,ease(u)))); cam.data.lens=30; cam.data.dof.focus_distance=(cam.location-V((0,0,z))).length
        m.head.o.rotation_euler=(-.1,0,-.2); m.head.face(.8,0,.4); m.head.blink(.2); m.t.rotation_euler=(-.05,0,0)
        if t>D-1.8: g=fr(t,D-1.8,D-1.3); wv=.12*math.sin((t-D)*11); m.arm(-1,V((-.135,-.30,.16)).lerp(V((-.52+wv,-.12,.92)),g),(wv,-.1,1),(0,1,0),.15,(-.9,.1,-.35))
    return up
ALL=dict(s0=s0,s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6,s7=s7,s8=s8,s9=s9)
def go(name,D,times,scale,spp,out,step=None):
    sc,cam=start(spp,scale); HAZE.update(col=(0.035,0.06,0.13),H=420.0); up=ALL[name](sc,cam,D)
    im=sc.render.image_settings; im.file_format='PNG'; im.compression=15
    for i,t in times:
        fn=f'{out}{i:04d}.png'
        if os.path.exists(fn): continue
        a=time.time(); up(t); tp=out+'tmp%d.png'%os.getpid(); sc.render.filepath=tp; bpy.ops.render.render(write_still=True); os.rename(tp,fn); print('T',name,i,round(time.time()-a,1),flush=True)
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
