# shots.py — "Haliç'in timsahı" sahneleri
import sys,time,os; from croc import *
def fr(t,a,b): return ease((t-a)/(b-a))
def bump_(t,a,w): return max(0,1-abs(t-a)/w)
def stander(par,loc,rot=0,hem=True,hk=1.22):
    b=empty('st',par,(loc[0],loc[1],loc[2]+.86)); b.rotation_euler.z=rot; m=Man(b,hk)
    for sx in(-1,1): m.leg(sx,(sx*.14,.02,-.80),(sx*.3,-2,0),(sx*.25,-1,-.1),skirt=not hem)
    if hem: [setattr(o,'hide_render',True) for o in b.children_recursive if o.name.startswith('sal')]   # etek örtüyor; altından taşan şalvar siyah leke yapıyordu
    if hem: mk=mesh('hem',*lathe([(.33,-.74),(.29,-.4),(.225,0),(.2,.1)],60,lambda a,z:(1+.05*max(0,-z)*2*math.sin(11*a),.8+.05*max(0,-z)*2*math.sin(11*a)),cap=False),m.M['kaf'],b); so=mk.modifiers.new('s','SOLIDIFY'); so.thickness=.012
    return b,m
def dance(b,m,t,ph,base,k=1):
    b.location=V(base)+V((0,0,.86+.07*abs(math.sin(t*6.2+ph)))); b.rotation_euler=(.06*math.sin(t*6.2+ph),.10*math.sin(t*3.1+ph),.55*math.sin(t*3.1+ph)); 
    for sx in(-1,1): q=.5+.5*math.sin(t*6.2+ph+(sx>0)*1.6); m.arm(sx,V((sx*(.40+.1*q),-.16,.78+.22*q)),V((sx*.3*math.cos(t*6+ph),-.15,1)),V((0,1,.1)),.25,(sx*.9,.1,-.35))
    m.head.o.rotation_euler=(-.08,.12*math.sin(t*3.1+ph),.15*math.sin(t*3.1+ph+1)); m.head.face(.7,0,.5+.3*math.sin(t*6.2+ph)); m.head.blink(.22+.6*bump_((t+ph)%2.3,1.2,.08))
def lamp(e=60,par=None,loc=(0,0,0),size=1.5,col='#ffd9b8',to=(0,0,0)): l=light('AREA',loc,e,col,size,par); aim(l,to); l.visible_glossy=False; return l
def water_drips(par,seed=5,n=70): return Sparks(n,par,seed,'#ffe2c4',1.1,'drip')
FAR=lambda root: farshore(root)
# ---------------------------------------------------------------- 0 kanca: padişahın önünde sudan fırlar
def s0(sc,cam,D):
    sunset(sc); root=empty('r'); FAR(root); w=Water(root); w.ev=[(0,-1.6,.34,1.05,3.2),(0,-2.2,1.45,.6,3.0)]; c=Croc(root); pier(root,-12.6,1.1,carpet=(-1.1,-14.4)); su=Sultan(root,(-.92,-14.1,1.13),pi); sp=Spray(900,root,1); sp2=Spray(400,root,2,'spr'); dr=water_drips(root); lamp(900,root,(4,-12,5),2.5,to=(0,-3,1)); lamp(70,root,(1.6,-17.4,3.6),1,to=(-1.2,-14,2.3))
    K=[kayik(root,p,r,i) for i,(p,r) in enumerate((((-11,24,.05),1.2),((9.5,33,.05),-1.1),((13,60,.05),.9),((-17,66,.05),1.5)))]
    def up(t):
        b=max(0,t-.18); r=1-math.exp(-b*5.2); f=math.exp(-b*1.5); z=lerp(-1.75,.30,r)+.75*math.sin(min(b*2.6,pi))*f; pit=-.40*math.sin(min(b*2.4,pi))*(b>0)+.05*math.sin(t*1.7)*(b>1.2)
        c.o.location=(0,0,z); c.o.rotation_euler=(pit,.04*math.sin(t*1.9),0); j=.95*fr(t,.35,.8)*(1-.75*fr(t,1.35,1.6))+.72*fr(t,2.0,2.7); c.pose(t,j,.6); w.at(t,(0,z,.8*fr(t,.1,.6)))
        sp.at(t,.18,-1.8,8.2,3.6,1.3,.085); sp2.at(t,1.42,-2.6,5,3,1.2,.06); dr.at(t,c.o.location+V((0,-2.4,.9)),(0,-.1,-1),1.2,.7,1.3,8,.02)
        u=ease(t/D); cam.location=(lerp(.10,.24,u),lerp(-18.9,-17.0,u),lerp(2.8,2.7,u)); aim(cam,(lerp(-.36,-.22,u),-2.5,lerp(1.55,1.35,u)),.012*math.sin(t*41)*math.exp(-abs(t-.4)*3)); cam.data.lens=lerp(27,33,u); su.o.rotation_euler=(-.05*bump_(t,.7,.5),0,pi+.04*math.sin(t*1.3)); [setattr(k.location,'z',.05+.05*math.sin(t*1.5+i)) for i,k in enumerate(K)]
    return up
# ---------------------------------------------------------------- 1 yandan: gövde, göz, altın kuşak
def s1(sc,cam,D):
    sunset(sc,fill=1.9); root=empty('r'); fr_=empty('fr',root); fr_.rotation_euler.z=.80; FAR(fr_); w=Water(root); c=Croc(root); lamp(700,root,(7,-6,4),2.5,to=(0,-1,.8)); dr=water_drips(root)
    def up(t):
        u=t/D; c.o.location=(0,0,.28+.04*math.sin(t*2)); c.o.rotation_euler=(.02*math.sin(t*1.7),.03*math.sin(t*1.9),0); c.pose(t+4,.10+.10*math.sin(t*3),.6); w.at(t+4,(0,.28,.8)); dr.at(t,c.o.location+V((.9,-1.5,.2)),(0,0,-1),.3,.5,2.2,6,.014)
        cam.location=(lerp(7.4,6.0,u),lerp(-8.4,-7.2,u),lerp(2.3,1.9,u)); aim(cam,(lerp(.1,.3,u),lerp(-1.6,-.6,u),lerp(1.0,.95,u))); cam.data.lens=27
    return up
# ---------------------------------------------------------------- 2 karnı: fener ışığında kürekçiler
def s2(sc,cam,D):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.006,.008,.012,1); root=empty('r'); wd=mat('stave','#7d4b24',.6,var=.4,vs=5,bump=.5,bs=26); dk=mat('plk','#4a2a14',.7,var=.45,vs=3,bump=.5,bs=18); ir=mat('iron','#4a4743',.42,.85); go=mat('trim','#d9a441',.38,.75,bump=.3,bs=90)
    n=26
    for j in range(n):   # kaplama tahtaları
        a0=2*pi*j/n+.012; a1=2*pi*(j+1)/n-.012; R=[[V((1.62*math.cos(a),y,1.05+1.42*math.sin(a))) for a in(a0,(a0+a1)/2,a1)] for y in(-4,0,4,8)]; mesh('pl',*rings(R,False,False),dk if j%2 else wd,root,smooth=False)
    for i in range(12): y=-3.6+.95*i; mesh('rib',*tube([(1.55*math.cos(a),y,1.05+1.35*math.sin(a)) for a in [2*pi*k/40 for k in range(41)]],.065,8),wd,root)
    cyl((0,9,1.05),1.75,14,mat('dis','#1c0f07',.95),root,n=40,rot=(pi/2,0,0)) if 0 else mesh('dis',*rings([[V((1.75*math.cos(2*pi*k/40),y,1.05+1.55*math.sin(2*pi*k/40))) for k in range(40)] for y in(-4.2,9)],False),mat('dis','#1c0f07',.95),root); box((0,2,.02),(2.3,12,.08),dk,root); box((0,6.6,1.1),(3.2,.1,2.8),mat('cthr','#3a0d0a',.8),root)
    M_=[]
    for i,(x,y,k,s,tb,h,sk) in enumerate(((-.62,-.35,'#7a3a22','#1d6f86','#efe6d2','#20130c','#c98f68'),(.62,.25,'#2d3f6b','#b5371f','#d9c79c','#5b4a3c','#b87d58'),(-.62,1.75,'#3a5f3a','#b5371f','#efe6d2','#3a2416','#c98f68'),(.62,2.35,'#8a6a2a','#7a1f2a','#e6d6b0','#17100b','#a8704c'))):
        recol(kaf=k,sash=s,turb=tb,hair=h,skin=sk); b=empty('m',root,(x,y,.62)); m=Man(b); box((x,y+.02,.30),(.62,.36,.46),wd,root,bev=.02)
        for sx in(-1,1): m.leg(sx,(sx*.18,-.62,-.52),(sx*.4,-1.4,.6),(sx*.2,-1,-.1))
        o=empty('oar',root); sx=1 if x>0 else -1; mesh('oa',*tube([(-sx*.62,0,0),(sx*.35,0,.0),(sx*1.3,0,-.12)],.032,10,10),wd,o); torus((sx*1.55,y-.42,1.12),.12,.03,ir,root,(0,pi/2,0),24,8); M_.append((b,m,o,x,y,sx))
    ln=empty('lan',root,(0,-.75,2.25)); cyl((0,0,-.02),.012,.3,ir,ln,n=8); [cyl((0,0,z),.10,.03,go,ln,n=20) for z in(-.08,-.40)]; [cyl((.085*math.cos(a),.085*math.sin(a),-.39),.007,.32,go,ln,n=6) for a in [2*pi*i/6 for i in range(6)]]; cyl((0,0,-.37),.025,.12,mat('wax','#f0dfb8',.4),ln,n=14); fl=sph((0,0,-.21),(.018,.018,.05),glow('lf','#ffc060',34),ln); L=light('POINT',(0,0,-.2),95,'#ff9d50',.05,ln); lamp(38,root,(.3,-3.0,2.0),.8,'#ffc794',to=(0,.4,1.2)); L2=light('POINT',(0,3.6,2.1),45,'#ff8a3c',.1,root); dr=Sparks(26,root,4,'#a9cbe0',.7,'leak')
    def up(t):
        u=t/D; ln.rotation_euler=(.10*math.sin(t*1.9),.13*math.sin(t*1.5),0); q=MN.noise(V((t*7,0,0))); L.data.energy=95*(1+.22*q); L2.data.energy=45*(1+.2*q); dr.at(t,(.25,-.2,2.3),(0,0,-1),.2,.9,.9,5,.010)
        for i,(b,m,o,x,y,sx) in enumerate(M_):
            a=t*2.9+.12*i; f=math.sin(a); b.rotation_euler=(.10+.20*f,0,0); hx=V((x,y-.50-.14*f,1.10+.05*math.cos(a))); o.location=hx+V((sx*.05,0,0)); o.rotation_euler=(0,.05*math.cos(a),sx*.22*f)
            T=Matrix.Translation(b.location)@__import__('mathutils').Euler(b.rotation_euler).to_matrix().to_4x4(); I=T.inverted()
            for s_ in(-1,1): p=I@(hx+V((s_*.16-sx*.10,.09,.02))); m.arm(s_,p,V((0,-1,-.25)),V((0,-.2,1)),1.25,(s_*.9,.2,-.4))
            m.head.o.rotation_euler=(-.08-.12*f,0,(-.25*sx+.35*sx*fr(t,.9,1.5)) if i<2 else 0); m.head.look(.25*math.sin(t*1.1+i),-.1); m.head.face(.4+.5*fr(t,1,1.6),.25*(i%2),.15+.2*max(0,f)); m.head.blink(.28+.65*bump_((t+i*.7)%2.6,1.4,.09))
        cam.location=(lerp(.42,-.12,ease(u))+.02*math.sin(t*1.7),lerp(-3.35,-2.55,ease(u)),lerp(1.95,1.62,u)); aim(cam,(lerp(-.1,.05,u),.6,lerp(1.15,1.28,u)),.05*math.sin(t*1.3)); cam.data.lens=20
    return up
# ---------------------------------------------------------------- 3 şenlik: Haliç, kayıklar, bayraklar
def s3(sc,cam,D):
    sunset(sc,fill=1.6); root=empty('r'); FAR(root); w=Water(root,x=(-16,16),y=(-12,22),amp=.8); pier(root,-12.6,1.1,(-22,22)); r=random.Random(12); C=[]
    for i in range(30):
        x=r.uniform(-7.5,7.5); y=-13.3-abs(r.gauss(0,1.2)); C.append(person(root,(x,y,1.1),pi+r.uniform(-.35,.35),r.choice(['#3a5f3a','#7a3a22','#2d3f6b','#8a6a2a','#5a2a4a','#2f6a6a','#a3281b']),r.choice(['#efe6d2','#d8d0bd','#c9b48a']),r.uniform(.94,1.06),i))
    K=[kayik(root,p,q,i+3,col='') for i,(p,q) in enumerate((((-4.6,1,.05),1.15),((4.4,7,.05),-1.3),((-2.2,17,.05),1.4),((6.6,27,.05),1.0),((-9.5,34,.05),-1.2),((1.5,46,.05),1.3),((13,62,.05),1.4),((-15,70,.05),1.2)))]; P=[]
    po=mat('timb','#6b4526',.7,var=.35,vs=3)
    for x,y in((-5.2,-13.0),(5.2,-13.0)): cyl((x,y,1.1),.07,6.2,po,root,n=12); sph((x,y,7.35),.14,mat('gold','#d9a441',.35,.9),root)
    P+=pennants(root,(-5.2,-13,7.0),(5.2,-13,7.0),20,.55,1); P+=pennants(root,(-5.2,-13,6.1),(-13,-13,7.5),14,.4,2); P+=pennants(root,(5.2,-13,6.1),(13,-13,7.5),14,.4,3)
    c=Croc(root,False); c.o.location=(-9.5,13,.1)
    def up(t):
        u=t/D; w.at(t+9,None); c.o.rotation_euler=(0,0,-1.15); c.o.location=(-4.2+1.0*t,12.5-.35*t,.12+.04*math.sin(t*2)); c.pose(t+9,.35+.35*math.sin(t*2.6),.8)
        for i,k in enumerate(K): d=V((-math.sin(k.rotation_euler.z),math.cos(k.rotation_euler.z),0)); k.location=k.location*0+V(K0[i])-d*.55*t+V((0,0,.04*math.sin(t*1.6+i))); k.rotation_euler.y=.04*math.sin(t*1.4+i)
        for i,p in enumerate(C): p.location.z=1.1+max(0,.08*math.sin(t*5+i*1.7)) if i%3==0 else 1.1
        for i,p in enumerate(P): p.rotation_euler=(.35*math.sin(t*4+i*.7),0,0); 
        cam.location=(lerp(-1.5,1.3,ease(u)),lerp(-21.5,-19.2,u),lerp(4.9,4.2,u)); aim(cam,(lerp(-.7,.7,u),0,lerp(3.0,3.35,u))); cam.data.lens=lerp(23,25,u)
    K0=[tuple(k.location) for k in K]
    for p in P:   # dönüş eksenini üst kenara al
        v=np.array([x.co[:] for x in p.data.vertices]); q=(v[0]+v[1])/2; p.data.vertices.foreach_set('co',(v-q).ravel()); p.location=V(q)
    return up
# ---------------------------------------------------------------- 4 mimar ve modeli
def s4(sc,cam,D):
    sunset(sc,.8,2.6,.25); root=empty('r'); w=mat('desk','#5a3318',.5,var=.45,vs=2.2,bump=.3,bs=9,coat=.25); box((0,-.35,.86),(3.4,1.15,.08),w,root,bev=.01); box((0,-.35,.40),(3.2,.95,.8),mat('plk','#4a2a14',.7,var=.45,vs=3,bump=.5,bs=18),root)
    wl=mat('wallr','#6b5238',.85,var=.3,vs=3,bump=.3); [box(p,s,wl,root) for p,s in(((-2.05,2.4,1.6),(2.5,.3,4.4)),((2.75,2.4,1.6),(2.5,.3,4.4)),((.35,2.36,.55),(2.7,.3,1.3)),((.35,2.4,3.6),(2.4,.3,1.2)))]; fw=mat('wood2','#7a4d27',.55,var=.3,vs=6); [box((x,2.20,2.1),(.09,.13,1.9),fw,root) for x in(-.82,.35,1.52)]; [box((.35,2.22,z),(2.4,.1,.08),fw,root) for z in(1.2,2.1,3.0)]
    for i in range(7): box((-1.75+.13*i,2.18,1.9+.08*(i%3)),(.05,.05,1.3),fw,root,(0,.05*(i-3),0))   # duvarda ahşap cetveller
    recol(kaf='#5a1f3a',sash='#c9962e',turb='#f1ead8',hair='#a59a8c',skin='#c08a64',capm='#2f5a3a'); b,m=stander(root,(0,.62,.02),0,True,1.22); box((0,.62,.0),(1.6,1.2,.04),w,root)
    pa=mat('kagit','#e6d3a6',.85,var=.1,vs=4); ink=mat('murek','#2a1a12',.9); box((-.62,-.52,.903),(.86,.6,.004),pa,root,(0,0,.12)); T=lambda x,y:V((-.62+x*math.cos(.12)-y*math.sin(.12),-.52+x*math.sin(.12)+y*math.cos(.12),.908)); out=[(-.36,.02),(-.25,.05),(-.12,.045),(-.04,.09),(.08,.1),(.2,.07),(.36,.02)]; mesh('i1',*tube([T(*p) for p in out],.0028,5,30),ink,root); mesh('i2',*tube([T(x,-y*.9-.01) for x,y in out],.0028,5,30),ink,root); [mesh('i3',*tube([T(-.05+.06*i,-.08),T(-.05+.06*i,.085)],.0018,5),ink,root) for i in range(5)]; mesh('i4',*tube([T(-.38,-.2),T(.38,-.2)],.0018,5),ink,root)
    mesh('hk',*lathe([(.06,0),(.075,.03),(.07,.08),(.04,.1),(.045,.115),(.035,.115),(.033,.06)],32),mat('hokka','#1f6f7c',.15,coat=.8),root).location=(-1.12,-.25,.9); mesh('kal',*tube([(-.98,-.75,.915),(-.82,-.60,.92),(-.70,-.48,.925)],[.004,.010,.010],10,10),mat('kamis','#a87436',.4,var=.3,vs=30),root)
    mini=empty('mini',root,(.34,-.42,.975)); mini.scale=(.078,)*3; mini.rotation_euler.z=.55; c=Croc(mini,False,True,.6); c.ml.hide_render=True; [box((.34+q,-.42+.25*(q>0),.915),(.05,.16,.05),fw,root,(0,0,.55)) for q in(-.12,.10)]
    lamp(60,root,(1.8,-2.4,2.9),1.0,'#ffc48c',to=(0,.4,1.4)); lamp(16,root,(-1.6,-1.9,2.0),.8,'#ffb070',to=(0,.4,1.5)); o=empty('c',root,(1.12,-.18,.9)); br=mat('brass','#b8862f',.3,.9); mesh('cb',*lathe([(.09,0),(.09,.012),(.03,.03),(.02,.08),(.05,.1),(.045,.108)],30),br,o); cyl((0,0,.1),.024,.2,mat('wax','#f0dfb8',.4,sub=.4),o,n=20); fl=sph((0,0,.345),(.011,.011,.036),glow('cf','#ffb040',22),o); L=light('POINT',(0,-.02,.36),9,'#ff9c4a',.02,o); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=2.4
    def up(t):
        u=t/D; q=MN.noise(V((t*6,0,0))); L.data.energy=9*(1+.25*q); fl.rotation_euler=(.1*q,.1*q,0); a=.5-.5*math.cos(max(0,t-.7)*3.3); a*=fr(t,.6,.9); c.pose(t*.0,.12+.85*a,0,0); k=mini.matrix_basis; tip=mini.location+V((math.sin(.55)*.078*3.5,-math.cos(.55)*.078*3.5,.078*(.5+3.1*math.sin(.82*(.12+.85*a)))))
        loc=lambda p:V(p)-b.location; m.arm(1,loc(tip+V((.06,.135,.055))),V((-.35,-.85,-.30)),V((0,-.3,1)),.35,(.9,.1,-.3)); m.arm(-1,loc((-.40,-.10,.965)),V((-.15,-1,-.10)),V((0,0,1)),.12,(-.9,.1,-.2)); m.t.rotation_euler=(.10,0,0)
        n=fr(t,2.0,2.7); h=m.head; h.o.rotation_euler=(.34-.30*n,0,.30-.30*n); h.look(.15*(1-n),.25*(1-n)); h.face(.25+.6*n,.25*(1-n),.05); h.blink(.33-.1*n+.62*bump_(t,2.05,.1)); e=ease(u); cam.location=mixv((.72,-1.95,1.46),(.10,-2.45,1.72),e); aim(cam,mixv((.24,-.30,1.16),(.12,.1,1.36),e)); cam.data.lens=lerp(30,29,u); cam.data.dof.focus_distance=lerp((cam.location-V((.32,-.5,1.0))).length,(cam.location-V((0,.45,1.75))).length,fr(t,.9,2.0))
    return up
# ---------------------------------------------------------------- 5 çene şaklar, dalar
def s5(sc,cam,D):
    sunset(sc,fill=1.8); root=empty('r'); FAR(root); w=Water(root); c=Croc(root); t1,t2=.95,1.85; td=min(D-2.2,2.55); w.ev=[(0,-2.8,t1,.28,3),(0,-2.8,t2,.34,3),(0,-1.5,td+1.0,.62,2.4)]; lamp(900,root,(5,-10,4.5),2.5,to=(0,-2,1)); sp=[Spray(200,root,3+i) for i in(0,1)]; s3=Spray(420,root,6); bb=Spray(260,root,8)
    K=[kayik(root,p,r,i+20) for i,(p,r) in enumerate((((-8,26,.05),1.2),((8.5,38,.05),-1.1)))]
    def up(t):
        j=max(fr(t,.15,.65)*(1-ease((t-t1+.14)/.14)),fr(t,1.1,1.6)*(1-ease((t-t2+.14)/.14))); d=max(0,t-td); z=.30+.05*math.sin(t*2.1)-1.05*ease(d/1.0)-1.9*max(0,d-.55)**1.4; c.o.location=(0,.5*d,z); c.o.rotation_euler=(.13*ease(d/.9),.03*math.sin(t*2),0); c.pose(t+20,j,.7); w.at(t+20-20,(.5*d,z,.85*(1-fr(z,-1.2,-2.2)) if z>-1.2 else .85*max(0,1-(-1.2-z)/1.1)))
        sp[0].at(t,t1-.03,-3.2,2.6,1.2,.9,.05); sp[1].at(t,t2-.03,-3.2,3.0,1.2,.9,.055); s3.at(t,td+.75,-1,3.2,3.4,1.3,.06); bb.at(t,td+1.5,.5,1.4,3,1,.05)
        u=t/D; cam.location=(lerp(3.3,1.5,ease(u)),lerp(-10.6,-9.8,u),lerp(1.55,2.5,ease(u))); aim(cam,(0,-1.4,lerp(1.15,.75,u)),.012*math.sin(t*50)*(math.exp(-abs(t-t1)*9)+math.exp(-abs(t-t2)*9))); cam.data.lens=lerp(27,29,u); [setattr(k.location,'z',.05+.05*math.sin(t*1.5+i)) for i,k in enumerate(K)]
    return up
# ---------------------------------------------------------------- 6 su altı: dipte bekler
def s6(sc,cam,D):
    HAZE.update(col=(.010,.085,.095),H=11.0); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.085,.095,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.0; root=empty('r'); c=Croc(root,True,True,9); c.o.location=(0,0,1.15); L=c.ml; L.data.energy=70
    r=random.Random(3); vs=[];n=90
    for j in range(n+1):
        for i in range(n+1): x=-22+44*i/n; y=-14+44*j/n; vs.append((x,y,.35*MN.noise(V((x*.25,y*.25,0)))+.10*MN.noise(V((x*1.1,y*1.1,3)))))
    mesh('dip',vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],mat('kum','#8d8a5c',.9,var=.35,vs=1.2,bump=.5,bs=5,haze=True),root); rk=mat('tas','#4d5a4a',.9,var=.4,vs=2,bump=.6,bs=7,haze=True); wd=mat('yosun','#2f6b3a',.7,var=.4,vs=5,haze=True,sub=.1); W_=[]
    for i in range(26): x=r.choice((-1,1))*r.uniform(2.3,9); y=r.uniform(-6,12); s=r.uniform(.2,.8); sph((x,y,0),(s,s*r.uniform(.7,1.2),s*.6),rk,root,seg=12,rot=(r.random(),r.random(),r.random()*6))
    for i in range(90): x=r.choice((-1,1))*r.uniform(1.9,8); y=r.uniform(-7,10); h=r.uniform(.5,1.7); o=mesh('ys',*tube([(0,0,0),(.05,.02,h*.4),(-.04,.03,h*.7),(.05,0,h)],[.035,.05,.04,.005],10,6,flat=.3),wd,root); o.location=(x,y,0); W_.append((o,r.random()*6))
    s=light('SUN',(0,0,0),2.6,'#8fe0d8',.1); aim(s,(-.25,.35,-1)); m=bpy.data.materials.new('isin'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o_=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.35,.95,.85,1); e.inputs[1].default_value=.55; tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); K.new(tc.outputs['Object'],sp.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=11; mr.inputs[3].default_value=0; mr.inputs[4].default_value=.17; K.new(sp.outputs[2],mr.inputs[0]); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=N.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; K.new(lw.outputs['Facing'],iv.inputs[1]); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2; K.new(iv.outputs[0],pw.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; K.new(pw.outputs[0],mu.inputs[0]); K.new(mr.outputs[0],mu.inputs[1]); K.new(mu.outputs[0],mx.inputs[0]); K.new(tr.outputs[0],mx.inputs[1]); K.new(e.outputs[0],mx.inputs[2]); K.new(mx.outputs[0],o_.inputs[0]); m.cycles.emission_sampling='NONE'
    SH=[]
    for i in range(6): q=mesh('sh',*lathe([(1.0+.3*(i%3),0),(.55,17)],20,cap=False),m,root); q.location=(-5+2.1*i,3+1.7*(i%3),-.5); q.rotation_euler=(.12,.22,0); q.visible_shadow=False; SH.append(q)
    bm=mat('kabar','#dff7f2',.08,emit='#9fe8de',es=.55); B=[(sph((0,0,-9),.02,bm,root,seg=12),[r.random() for _ in range(6)]) for _ in range(90)]
    lamp(330,root,(2.6,-7.5,4.6),2,'#a8efe4',to=(0,-2,1.3))
    def up(t):
        u=t/D; c.o.rotation_euler=(.02,.02*math.sin(t*.8),0); c.pose(t*.5,.14+.05*math.sin(t*1.3),.35,.25); L.data.energy=70*(1+.25*MN.noise(V((t*6,0,0))))
        for o,p in W_: o.rotation_euler=(.18*math.sin(t*1.1+p),.22*math.sin(t*.9+p*2),p)
        for i,q in enumerate(SH): q.rotation_euler=(.12,.22+.03*math.sin(t*.6+i),0); q.scale.x=1+.2*math.sin(t*.8+i*2)
        for i,(o,q) in enumerate(B):
            k=((t*.42+q[0])%1); sx=-1 if q[1]<.5 else 1; src=V((sx*.27,-4.2,1.65)) if q[2]<.45 else V((sx*1.05,-1.2-2.2*q[3],1.2)); z=7*k; o.location=src+V((.22*math.sin(t*5+q[4]*6+z*2)*min(1,z),.12*math.sin(t*4+q[5]*6)-.2*z,z)); s_=(.018+.055*q[5]**2)*(1+.6*k); o.scale=(s_*1.1,s_*1.1,s_)
        e=ease(u); cam.location=(lerp(3.6,2.1,e),lerp(-8.6,-7.9,e),lerp(1.0,1.75,e)); aim(cam,(lerp(.2,0,e),-1.6,lerp(2.2,1.95,e)),.03*math.sin(t*.9)); cam.data.lens=lerp(23,25,u)
    return up
# ---------------------------------------------------------------- 7 sular yarılır, ağzından dansçılar çıkar
def dancers(c,n=2):
    C=(dict(kaf='#c2371f',sash='#e2b13c',turb='#f4ecd8',hair='#20130c',salvar='#c2371f',capm='#1d6f86'),dict(kaf='#1f7f95',sash='#c2371f',turb='#f0d9a0',hair='#3a2416',salvar='#1f7f95',capm='#9c2018',skin='#b87d58'),dict(kaf='#d08a1e',sash='#5a1f3a',turb='#f4ecd8',hair='#17100b',salvar='#d08a1e',capm='#2f6b34'),dict(kaf='#6a2a6a',sash='#e2b13c',turb='#efe6d2',hair='#5b4a3c',salvar='#6a2a6a',capm='#9c2018',skin='#a8704c')); L=[]
    for i in range(n): recol(**C[i]); L.append(stander(c,(0,0,-99),0,True))
    return L
def s7(sc,cam,D):
    sunset(sc,fill=1.8); root=empty('r'); FAR(root); w=Water(root); w.ev=[(0,-1.6,.30,1.1,3.2),(0,-2.2,1.35,.6,3.0)]; c=Croc(root); A=dancers(c.lo,2); sp=Spray(900,root,11); sp2=Spray(360,root,12,'spr'); dr=water_drips(root); lamp(1100,root,(4.5,-11,5),2.5,to=(0,-3,1.4)); lamp(260,root,(-2,-9,3.2),1.4,to=(0,-2.5,1.4)); c.ml.data.energy=120
    K=[kayik(root,p,r,i+30) for i,(p,r) in enumerate((((-9,25,.05),1.2),((9,34,.05),-1.1)))]
    def up(t):
        b=max(0,t-.12); r=1-math.exp(-b*5.2); f=math.exp(-b*1.5); z=lerp(-1.9,.62,r)+.8*math.sin(min(b*2.6,pi))*f; pit=-.34*math.sin(min(b*2.4,pi))*(b>0)+.03*math.sin(t*1.7)*(b>1.2); c.o.location=(0,0,z); c.o.rotation_euler=(pit,.03*math.sin(t*1.9),0); j=.35*bump_(t,.7,.5)+1.0*fr(t,1.15,1.75); c.pose(t+40,min(1.12,j*1.12),.6,1,.18*(1-fr(t,1.0,1.5))); w.at(t,(0,z,.8*fr(t,.1,.6)))
        sp.at(t,.12,-1.8,8.2,3.6,1.3,.085); sp2.at(t,1.32,-2.6,4.5,3,1.2,.06); dr.at(t,c.o.location+V((0,-2.4,.9)),(0,-.1,-1),1.2,.7,1.3,8,.02)
        for i,(q,m) in enumerate(A):
            g=ease((t-1.45-.45*i)/1.05); y=lerp(.55,-3.05+1.35*i,g); 
            if t<1.4: q.location=(0,0,-99)
            else: dance(q,m,t,i*1.9,(.30*(-1)**i,y,-.12))
        u=t/D; e=ease(u); cam.location=(lerp(2.3,1.0,e),lerp(-13.2,-9.3,e),lerp(1.5,2.35,e)); aim(cam,(0,-2.2,lerp(1.45,1.35,e)),.02*math.sin(t*43)*math.exp(-abs(t-.35)*3)); cam.data.lens=lerp(27,29,u); [setattr(k.location,'z',.05+.05*math.sin(t*1.5+i)) for i,k in enumerate(K)]
    return up
# ---------------------------------------------------------------- 8 kapanış: dans, sonra çene kapanır, su durulur (döngü)
def s8(sc,cam,D):
    sunset(sc,fill=1.8); root=empty('r'); FAR(root); w=Water(root); c=Croc(root); A=dancers(c.lo,2); B=dancers(c.o,4)[2:]; lamp(1100,root,(5.5,-10,5.5),2.5,to=(0,-2,1.4)); lamp(300,root,(-3.5,-8.5,3.2),1.6,to=(0,-2,1.4)); c.ml.data.energy=120; pier(root,-12.6,1.1,carpet=(-1.1,-14.4)); su=Sultan(root,(-.92,-14.1,1.13),pi); lamp(70,root,(1.6,-17.4,3.6),1,to=(-1.2,-14,2.3))
    K=[kayik(root,p,r,i+40) for i,(p,r) in enumerate((((-7.5,13,.05),1.0),((7.2,17,.05),-1.1),((-10,34,.05),1.2),((9.5,44,.05),-1.2)))]
    def up(t):
        z=.62+.05*math.sin(t*2); c.o.location=(0,0,z); c.o.rotation_euler=(.02*math.sin(t*1.7),.03*math.sin(t*1.5),.05*math.sin(t*.7)); c.pose(t+60,1.12,.7,1,0); w.at(t+60,(0,z,.8)); [dance(q,m,t+3,i*1.9,(.30*(-1)**i,-3.05+1.35*i,-.12)) for i,(q,m) in enumerate(A)]; [dance(q,m,t+3,1+i*2.3,(.0,1.7+1.7*i,.92)) for i,(q,m) in enumerate(B)]
        e=ease(t/D); cam.location=(lerp(1.7,.10,e),lerp(-10.0,-18.9,e),lerp(1.95,2.8,e)); aim(cam,(lerp(.15,-.36,e),-2.4,lerp(1.5,1.55,e))); cam.data.lens=lerp(29,27,e); su.o.rotation_euler.z=pi+.05*math.sin(t*1.1); [setattr(k.location,'z',.05+.05*math.sin(t*1.5+i)) for i,k in enumerate(K)]
    return up
ALL=dict(s0=s0,s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6,s7=s7,s8=s8)
def go(name,D,times,scale,spp,out,step=None):
    sc,cam=start(spp,scale); up=ALL[name](sc,cam,D); im=sc.render.image_settings; im.file_format='PNG'; im.compression=15
    [setattr(m.cycles,'emission_sampling','NONE') for m in bpy.data.materials]
    for i,t in times:
        fn=f'{out}{i:04d}.png'
        if os.path.exists(fn): continue
        a=time.time(); up(t); tp=out+'tmp%d.png'%os.getpid(); sc.render.filepath=tp; bpy.ops.render.render(write_still=True); os.rename(tp,fn); print('T',name,i,round(time.time()-a,1),flush=True)
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
