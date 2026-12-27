# shots.py — "Kayıp 13 gün" sahneleri (özgün 3B)
from tk import *; from kshots import __dict__ as _k
SS=['s15']+[f's{i}' for i in range(16,29)]+['m1']
def yatak(root):
    hd=mat('yatak','#5a3018',.45,var=.4,vs=3,bump=.25,bs=12,coat=.35); box((0,1.17,.62),(1.75,.08,1.10),hd,root,bev=.02); [ (cyl((x,1.15,0),.045,1.30,hd,root,n=16), sph((x,1.15,1.34),.062,hd,root,seg=16)) for x in(-.88,.88)]; box((0,.1,.30),(1.70,2.1,.40),mat('dosek','#d9d0ba',.9),root,bev=.05)
    ps=mat('yastik','#efe8d8',.9,var=.06,vs=5,bump=.25,bs=40); p=sculpt([((0,0,0),(.42,.16,.13)),((-.30,0,0),(.16,.15,.10)),((.30,0,0),(.16,.15,.10))],ps,root,.02,6,'yst'); p.location=(0,.98,.70); p.rotation_euler=(.75,0,0)
def yorgan(root,sit=0):   # kapitone saten yorgan; sit: oturunca belden aşağı
    m=mat('yorgan','#8e2230',.45,var=.12,vs=3,sheen=.7,coat=.15); n,k=60,60; vs=[]; y1=.62-.38*sit
    for j in range(k+1):
        for i in range(n+1):
            x=lerp(-1.0,1.0,i/n); y=lerp(y1,-1.15,j/k); f=j/k; g=math.exp(-(x/.34)**2)*(.27 if f<.9 else .27*(1-f)*10)*(1-.30*f+.10*math.exp(-((f-.93)/.08)**2)); z=.545+g+.05*math.exp(-(x/.8)**4)
            a,b=(x+y)*7.5,(x-y)*7.5; q=abs(math.sin(a))*abs(math.sin(b)); z+=.026*q**.45; e=max(0,abs(x)-.80); z-=e*2.6; vs.append((x*(1-.2*e),y,z))
    mesh('yrg',vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(k) for i in range(n)],m,root); mesh('kat',*tube([(-.86,y1+.02,.60),(-.45,y1+.03,.66),(-.2,y1+.03,.84),(0,y1+.03,.875),(.2,y1+.03,.84),(.45,y1+.03,.66),(.86,y1+.02,.60)],[.05]*7,14,50,flat=.6),mat('carsaf','#f2ecdd',.9,var=.05,vs=6,bump=.2,bs=40),root)
def isik(root):   # gece mavisi → sabah turuncusu
    a=lamp(60,root,(-1.7,-1.6,2.8),1.4,'#7f9dff',to=(0,.8,1.1)); b=lamp(1,root,(1.9,-1.7,2.5),1.3,'#ffc890',to=(0,.8,1.1)); c=lamp(30,root,(0,-2.6,1.9),1.8,'#ffe6cc',to=(0,1,1.3))
    def at(g): a.data.energy=lerp(75,20,g); b.data.energy=lerp(4,150,g); c.data.energy=lerp(16,55,g)
    return at
# 0 kanca: kâtip uyur, takvimden yapraklar kopar: 15 → 1
def s0(sc,cam,D):
    dark(sc,(.03,.035,.05)); root=empty('r'); ev(root,1.3,'#4d6a72'); yatak(root); yorgan(root); I=isik(root); b,m=gecelik(root,(0,.20,.66),-1.08); T=Takvim(root,(0,1.17,1.86),1.30,SS); U=[Ucan(root,SS[i],1.30,i+3) for i in range(14)]; t0=[.34+.068*i for i in range(14)]; G=Glint(root,4,3,.12); cam.data.dof.use_dof=False
    def up(t):
        I(fr(t,.5,1.5)); T.show(sum(t>=a for a in t0)); [u.at((0,1.09,2.07),t-a,(0,-2.1,.42),.85,1.7) for u,a in zip(U,t0)]; sh=.012*math.sin(t*50)*(1-fr(t,1.2,1.5)); T.o.rotation_euler=(0,sh,0)
        w=fr(t,1.75,2.05); nf=.5+.5*math.sin(t*4.2); m.t.scale=(1,1+.03*nf*(1-w),1); m.head.o.rotation_euler=(.42+.02*nf-.10*w,0,.10-.10*w); m.head.look(.10*math.sin(t*3)*w,-.30*w); m.head.face(.1+1.2*w,0,(.25+.35*nf)*(1-w)+.75*w); m.head.blink(1-.98*w,.6*w); arm2(b,m,-1,(-.30,.36,.90),(.5,-.5,.0),(0,0,1),.4,(-.9,.2,.6)); arm2(b,m,1,(.30,.36,.90),(-.5,-.5,.0),(0,0,1),.4,(.9,.2,.6))
        G.at(t,[V((0,1.03,1.84))+V(v) for v in((.12,0,.12),(-.12,0,.05),(.05,0,-.14))],cam,fr(t,1.35,1.5)); e=ease(t/D); cam.location=mixv((0,-1.55,1.62),(0,-1.92,1.70),e); aim(cam,mixv((0,1.0,1.42),(0,1.0,1.36),e)); cam.data.lens=28
    return up
# 1 yatakta oturur, elinde "1" yaprağı; şaşkın
def s1(sc,cam,D):
    dark(sc,(.05,.045,.045)); root=empty('r'); ev(root,1.3,'#4d6a72'); yatak(root); yorgan(root,1); isik(root)(1); b,m=gecelik(root,(0,.42,.66),-.10); y=yaprak(m.t,'m1',.25,.20); T=Takvim(root,(-.62,1.17,1.95),1.0,['m1']); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3
    def up(t):
        a=fr(t,0,.35); s=fr(t,D*.52,D*.66); W=V((-.30,-.34,.24+.03*a)); m.arm(-1,W,(.25,-.6,.7),(0,-1,-.5),.6,(-.9,.1,-.5)); y.location=W+V((.045,-.13,.27)); y.rotation_euler=(-.18+.03*math.sin(t*9),.10,.12)
        k=.018*math.sin(t*17)*fr(t,.25,.45); m.arm(1,(.205+k,-.03,.80+k*.6),(-.75,.10,.62),(.5,-.3,.8),.75,(1.1,.1,.3)); m.head.o.rotation_euler=(.17*(1-s),.10*math.sin(t*2)-.05,-.16*(1-s)+.02*s); m.head.look(-.20*(1-s),.16*(1-s)); m.head.face(.6+.8*s,.5*(1-s),.15+.6*s); m.head.blink(.18+.8*bump_(t,D*.52,.08)+.7*bump_(t,.55,.08),.5*s); m.t.rotation_euler=(.05,0,0)
        e=ease(t/D); cam.location=mixv((.10,-1.95,1.62),(.05,-1.60,1.58),e); aim(cam,mixv((-.02,.40,1.27),(-.01,.40,1.33),e)); cam.data.lens=28; cam.data.dof.focus_distance=(cam.location-V((0,.15,1.4))).length
    return up
# 2 iki takvim masada: 15 ve 28 → ikisi de 1
def s2(sc,cam,D):
    dark(sc,(.03,.028,.03)); root=empty('r'); ev(root,1.1,'#5d3a34'); desk(root); m0=gold(); X=.245; A=Takvim(root,(-X,-.30,1.255),1.05,SS,'#6e1420',True); B=Takvim(root,(X,-.30,1.255),1.05,['a28','a1'],'#1b3566',True); U=[Ucan(root,SS[i],1.05,i+20) for i in range(14)]; ub=Ucan(root,'a28',1.05,77); G=Glint(root,6,5,.10); lamp(95,root,(-1.2,-2.4,2.6),1.2,'#ffe2c0',to=(0,-.3,1.2)); lamp(35,root,(1.6,-1.8,1.9),.9,'#ffd0a0',to=(0,-.3,1.2)); [candle(root,(sx*.72,.02,.90),4) for sx in(-1,1)]; T0=D*.42; dt=min(.055,(D*.30)/14); t0=[T0+dt*i for i in range(14)]
    for tx,x,mm in(('OSMANLI',-X,m0),('AVRUPA',X,m0)): d=digit(root,tx,.084,isilti(),.10); d.location=(x,-.60,.945); d.rotation_quaternion=Qn((1,0,0),pi/2-.35)
    def up(t):
        A.show(sum(t>=a for a in t0)); B.show(int(t>=t0[-1])); [u.at((-X,-.37,1.42),t-a,(0,-.42,.36),.75,.95) for u,a in zip(U,t0)]; ub.at((X,-.37,1.42),t-t0[-1],(0,-.42,.36),.75,.95); q=t-t0[-1]; h=.045*abs(math.sin(q*9))*math.exp(-3.2*q) if q>0 else 0
        for o,s in((A.o,-1),(B.o,1)): o.location.z=1.255+h; o.rotation_euler=(-.10,(.010*math.sin(t*55) if t0[0]<t<t0[-1] and s<0 else 0),-s*.10*(1-fr(t,t0[-1],t0[-1]+.35)))
        G.at(t,[V((sx*X+dx,-.42,1.25+dz)) for sx in(-1,1) for dx,dz in((.10,.10),(-.10,-.05),(.02,-.13))],cam,fr(t,t0[-1],t0[-1]+.2)); e=ease(t/D); cam.location=mixv((.16,-2.62,1.52),(-.0,-2.45,1.46),e); aim(cam,(0,-.28,1.16)); cam.data.lens=28
    return up
# 3 mühür iner, 13 yaprak silinir
def s3(sc,cam,D):
    dark(sc,(.035,.03,.028)); root=empty('r'); ev(root,1.3,'#5b6f63'); desk(root); b,m=bey(root,(0,.62,.10),0); paper(root,(0,-.36),0,.62,.42,0); lamp(120,root,(-1.3,-2.3,2.8),1.3,'#ffe2c0',to=(0,.1,1.2)); lamp(40,root,(1.7,-1.6,2.0),.9,'#ffcf9c',to=(0,.2,1.2)); br=mat('brass','#b8862f',.3,.9); wd=mat('sapm','#5a1f14',.4,coat=.5); M=empty('muhur',root); mesh('mb',*lathe([(.052,0),(.056,.01),(.050,.035),(.026,.05)],32),br,M); mesh('ms',*lathe([(.022,.045),(.018,.075),(.026,.11),(.030,.14),(.018,.165),(.001,.17)],28),wd,M)
    iz=empty('iz',root,(0,-.36,.911)); r=mat('muh','#a3141a',.6); torus((0,0,0),.050,.0045,r,iz,n=40,k=6); torus((0,0,0),.036,.0025,r,iz,n=40,k=6); [sph((.018*math.cos(a),.018*math.sin(a),0),(.013,.005,.0022),r,iz,seg=10,rot=(0,0,a)) for a in [i*pi/3 for i in range(6)]]
    C=[]; n1=7
    for i in range(13): row=i>=n1; k=i-n1 if row else i; N=6 if row else 7; x=(k-(N-1)/2)*.128; C.append((yaprak(root,SS[i+1],.112,.06),V((x,-.60-.15*row,1.062)),i))
    T1=D*.44; rr=random.Random(5); R=[(rr.uniform(-1,1),rr.uniform(.7,1.3),rr.uniform(-1,1)) for _ in C]
    def up(t):
        z=.30*(1-fr(t,.05,.4))+.0; h=.20*fr(t,.15,.6); dn=max(0,min(1,(t-T1+.13)/.13)); lift=.16*fr(t,T1+.45,T1+.85); mz=.912+(h*(1-dn*dn))+lift+.05; M.location=(0,-.36+.05*lift*5,mz-.05); W=V((-.02,-.30+.05*lift*5,mz+.10)); arm2(b,m,-1,W+V((-.02,.035,.03)),(.25,-1,-.55),(-.2,-.3,1),1.0,(-.9,.2,.9)); arm2(b,m,1,(.27,-.12,.985),(-.3,-1,-.08),(0,0,1),.2,(.9,.3,.9)); iz.hide_render=False; [setattr(c,'hide_render',t<T1) for c in iz.children]
        im=math.exp(-7*(t-T1)) if t>T1 else 0; m.t.rotation_euler=(.20+.05*dn,0,0); 
        for (o,p,i),(rx,ry,rz) in zip(C,R):
            q=max(0,t-(T1+.06+.035*i)); s=max(0,1-q/.95); o.scale=(max(1e-3,min(1,s*1.6)),)*3; o.hide_render=s<=0; u=1-math.exp(-2.6*q); o.location=p+V((rx*.55*u,-.35*u,(.95*u+.02*im*math.sin(i*2)))); o.rotation_euler=(-.16+q*(5*ry),q*4*rx,q*4.5*rz)
        w=fr(t,T1+.35,T1+.7); m.head.o.rotation_euler=(.26-.26*w,0,.05*w); m.head.look(.0,.16*(1-w)-.10*w); m.head.face(.2+.8*w,.9*(1-w),.10+.5*w); m.head.blink(.30*(1-w)+.08+.8*bump_(t,T1+.03,.09),.3*w); e=ease(t/D); cam.location=mixv((0,-2.42,1.78),(0,-2.18,1.70),e)+V((0,0,.012*im*math.sin(t*70))); aim(cam,mixv((0,-.1,1.10),(0,-.1,1.20),e)); cam.data.lens=28
    return up
# 4 Şubat tahtası: 16–28 düşer; kâtip hediyesiyle kalakalır
def s4(sc,cam,D):
    dark(sc,(.04,.036,.036)); root=empty('r'); ev(root,1.3,'#6a5a3c'); W_=1.32; bm=mat('tahtab','#3f2415',.5,var=.35,vs=3,bump=.25,bs=14,coat=.3); box((0,1.16,2.02),(W_+.10,.06,.98),bm,root,bev=.015); g=mat('trimk','#d9a441',.34,.85,bump=.2,bs=60); [box((0,1.12,2.02+s*.475),(W_+.10,.02,.022),g,root) for s in(-1,1)]; [box((s*(W_/2+.04),1.12,2.02),(.022,.02,.96),g,root) for s in(-1,1)]; pm=mat('kare','#efe3c6',.75,var=.08,vs=5); rm=mat('kareb','#b3231f',.6); dm=mat('rakam','#1d120c',.6); wm=mat('rakamb','#fff3da',.6); K=[]; rr=random.Random(9)
    for n in range(1,29):
        c,r=(n-1)%7,(n-1)//7; e=empty('kr',root,(-W_/2+.095+c*.1885,1.10,2.36-r*.225)); e.rotation_mode='XYZ'; box((0,0,0),(.168,.022,.200),rm if n==20 else pm,e,bev=.006); d=digit(e,n,.105,wm if n==20 else dm,.05); d.rotation_quaternion=Qn((1,0,0),pi/2); d.location=(0,-.014,0); K.append((n,e,V(e.location),rr.uniform(-1,1),rr.uniform(-1,1)))
    b,m=bey(root,(.0,-.30,-.30),0); ku=bagli_kutu(m.t,.24); lamp(120,root,(-1.4,-2.2,3.0),1.3,'#ffe2c0',to=(0,.6,1.7)); lamp(45,root,(1.8,-1.6,2.2),.9,'#ffcf9c',to=(0,.2,1.5)); S={n:.35+.045*((n*5)%13) for n in range(16,29)}; S[20]=D*.55
    def up(t):
        for n,e,p,a,c in K:
            if n<16: continue
            q=max(0,t-S[n]); sw=fr(t,S[n]-.35,S[n])*(1 if n==20 else .3); e.location=p+V((a*.25*q,-.55*min(q,1)-.10*(q>0),-2.6*q*q)); e.rotation_euler=(-3.0*q*(1+.4*c),a*2.2*q+(.10*math.sin(t*30)*sw if q==0 else 0),0)
        w=fr(t,D*.60,D*.78); u=fr(t,.0,.3)*(1-w); hz=.24-.05*w; [m.arm(sx,(sx*.135,-.30,hz+.07),(-sx*.55,-.8,.05),(sx*.8,-.1,.4),.35,(sx*.9,.1,-.5)) for sx in(-1,1)]; ku.location=(0,-.385,hz-.02); ku.rotation_euler=(.05,0,.10*math.sin(t*1.4)); m.t.rotation_euler=(.02+.05*w,0,0)
        m.head.o.rotation_euler=(-.34*u+.10*w,.06*u,.42*u); m.head.look(.24*u,-.26*u+.02*w); m.head.face(.9*u+.5*w,.0+.9*w*0,.6*u+.12*w); [setattr(br,'rotation_euler',(0,sx*(.42*w-.12*u),0)) for br,sx in zip(m.head.brow,(-1,1))]; m.head.blink(.05*u+.30*w+.8*bump_(t,D*.62,.09),.5*u); e=ease(t/D); cam.location=mixv((.0,-3.10,1.80),(.0,-2.92,1.76),e); aim(cam,mixv((0,.3,1.62),(0,.3,1.56),e)); cam.data.lens=28
    return up
# 5 on iki ay = on iki mum; son ikisi söner
def s5(sc,cam,D):
    dark(sc,(.012,.013,.02)); root=empty('r'); ev(root,1.7,'#2f3f55'); w=mat('desk','#5a3318',.5,var=.45,vs=2.2,bump=.3,bs=9,coat=.25); box((0,.05,.86),(1.5,2.9,.08),w,root,bev=.01); br=mat('brass','#b8862f',.3,.9); wx=mat('wax','#f0dfb8',.4,sub=.4); fm=glow('cf','#ffb040',20); C=[]; m0=gold(); P=[]
    for i in range(12): r=i//3; c=i%3; P.append(V(((c-1)*.30,1.05-.50*r,.90)))
    for i,p in enumerate(P):
        o=empty('c',root,p); mesh('cb',*lathe([(.075,0),(.075,.012),(.028,.03),(.02,.07),(.042,.09),(.038,.098)],28),br,o); h=.17-.012*((i*7)%4); cyl((0,0,.09),.021,h,wx,o,n=18); f=sph((0,0,.09+h+.045),(.0125,.0125,.040),fm,o); f.visible_shadow=False; hl=sph((0,.0,.09+h+.042),(.0,.0,.0),fm,o); d=digit(o,i+1,.085,isilti(),.08); d.rotation_quaternion=Qn((1,0,0),pi/2-.35); d.location=(0,-.10,.036); C.append((o,f,h))
    L=[light('POINT',(x,y,1.42),e,'#ff9c4a',.05,root) for x,y,e in((-.2,.9,14),(.2,.3,14),(-.2,-.1,10),(.15,-.52,9))]; lamp(22,root,(-1.5,-2.2,2.4),1.0,'#8fa8ff',to=(0,.2,1)); b,m=bey(root,(.0,1.50,.0),0); T=(D*.34,D*.52); S=[smoke(root,tuple(P[k]+V((0,0,.09+C[k][2]+.02)))) for k in(10,11)]; lamp(30,root,(.8,-.5,2.3),.6,'#ffc890',to=(0,1.4,1.5))
    def up(t):
        for i,(o,f,h) in enumerate(C):
            q=MN.noise(V((t*5,i*3.1,0))); k=1
            if i>=10: k=1-fr(t,T[i-10]-.10,T[i-10]+.02); 
            f.scale=(.0125*(k+.001),.0125*(k+.001),.040*(1+.18*q)*k+.0001); f.rotation_euler=(.12*q,(.12*q)+(.9*fr(t,T[i-10]-.28,T[i-10]) if i>=10 else 0),0); f.hide_render=k<.03
        L[3].data.energy=9*(1-.45*fr(t,T[0],T[0]+.1)-.4*fr(t,T[1],T[1]+.1)); [s(t,a) for s,a in zip(S,T)]; w=fr(t,T[0],T[0]+.25); rahat(m,-1); rahat(m,1); m.t.rotation_euler=(.06,0,0); m.head.o.rotation_euler=(.18,0,-.12+.24*w*fr(t,T[1]-.1,T[1]+.2)); m.head.look(0,.18); m.head.face(.4+.8*w,0,.1+.65*w); m.head.blink(.22-.18*w+.8*bump_(t,T[1]+.05,.09),.5*w); e=ease(t/D); cam.location=mixv((.0,-2.10,2.02),(.0,-1.92,1.90),e); aim(cam,mixv((0,.42,1.10),(0,.30,1.10),e)); cam.data.lens=27
    return up
# 6 karlı İstanbul gecesi: 31 → 1
def s6(sc,cam,D):
    root=empty('r'); world(sc,True,1.5); HAZE.update(col=(.05,.08,.16),H=420.0); sn=mat('karm','#dfe8f6',.8,var=.06,vs=3,bump=.5,bs=14,sub=.1); se,an=sea(4,900,-14); [mosque(root,(x,y,-12),s,mn) for x,y,s,mn in((-30,118,1.0,4),(34,150,1.1,4),(6,190,1.2,2))]; r=random.Random(3); hw=[mat('hk%d'%i,c,.9,haze=True) for i,c in enumerate(('#4a3a34','#5a4a3c','#3d3a40'))]; sm=mat('karc','#c9d6ec',.9,haze=True); wn=glow('pen6','#ffb055',2.4)
    for i in range(70):
        x=r.uniform(-62,62); y=r.uniform(62,112); z=-13+(y-62)*.10; h=r.uniform(4,8); w=r.uniform(4,7); box((x,y,z+h/2),(w,6,h),hw[i%3],root); mesh('rk',*rings([[V((a*(w/2+.5),q*3.5,0)) for a,q in((-1,-1),(1,-1),(1,1),(-1,1))],[V((a*w*.2,0,1.9)) for a,q in((-1,-1),(1,-1),(1,1),(-1,1))]]),sm,root,smooth=False).location=(x,y,z+h); (box((x+r.uniform(-1,1),y-3.05,z+h*.55),(.8,.1,1.3),wn,root) if r.random()<.6 else None)
    vs=[];n,k=70,20; H=lambda x,y:.955+.05*MN.noise(V((x*2.2,y*2.2,1)))+.03*MN.noise(V((x*6,y*6,4)))
    for j in range(k+1):
        for i in range(n+1): x=lerp(-1.8,1.8,i/n); y=lerp(-1.0,.65,j/k); vs.append((x,y,H(x,y)-.5*max(0,(y-.35)/.3)**2-.9*max(0,(-.55-y)/.45)**2))
    mesh('karl',vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(k) for i in range(n)],sn,root); T=Takvim(root,(0,-.02,1.52),1.55,['k31','o1'],'#6e1420',True); mesh('kt',*tube([(-.27,-.02,1.50+.522),(-.1,-.02,1.50+.545),(.08,-.02,1.50+.540),(.27,-.02,1.50+.522)],[.02,.045,.045,.02],12,24,flat=.7),sn,root); U=Ucan(root,'k31',1.55,8); G=Glint(root,6,7,.17); K=Kar(root,170,(-1.7,1.7),(-1.3,3.5),(.3,3.3),.013); lamp(80,root,(-1.3,-2.6,2.6),1.0,'#ffe0b8',to=(0,0,1.5)); T1=D*.50
    def up(t):
        an(t); K.at(t); T.show(int(t>=T1)); U.at((0,-.11,1.775),t-T1,(0,-1.2,.45),.4,1.6); q=t-T1; T.o.rotation_euler=(-.06,.012*math.sin(t*48)*fr(t,T1-.35,T1)*(1 if t<T1 else 0),0); T.o.scale=(1.55*(1+.05*math.exp(-6*q)*(q>0)),)*3; G.at(t,[V((x,-.20,1.45+z)) for x,z in((.15,.18),(-.16,.05),(.05,-.2),(.22,.38),(-.22,.36))],cam,fr(t,T1,T1+.2)); e=ease(t/D); cam.location=mixv((.25,-2.75,1.62),(0,-2.40,1.56),e); aim(cam,mixv((0,0,1.62),(0,0,1.54),e)); cam.data.lens=28
    return up
# 7 kâtip yeni takvimi duvara asar: 1918
def s7(sc,cam,D):
    dark(sc,(.04,.038,.045)); root=empty('r'); ev(root,1.3,'#4d6a72'); pencere(root,.88,1.22,1.85,.80,1.25); K=Kar(root,34,(.50,1.26),(1.10,1.12),(1.25,2.45),.011); T=Takvim(root,(-.34,1.16,1.86),1.45,['o1']); d=digit(root,'1918',.19,isilti(),.10); d.location=(-.34,1.13,2.52); d.rotation_quaternion=Qn((1,0,0),pi/2); b,m=bey(root,(.36,.42,-.02),-.10); G=Glint(root,5,9,.14); lamp(120,root,(-1.4,-2.2,2.9),1.3,'#ffe2c0',to=(-.1,.8,1.7)); lamp(45,root,(1.6,-1.7,2.0),.9,'#ffcf9c',to=(.2,.4,1.4)); T1=D*.40
    def up(t):
        K.at(t); q=fr(t,.0,T1); T.o.location=mixv((-.30,.78,1.74),(-.34,1.16,1.86),q); w=fr(t,T1+.12,T1+.55); h=V((-.03,.70,1.74)).lerp(V((-.06,1.0,1.80)),q); arm2(b,m,-1,h.lerp(V((.16,.18,1.12)),w),V((-.8,.5,.2)).lerp(V((-.1,-.4,-1)),w),V((.2,-.6,.8)).lerp(V((-1,0,.1)),w),.5,(-.4,-.5,-.6) if w<.5 else (-.9,.2,-.3)); rahat(m,1); m.t.rotation_euler=(-.02*(1-w),0,.40*(1-w)); d.scale=(.19*(1e-3+ease((t-T1)/.25)*(1+.25*bump_(t,T1+.25,.15))),)*3; b.rotation_euler.z=-.10-.25*(1-w)
        m.head.o.rotation_euler=(-.10*(1-w)+.02*w,0,-.55*(1-w)-.05*w); m.head.look(-.22*(1-w),-.12*(1-w)); m.head.face(.4+.5*w,0,.1+.30*w); m.head.blink(.16+.8*bump_(t,T1+.35,.09)+.8*bump_(t,D*.85,.08),0); G.at(t,[V((-.34+x,1.0,1.86+z)) for x,z in((.18,.15),(-.2,.05),(.05,-.2),(.15,.66),(-.2,.62))],cam,fr(t,T1,T1+.2)); e=ease(t/D); cam.location=mixv((.05,-2.35,1.72),(.02,-2.10,1.74),e); aim(cam,mixv((.02,.8,1.68),(.0,.8,1.72),e)); cam.data.lens=28
    return up
# 8 son soru: biri üzgün, biri sevinçli
def s8(sc,cam,D):
    dark(sc,(.04,.038,.04)); root=empty('r'); ev(root,1.3,'#5b6f63'); Takvim(root,(0,1.16,2.12),1.05,['m1']); b,m=bey(root,(-.40,-.30,0),.34); b2,m2=bey(root,(.40,-.36,0),-.34,'#4a2a24','#8b8076','#c08a62'); ku=bagli_kutu(m.t,.22); lamp(125,root,(-1.5,-2.8,2.9),1.4,'#ffe2c0',to=(0,-.2,1.3)); lamp(50,root,(1.8,-2.2,2.1),.9,'#ffcf9c',to=(.2,-.3,1.3)); T1=D*.50
    def up(t):
        q=fr(t,T1,T1+.35); g=fr(t,.2,.6)*(1-q); [m.arm(sx,(sx*.125,-.30,.27),(-sx*.55,-.8,.05),(sx*.8,-.1,.4),.35,(sx*.9,.1,-.5)) for sx in(-1,1)]; ku.location=(0,-.375,.18); m.t.rotation_euler=(.07+.01*math.sin(t*2),0,0); m.head.o.rotation_euler=(.12*(1-q)+.05,.05,.30*g-.32*q); m.head.look(.14*g,.05*(1-q)); m.head.face(.1,0,.06+.15*q); [setattr(x,'rotation_euler',(0,sx*.45,0)) for x,sx in zip(m.head.brow,(-1,1))]; m.head.blink(.36-.10*q+.7*bump_(t,T1-.1,.08),0)
        j=.018*abs(math.sin(t*6.0)); b2.location.z=.86+j*(.6+.4*g); h=.03*math.sin(t*12); m2.arm(1,(.23,-.24,.72+h),(.05,-.2,1),(0,1,.2),.15,(1.1,.1,-.4)); m2.arm(-1,(-.17,-.27,.40),(.3,-.9,.35),(-.5,0,.8),.3,(-.9,.1,-.4)); m2.head.o.rotation_euler=(-.04,.06*math.sin(t*3),-.26*g+.32*q); m2.head.look(-.12*g,0); m2.head.face(1.0,0,.55+.25*math.sin(t*8)*.5); m2.head.blink(.26+.7*bump_(t,T1+.1,.08),.1)
        e=ease(t/D); cam.location=mixv((0,-3.55,1.62),(0,-3.30,1.62),e); aim(cam,mixv((0,-.2,1.42),(0,-.2,1.46),e)); cam.data.lens=28
    return up
ALL=dict(s0=s0,s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6,s7=s7,s8=s8); ALL={k:gizli_isik(f) for k,f in ALL.items()}; _k['ALL']=ALL
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
