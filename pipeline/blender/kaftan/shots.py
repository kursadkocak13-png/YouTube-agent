# shots.py — "Çamurlu kaftan" sahneleri (özgün 3B)
from at import *; from kshots import __dict__ as _k; from lib3 import _M
def yol(root,pud=(),seed=2,x=(-8,8),y=(-5,16),sky=True):   # çamurlu ordu yolu + birikintiler + uzak tepeler
    nx,ny=130,170; vs=[]
    for j in range(ny+1):
        for i in range(nx+1):
            X=lerp(*x,i/nx); Y=lerp(*y,j/ny); h=.030+.055*MN.noise(V((X*.55,Y*.42,seed)))+.020*MN.noise(V((X*2.3,Y*2.0,5)))+.007*MN.noise(V((X*8,Y*8,1)))-.022*(math.exp(-((X-.15)/.16)**2)+math.exp(-((X+1.2)/.16)**2))
            for px,py,pr in pud: h-=.13*math.exp(-(((X-px)**2+(Y-py)**2)/pr**2)**1.5)
            vs.append((X,Y,h))
    mesh('yol',vs,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],mat('toprak','#4d3420',.62,var=.42,vs=2.2,bump=.9,bs=26,coat=.12),root)
    box((0,5,-.052),(17,22,.1),mat('su','#1d130b',.045,coat=1),root); g=mat('kir','#6b5433',.95,var=.4,vs=.25,haze=True); box((0,150,-.35),(900,300,.5),g,root); r=random.Random(seed)
    for k,(yy,hh,c) in enumerate(((46,3.4,'#6e5636'),(90,8,'#5a4a3c'),(170,20,'#4a4048'))):
        n=70; mesh('tepe',*rings([[V((-260+520*i/n,yy+(0 if q<2 else 40),(-1 if q==0 else hh*(.35+.75*abs(MN.noise(V((i*.13,k*9,3)))))*1.3))) for i in range(n+1)] for q in range(3)],False,False),mat('tepe%d'%k,c,.95,var=.35,vs=.12,haze=True),root)
def asker(root,loc,rot,i,spear=True):
    o=person(root,loc,rot,['#7a2a1c','#2d4a5e','#5b4a24','#3d5136','#6a3a20'][i%5],['#efe6d2','#d8d0bd','#e5dcc4'][i%3],1,i); sph((0,-.075,1.545),(.062,.055,.062),mat('sakalp','#1d120c',.7),o,seg=12); sph((0,-.112,1.585),(.052,.018,.012),mat('sakalp','#1d120c',.7),o,seg=10)
    if spear: cyl((.27,-.18,.0),.014,2.7,mat('wood2','#7a4d27',.55),o,n=8); mesh('uc',*lathe([(.012,0),(.034,.06),(.001,.25)],8),mat('celik','#b9b7b2',.25,.9),o).location=(.27,-.18,2.68)
    return o
def tug(root,loc,rot=0):
    o=empty('tug',root,loc); cyl((0,0,0),.022,3.3,mat('wood2','#7a4d27',.55),o,n=10); g=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); sph((0,0,3.36),.075,g,o,seg=18); torus((0,0,3.15),.06,.02,g,o,n=20,k=8); r=random.Random(7); m=mat('tugk','#5a0f12',.7,var=.4,vs=20)
    for i in range(26): a=r.uniform(0,6.28); mesh('tk',*tube([(0,0,3.15),(.07*math.cos(a),.07*math.sin(a),3.10),(.10*math.cos(a),.10*math.sin(a),2.8),(.07*math.cos(a),.07*math.sin(a),2.42)],[.012,.018,.016,.003],6,8),m,o)
    return o
def ordu(root,y0=5,n=26,rot=pi,seed=1,x=(1.6,4.4)):
    r=random.Random(seed); L=[]
    for i in range(n): sx=(-1,1)[i%2]; L.append((asker(root,(sx*r.uniform(*x),y0+.62*(i//2)+r.uniform(-.2,.2),0),rot+r.uniform(-.12,.12),i,i%3!=2),r.random()*6))
    return L
def adimla(L,t,k=1):
    for o,p in L: o.location.z=.03*abs(math.sin(t*5.2+p))*k; o.rotation_euler.y=.03*math.sin(t*5.2+p)*k
def alim(par,seat=None,loc=(0,0,0)):   # Kemalpaşazade: 48 yaşında, kır düşmüş sakal, ulema sarığı
    recol(kaf='#23503f',sash='#c9b48a',turb='#f6f1e4',hair='#4a4038',skin='#c4906a',capm='#f6f1e4',salvar='#d9ccb0'); b=empty('bin',par,(0,.03,1.50) if seat else (loc[0],loc[1],loc[2]+.86)); m=Man(b,1.20)
    for sx in(-1,1): m.leg(sx,(sx*.36,-.10,-.66),(sx*2.4,-2.2,.3),(sx*.12,-1,-.15)) if seat else m.leg(sx,(sx*.14,.02,-.80),(sx*.3,-2,0),(sx*.25,-1,-.1),skirt=True)
    t=m.M['turb']; H=m.head.o; rn=random.Random(3); [torus((0,.012,.178+.030*i),.158-.010*i,.034,t,H,(rn.uniform(-.12,.12),rn.uniform(-.12,.12),0),48,10) for i in range(4)]; sph((0,.012,.262),(.140,.140,.070),t,H,seg=30); mesh('skl',*tube([(0,-.085,-.115),(0,-.120,-.155),(0,-.125,-.20),(0,-.108,-.245)],[.062,.066,.045,.008],20,18,flat=.6,fold=.05),m.M['hair'],H); return b,m
def dizgin(m,b=None,up=0): [m.arm(sx,(sx*.075,-.36,.17+up),(-sx*.15,-1,-.12),(sx*.5,0,1),1.35,(sx*.8,.25,-.25)) for sx in(-1,1)]
def sultanat(root,loc,rot,col='#a8a196',ic=False,**k):   # atlı padişah (yalnız arkadan)
    h=Horse(root,loc,rot,col=col,mane='#5a544c' if col=='#a8a196' else '#140d09',cloth='#0f3d4a')
    if ic: old=_M.pop('skaf',None); mat('skaf','#e4d6b4',.6,var=.12,vs=5,bump=.3,bs=50,sheen=.4)
    su=Sultan(h.o,(0,.02,.66),0); duzelt(su)
    if ic: _M.pop('skaf'); (_M.__setitem__('skaf',old) if old else None)
    return h,su
from lib3 import _M
def otag(root,y=2.6,w=3.6,h=4.2):   # otağ içi: kırmızı kumaş perde, altın şerit, halı
    r=mat('perde','#7d1420',.85,var=.18,vs=3,bump=.35,bs=55,sheen=.6); g=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); R=[]
    for z in(0,h*.5,h): R.append([V((x,y-.9*(abs(x)/w)**3*1.6+.07*math.sin(x*11),z)) for x in [lerp(-w,w,i/160) for i in range(161)]])
    mesh('pr',*rings(R,False,False),r,root); [mesh('sr',*tube([V((v.x,v.y-.03,z)) for v in R[0]],.03,8),g,root) for z in(.25,2.75,2.95)]
    for i in range(11):
        x=lerp(-3,3,i/10); yy=y-.9*(abs(x)/w)**3*1.6-.10
        for z in(1.0,1.7,2.35): [sph((x+.10*math.cos(q*2.094+pi/2),yy,z+.10*math.sin(q*2.094+pi/2)),(.062,.02,.062),g,root,seg=14) for q in range(3)]
    box((0,.4,-.05),(9,7,.1),mat('hali','#5e1a1f',.95,var=.35,vs=6,bump=.7,bs=60),root); box((0,.5,.006),(3.0,4.4,.012),mat('hali2','#17384a',.95,var=.35,vs=7,bump=.7,bs=60),root); [box((sx*1.42,.5,.012),(.10,4.4,.012),g,root) for sx in(-1,1)]
def mum(root,x,y,k=2.6):
    an=candle(root,(x,y,0),1); C=[o for o in root.children if o.type=='EMPTY' and o.name.split('.')[0]=='c' and o.scale.x<2][-1]; C.scale=(k,)*3; return an
# 0 kanca: hocanın atı birikintiye basar, çamur Yavuz'un kaftanına
def s0(sc,cam,D):
    sunset(sc,1.0,2.6,1.5); root=empty('r'); P0=(.56,.02,.02); yol(root,((.56,.02,.34),(-.6,-1.6,.5),(1.7,-.9,.45),(-.2,3.4,.7))); h,su=sultanat(root,(-.42,.92,0),pi); h2=Horse(root,(.76,.70,0),pi,sock=True); b,m=alim(h2.b,True); dizgin(m); L=ordu(root,4.6,22); tg=[tug(root,(x,6.2,0)) for x in(-1.3,1.5)]; M=MudHit(root,su,P0,13,x=(-.24,.20)); lamp(95,root,(1.6,-3.6,3.4),1.6,'#fff0dc',to=(-.3,.6,1.3)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=4; T0=.42
    def up(t):
        q=fr(t,.0,.22)*(1-(max(0,min(1,(t-.26)/(T0-.26))))**2); h2.pose([(.05,0),(-.06,0),(-.05,0),(.02+.06*q,.34*q)],.012*q-.02*bump_(t,T0+.05,.1),-.10*bump_(t,.5,.5),.05,ear=.8*bump_(t,.6,.6),tail=.3*math.sin(t*4)); h.walk(t*.55,.6,.06,ph=.2,nod=-.12*fr(t,.8,1.2)); adimla(L,t); M.at(t,T0,.80); su.o.rotation_euler.y=.02*math.sin(t*3); su.o.rotation_euler.x=-.05*bump_(t,T0+.75,.35); m.head.o.rotation_euler=(.12,0,.5*fr(t,.7,1.2)); e=ease((t-.35)/(D-.5)); cam.location=mixv((.42,-2.10,.42),(-.12,-1.75,1.62),e)+V((0,0,.02*math.sin(t*40)*bump_(t,T0+.06,.12))); aim(cam,mixv((.16,.5,.92),(-.40,.6,1.72),e)); cam.data.lens=lerp(21,31,e); cam.data.dof.focus_distance=(cam.location-mixv((.4,.1,.5),(-.42,.55,1.7),e)).length
    return up
# 1 otağ: padişah döner, vezirler titrer
def s1(sc,cam,D):
    dark(sc,(.030,.024,.030)); root=empty('r'); otag(root); su=Sultan(root,(-.52,-.55,0),pi); duzelt(su); V_=[]
    for i,(x,y,k,tb) in enumerate(((-.30,1.25,'#1f5a4c','#efe6d2'),(.42,1.50,'#5a2a5e','#f2ead8'),(1.12,1.15,'#2b4a86','#efe6d2'))): recol(kaf=k,hair=('#2a1a10','#8a8078','#3a2a1c')[i],sash='#c98a2a',turb=tb,skin=('#c98f68','#d0a07c','#b97f58')[i],capm='#9c2018'); V_.append(stander(root,(x,y,0),(x*.10)))
    A=[mum(root,x,1.75) for x in(-1.75,1.75)]; LL=[light('POINT',(x,1.5,1.25),42,'#ff9c4a',.05,root) for x in(-1.7,1.7)]; [setattr(l,'visible_glossy',False) for l in LL]; lamp(70,root,(1.9,-2.6,3.3),1.2,'#ffd8ae',to=(0,1,1.4)); lamp(34,root,(-1.6,-2.2,2.6),1,'#ffcf9c',to=(-.1,-.9,1.4)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.2
    def up(t):
        for i,l in enumerate(LL): l.data.energy=42*(1+.16*MN.noise(V((t*6,i*9,0))))
        z=fr(t,.35,.75); su.o.rotation_euler=(.05*z,0,pi+.10-.42*z); su.o.location.y=-.55+.12*z
        for i,(b,m) in enumerate(V_):
            f=fr(t,.55+.08*i,.95+.08*i); tr=(.25+f)*.0075; b.location.x=(-.30,.42,1.12)[i]+tr*math.sin(t*(43+5*i)); b.location.y=(1.25,1.50,1.15)[i]+.10*f; bend=.05+.24*f+.012*math.sin(t*(39+4*i)); m.t.rotation_euler=(bend,.01*math.sin(t*(47+3*i)),0)
            for sx in(-1,1): m.arm(sx,(sx*.055,-.245,.27+.05*f+.006*math.sin(t*(41+i)+sx)),(-sx,-.25,.15),(0,-1,.35),.7,(sx*.9,.1,-.3))
            m.head.o.rotation_euler=(-.02+.02*f,0,(.12,0,-.12)[i]+.02*math.sin(t*37)); m.head.look(0,-.16); m.head.face(.3+.9*f,0,.1+.55*f+.12*math.sin(t*31+i)); m.head.blink(.30-.22*f+.75*bump_(t,(1.7,2.3,1.4)[i],.09),.6*f)
        e=ease(t/D); cam.location=mixv((.30,-3.35,1.78),(.46,-2.70,1.70),e); aim(cam,mixv((.06,.6,1.46),(.22,1.0,1.50),e)); cam.data.lens=lerp(26,29,e); cam.data.dof.focus_distance=(cam.location-V((.1,1.1,1.6))).length
    return up
# 2 Mısır dönüşü: ordu yolda, âlim atının üstünde
def s2(sc,cam,D):
    sunset(sc,1.0,3.0,1.3); root=empty('r'); yol(root,((.9,-1.2,.5),(-1.0,.2,.6),(.4,2.8,.7),(-.2,-3.2,.5)),seed=5,y=(-7,14)); g=empty('g',root); h=Horse(g,(0,0,0),0,sock=True); b,m=alim(h.b,True); L=ordu(root,3.4,30,0,3,(1.15,4.2)); tg=[tug(root,(x,3.0,0)) for x in(-.95,1.05)]; lamp(190,root,(2.2,-6.0,4.0),2,'#fff0dc',to=(0,-.6,1.8)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3
    def up(t):
        g.location.y=1.2-.42*t; h.walk(t,.95,.24,yaw=.04*math.sin(t*1.3)); dizgin(m,up=.01*math.sin(t*12)); b.rotation_euler.x=.02*math.sin(t*6); adimla(L,t); [o.location.__setitem__(1,o.location.y) for o,_ in L]; m.head.o.rotation_euler=(.06,0,.14*math.sin(t*.9)); m.head.look(.1*math.sin(t*.9),-.05); m.head.face(.15,0,.02); m.head.blink(.24+.7*bump_(t%2.2,1.5,.09)); f=V((0,g.location.y-.08,2.33)); e=ease(t/(D*.92)); cam.location=mixv((-1.25,-5.6,2.35),f+V((.50,-1.95,.02)),e); aim(cam,mixv((0,1.0,1.55),f+V((0,.0,-.16)),e)); cam.data.lens=lerp(25,29,e); cam.data.dof.focus_distance=(cam.location-f).length
    return up
# 3 hoca donup kalır
def s3(sc,cam,D):
    sunset(sc,1.0,3.0,1.3); root=empty('r'); yol(root,((.9,-1.2,.5),(-1.0,.8,.6)),seed=5,y=(-5,14)); h,su=sultanat(root,(-.66,.05,0),pi); M=MudHit(root,su,(.56,.02,.02),13,x=(-.24,.20)); h2=Horse(root,(.34,.55,0),0,sock=True); b,m=alim(h2.b,True); L=ordu(root,3.2,22,0,3,(1.1,4.0)); lamp(110,root,(2.6,-3.2,3.6),1.6,'#fff0dc',to=(.3,.5,2.2)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=2.4; M.at(9,0); [setattr(o,'hide_render',True) for o,q in M.free]
    def up(t):
        f=fr(t,.10,.45); h2.walk(.1,.2,.05); h2.n.rotation_euler.x=.03*math.sin(t*1.5); w=fr(t,.35,.95); m.arm(1,(.075,-.36,.17),(-.15,-1,-.12),(.5,0,1),1.35,(.8,.25,-.25)); m.arm(-1,V((-.075,-.36,.17)).lerp(V((-.045,-.285,.60)),w),V((.15,-1,-.12)).lerp(V((.55,.12,.80)),w),V((-.5,0,1)).lerp(V((-.4,-1,.2)),w),lerp(1.35,.35,w),(-.9,-.1,-.4)); m.head.o.rotation_euler=(.10+.05*f,0,-.32+.004*math.sin(t*33)); m.head.look(-.16,.10); m.head.face(.4+.9*f,0,.25+.75*f); m.head.blink(.22-.24*f+.95*bump_(t,1.55,.08),f); hd=V((.34,.40,2.36)); e=ease(t/D); cam.location=mixv((-.12,-1.95,2.30),(.05,-1.02,2.36),e); aim(cam,mixv((.10,.35,2.10),(.30,.40,2.28),e)); cam.data.lens=lerp(28,33,e); cam.data.dof.focus_distance=(cam.location-hd).length
    return up
# 4 padişah kaftanını çıkarır (arkadan), kaftan elinden sarkar
def s4(sc,cam,D):
    sunset(sc,1.0,2.4,1.5); root=empty('r'); yol(root,((-1.3,.6,.6),(1.6,1.4,.7)),seed=8); old=mat('skaf','#8e1420',.55,var=.2,vs=4,bump=.3,bs=50,sheen=.5); K=Kaftan(root,blots=11); _M.pop('skaf'); ic=mat('skaf','#e4d6b4',.6,var=.12,vs=5,bump=.3,bs=50,sheen=.4); su=Sultan(root,(-.52,.35,0),pi); duzelt(su); mats()
    for o in su.o.children:
        if o.name.startswith(('sl','sf')) and len(o.data.vertices) and np.mean([v.co.x for v in o.data.vertices])<0: o.hide_render=True
    kol=mesh('kol',[(0,0,0)],[],ic,root); el=mesh('el',[(0,0,0)],[],mats()['skin'],root); L=ordu(root,3.6,22); tug(root,(1.7,4.5,0)); lamp(120,root,(1.5,-3.4,3.2),1.6,'#fff0dc',to=(.1,.3,1.2)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=4
    def up(t):
        u=fr(t,.05,1.15); sw=math.exp(-max(0,t-1.0)*1.1)*math.sin((t-1.0)*4.6)*(t>1.0)*.16; S=V((-.24,.33,1.40)); W=mixv((-.02,.06,1.50),(.30,.0,1.56),u); e_=ik(S,W,.40,.36,(.4,.5,0)); d=(W-e_).normalized(); setmesh(kol.data,*tube([S-V((.08,0,.0)),S,S.lerp(e_,.55),e_,e_.lerp(W,.55),W-d*.05],[.11,.115,.10,.085,.082,.092],26,26,fold=.04)); setmesh(el.data,*hand(None,W-d*.03,V((.75,-.45,-.40)),V((.2,-.5,1)),-1,1.25)); C=W+V((.095,.045,-.035))
        def F(X,Y):
            x,dp,q=sarkik(X,Y); f=min(1,q*1.6); return C+V((x*lerp(.86,1.02,min(1,q))+sw*q*q*.45+.03*math.sin(q*3+t*2)*q*.4,dp-.055*f*math.sin(X*19+.6+q*1.2+t*.8)*(1 if abs(X)<=.5 else .3)-.05*f*math.cos(min(abs(X),.3)*8)+.05*q,-q*.94-.10*min(abs(X),.25)))
        K.at(F,-1); su.o.rotation_euler=(0,.015*math.sin(t*1.4),pi-.14*u); adimla(L,t,.3); e=ease(t/D); cam.location=mixv((-.12,-2.85,1.45),(.12,-2.45,1.25),e); aim(cam,mixv((-.12,.3,1.36),(.10,.15,1.12),e)); cam.data.lens=lerp(25,26,e); cam.data.dof.focus_distance=(cam.location-V((.3,0,1.2))).length
    return up
# 5 çamur, süse dönüşür
def s5(sc,cam,D):
    dark(sc,(.030,.024,.024)); root=empty('r'); K=Kaftan(root,seed=9,blots=8); g2=mat('altinleke','#3a2212',.22,var=0,bump=.35,bs=50,coat=.6); B=g2.node_tree.nodes['Principled BSDF']; hero=K.bl[0]; [setattr(c.data.materials,'x',0) if 0 else c.data.materials.__setitem__(0,g2) for c in hero.children]; go=mat('altin','#e8b04a',.24,.95,bump=.08,bs=60); ru=mat('ruby','#b00016',.1,coat=1); F_=lambda X,Y:V((X,.018*math.sin(X*13+Y*3)+.012*math.sin(Y*9-X*4),1.0-Y)); K.at(F_,-1)
    c=F_(-.03,.62); fl=empty('cicek',root,c+V((0,-.030,0))); fl.rotation_euler=(pi/2,0,0); P=[]
    for ring,(n,r0,s0_,o_) in enumerate(((8,.052,(.030,.015,.0045),0),(8,.095,(.034,.012,.004),pi/8),(16,.138,(.010,.010,.005),0))):
        for i in range(n): a=2*pi*i/n+o_; p=sph((r0*math.cos(a),r0*math.sin(a),.004),s0_,go if ring<2 else (ru if i%2 else go),fl,seg=14,rot=(0,0,a)); P.append((p,V(s0_),ring,i/n))
    ce=sph((0,0,.008),(.024,.024,.014),ru,fl,seg=18); lk=lamp(16,root,(.9,-1.2,1.4),.5,'#ffd9b0',to=c); lamp(7,root,(-1.1,-.9,.1),.6,'#ff9c5a',to=c); sw=light('AREA',(-.6,-.5,.7),0,'#fff2cf',.12,root); sp=Sparks(70,root,5,'#ffc45a',14,'toz'); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=5; T1=D*.50
    def up(t):
        u=fr(t,T1-.25,T1+.55); mu,gd=lin('#3a2212'),lin('#e8b04a'); B.inputs['Base Color'].default_value=(*[lerp(a,b,u) for a,b in zip(mu,gd)],1); B.inputs['Metallic'].default_value=.95*u; B.inputs['Roughness'].default_value=lerp(.22,.26,u); B.inputs['Coat Weight'].default_value=.6*(1-u)
        for p,s_,rg,f in P: k=fr(t,T1+.10+.20*rg+.18*f,T1+.55+.20*rg+.18*f); k=k*(1+.35*math.sin(pi*k)); p.scale=s_*max(k,1e-3); p.hide_render=k<=0
        k=fr(t,T1+.05,T1+.45); ce.scale=V((.024,.024,.014))*max(1e-3,k*(1+.3*math.sin(pi*k))); ce.hide_render=k<=0; fl.rotation_euler=(pi/2,0,.0); z=fr(t,T1-.1,T1+1.2); sw.location=(lerp(-.7,.7,z),-.45,c.z+.2); aim(sw,c); sw.data.energy=3.5*math.sin(pi*z)+1.2*u; sp.at(t,c+V((0,-.05,0)),(0,-1,.35),.30,1.3,1.0,.05,.0032*u)
        if u<=0: [setattr(o,'hide_render',True) for o,q in sp.o]
        else: [setattr(o,'hide_render',False) for o,q in sp.o]
        e=ease(t/D); cam.location=mixv(c+V((.30,-.62,-.18)),c+V((-.03,-.80,.05)),e); aim(cam,mixv(c+V((.02,0,.01)),c,e)); cam.data.lens=lerp(40,37,e); cam.data.dof.focus_distance=(cam.location-c).length
    return up
def turbe(root,ay=True):   # Yavuz'un türbesi: sanduka, çini, şamdan
    tiles(root,-3.3,3.3,2.2,0,4.2); box((0,.3,-.05),(9,8,.1),mat('zemin','#8a7a66',.5,var=.25,vs=2,coat=.3),root); box((0,.6,.005),(3.6,2.8,.012),mat('hali','#23485a',.95,var=.35,vs=6,bump=.7,bs=60),root); cv=mat('ortu','#1d4a36',.7,var=.2,vs=4,bump=.4,bs=50,sheen=.7); go=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); box((.35,1.15,.16),(2.35,.92,.32),mat('mermer','#cfc6b4',.5,var=.16,vs=3,bump=.3,bs=22),root,bev=.02); X=[(-.80,-.40),(1.50,-.40),(1.50,.40),(-.80,.40)]
    mesh('sn',[V((x,1.15+y,.32)) for x,y in X]+[V((-.76,1.15-.24,.80)),V((1.46,1.15-.20,.72)),V((1.46,1.15+.20,.72)),V((-.76,1.15+.24,.80)),V((-.72,1.15,.98)),V((1.42,1.15,.86))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(6,7,8,9),(5,6,9),(7,4,8)],cv,root,smooth=False); [box((.35,1.15-y,z),(2.24,.014,.022),go,root) for y,z in((.402,.36),)]; cyl((-1.0,1.15,0),.045,1.0,mat('ahsap','#4a2a14',.6),root); kavuk(root,(-1.0,1.15,.98),.80)
    A=[mum(root,x,.42) for x in(-.85,1.42)]; LL=[light('POINT',(x,.38,1.0),24,'#ff9c4a',.03,root) for x in(-.85,1.42)]; [setattr(l,'visible_glossy',False) for l in LL]; lamp(34,root,(-2.2,-2.6,3.4),1.2,'#ffcf9c',to=(.2,.6,.9)); moon(root,30,(2.4,-.6,4.2),(.2,1.1,.8)) if ay else None
    def fl(t): [setattr(l.data,'energy',24*(1+.16*MN.noise(V((t*6,i*9,0))))) for i,l in enumerate(LL)]
    return fl
_AP=((0,0,0),(.302,.245,-.185),(.80,.415,-.66),(1.2,.43,-.99))
def drape(X,Y):   # sanduka üstüne serili: Y boyunca (baş ucundan), X yanlara
    a=abs(X)+.03*0; s_=1 if X>0 else -1; x=-.62+Y*1.12; zr=lerp(.98,.86,(x+.72)/2.14); dy=float(np.interp(a,[p[0] for p in _AP],[p[1] for p in _AP])); dz=float(np.interp(a,[p[0] for p in _AP],[p[2] for p in _AP])); w=.012*math.sin(Y*17+a*9)*min(1,a*4)+.008*math.sin(X*21+Y*5); return V((x+.03*a,1.15-s_*(dy+.022+w),zr+dz+.026+.4*w))
# 6 vasiyet: kaftan sandukanın üstüne iner
def s6(sc,cam,D):
    dark(sc,(.030,.034,.052)); root=empty('r'); fl=turbe(root); K=Kaftan(root,blots=11); du=Sparks(50,root,4,'#ffe6b0',2.0,'toz'); T1=min(2.2,D*.66)
    def up(t):
        fl(t)
        def F(X,Y):
            q=fr(t,-.35+.20*abs(X)+.10*Y,T1*.82+.45*abs(X)+.12*Y); p=drape(X,Y); air=V((p.x*1.0+.05*math.sin(t*2+X*3),1.15-X*.98,1.95-.42*max(0,t)*.5+.10*math.sin(X*5+t*3.1+Y*2)+.07*math.sin(Y*4.5-t*2.6)-.16*X*X)); return air.lerp(p,q)
        K.at(F,1); du.at(t,(.3,.7,1.0),(0,0,1),.25,3.5,2.6,-.02,.004); e=ease(t/D); cam.location=mixv((-1.10,-1.85,2.45),(-.30,-1.45,2.65),e); aim(cam,mixv((.05,1.05,1.30),(.12,.98,.72),e)); cam.data.lens=lerp(24,25,e)
    return up
# 7 bugün: leke yakından, sonra türbe
def s7(sc,cam,D):
    dark(sc,(.030,.034,.052)); root=empty('r'); fl=turbe(root); K=Kaftan(root,blots=11); K.at(drape,1); du=Sparks(70,root,4,'#ffe6b0',2.2,'toz'); sp=light('SPOT',(-2.4,-.8,4.0),420,'#ffe2b0',.1,root); sp.data.spot_size=.42; sp.data.spot_blend=.6; aim(sp,(.2,1.1,.8)); c=K.bl[1].location.copy()
    def up(t):
        fl(t); du.at(t,(.0,.5,1.1),(0,0,1),.22,3.8,3.0,-.02,.004); e=ease(t/(D*1.0)); cam.location=mixv(c+V((-.12,-.60,.66)),(-.05,-2.75,2.20),e); aim(cam,mixv(c,(-.12,1.1,1.02),fr(t,0,D*.8))); cam.data.lens=lerp(34,25,e)
    return up
# 8 soru: hoca ile padişah karşı karşıya
def s8(sc,cam,D):
    sunset(sc,1.0,3.0,1.4); root=empty('r'); yol(root,((-.1,-.6,.55),(1.2,1.6,.6),(-1.4,.9,.5)),seed=11); h,su=sultanat(root,(-.55,-.55,0),pi-.18,ic=True); h2=Horse(root,(.62,1.75,0),.12,sock=True); b,m=alim(h2.b,True); L=ordu(root,4.8,24,0,3,(1.0,4.4)); tug(root,(-1.5,4.2,0)); lamp(140,root,(2.4,-3.6,3.8),1.8,'#fff0dc',to=(.4,1.2,1.9)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=4
    def up(t):
        h.walk(t*.1,.3,.03,nod=.03*math.sin(t*1.4)); h2.walk(.1,.2,.05,yaw=.05*math.sin(t*.9)); w=fr(t,.5,1.2); m.arm(1,(.075,-.36,.17),(-.15,-1,-.12),(.5,0,1),1.35,(.8,.25,-.25)); m.arm(-1,V((-.075,-.36,.17)).lerp(V((-.02,-.235,.36)),w),V((.15,-1,-.12)).lerp(V((1,-.12,.25)),w),V((-.5,0,1)).lerp(V((0,-1,.2)),w),lerp(1.35,.18,w),(-.9,.0,-.4)); bn=.20*fr(t,.9,1.7); m.t.rotation_euler.x=bn; m.head.o.rotation_euler=(-.02+.10*bn,0,.10); m.head.look(.05,-.10*(1-bn*3)); m.head.face(.6,0,.06); m.head.blink(.28+.3*fr(t,1.0,1.6)*(t<2.2)); adimla(L,t,.15); su.o.rotation_euler.y=.012*math.sin(t*1.5); e=ease(t/D); cam.location=mixv((.42,-3.7,2.25),(.28,-4.4,1.75),e); aim(cam,mixv((.12,.8,1.85),(.0,.5,1.55),e)); cam.data.lens=lerp(29,26,e); cam.data.dof.focus_distance=(cam.location-V((.5,1.4,2.2))).length
    return up
ALL=dict(s0=s0,s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6,s7=s7,s8=s8); _k['ALL']=ALL
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
