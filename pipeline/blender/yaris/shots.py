# shots.py — "Sadrazam ile celladın yarışı" sahneleri (özgün 3B; kişiler temsilî)
from tk import *; from kshots import __dict__ as _k; from croc import sunset,Water,farshore,kayik
def kostum(kind):
    if kind=='sad': recol(kaf='#1f6b4a',sash='#d9a441',hair='#3a2c22',skin='#c98f68',boot='#7a2417',salvar='#8d2a22',turb='#f4eedf',capm='#9c2018')
    else: recol(kaf='#27365f',sash='#b8862f',hair='#15100d',skin='#b57c56',boot='#17110e',salvar='#1b2238',turb='#8e1a1c',capm='#8e1a1c')
def kisi(par,kind,loc=(0,0,0),rot=0,etek=False):
    """sad: sadrazam (büyük beyaz sarık, kürk yaka) · bos: bostancıbaşı (kırmızı uzun barata)"""
    kostum(kind); b=empty('st',par,(loc[0],loc[1],loc[2]+.86)); b.rotation_euler.z=rot; m=Man(b,1.22); H=m.head.o; M=m.M
    if kind=='sad':
        rn=random.Random(3); [torus((0,.012,.150+.030*i),.168-.013*i,.036,M['turb'],H,(rn.uniform(-.14,.14),rn.uniform(-.14,.14),0),48,10) for i in range(4)]; sph((0,.012,.235),(.125,.125,.085),M['turb'],H,seg=30); mesh('uc',*lathe([(.075,.0),(.07,.06),(.05,.10),(.001,.115)],30),mat('ucr','#9c2018',.7),H).location=(0,.012,.285)
        f=mat('kurkk','#5a3a20',.95,var=.45,vs=25,bump=1,bs=60); mesh('fr',*tube([(-.075,-.150,.30),(-.105,-.135,.46),(-.135,-.03,.585),(-.07,.085,.63),(.07,.085,.63),(.135,-.03,.585),(.105,-.135,.46),(.075,-.150,.30)],[.026,.042,.050,.050,.050,.050,.042,.026],12,36),f,m.t)
    else:
        for o in list(H.children):
            if o.type=='MESH' and (o.name.startswith('beard') or o.name.startswith('cap') or (o.name.startswith('t') and o.data.materials and o.data.materials[0]==M['turb'])): o.hide_render=True
        torus((0,.022,.060),.106,.020,M['hair'],H,(-.36,0,0),56,12); sph((0,.052,.022),(.113,.092,.098),M['hair'],H,seg=28); k=mat('barata','#a3201e',.85,var=.15,vs=6,bump=.3,bs=60,sheen=.5); mesh('br',*tube([(0,.016,.062),(0,.022,.14),(0,.030,.25),(.012,.055,.36),(.045,.12,.42),(.075,.20,.385),(.085,.235,.32)],[.123,.118,.100,.082,.068,.050,.020],28,40),k,H); mesh('bb',*tube([V((.124*math.cos(a),.016+.124*math.sin(a),.074)) for a in [2*pi*i/40 for i in range(41)]],.016,10),mat('trimk','#d9a441',.34,.85,bump=.2,bs=60),H)
    if etek:
        [m.leg(sx,(sx*.14,.02,-.80),(sx*.3,-2,0),(sx*.25,-1,-.1),skirt=False) for sx in(-1,1)]; [setattr(o,'hide_render',True) for o in b.children_recursive if o.name.startswith('sal')]; mk=mesh('hem',*lathe([(.33,-.74),(.29,-.4),(.225,0),(.2,.1)],60,lambda a,z:(1+.05*max(0,-z)*2*math.sin(11*a),.8+.05*max(0,-z)*2*math.sin(11*a)),cap=False),M['kaf'],b); mk.modifiers.new('s','SOLIDIFY').thickness=.012
    return b,m
def etek(m):   # koşarken iki bacağı saran dalgalı uzun etek (yatay kesit: iki dairenin zarfı)
    if not hasattr(m,'ph'): return
    n=56; R=[[V((rx*math.cos(2*pi*i/56),ry*math.sin(2*pi*i/56),z)) for i in range(56)] for z,rx,ry in((.15,.178,.138),(.08,.196,.152),(.03,.212,.166))]; L=[]
    for sx in(-1,1): h=V((sx*.085,0,-.03)); a=V(m.ank[sx]); k=ik(V((sx*.105,0,0)),a,.43,.43,m.pol[sx]); L.append((h,k,a))
    for j in range(15):
        f=j/14; g=f*1.62; C=[(h.lerp(k,g) if g<1 else k.lerp(a,g-1)) for h,k,a in L]; d=V((C[1].x-C[0].x,C[1].y-C[0].y,0)); l=d.length+1e-4; rad=lerp(.138,.180,ease(f/.35)) if f<.35 else lerp(.180,.192,(f-.35)/.65)
        ring=[]
        for i in range(n):
            q=2*pi*i/n; u=V((math.cos(q),math.sin(q),0)); w=ease(.5+u.dot(d)/l*1.1); c=C[0].lerp(C[1],w); fl=1+f*(.07*math.sin(7*q+m.ph*2*pi*1.0)+.05*math.sin(13*q)); ring.append(V((c.x,c.y,c.z))+V((u.x*rad*fl*(1.0+.15*(1-f)),u.y*rad*fl,.012*f*math.sin(5*q+m.ph*12))))
        R.append(ring)
    m._d('etk',rings(R,cap=False),m.M['kaf'],m.t.parent); m._d('etb',tube(R[-1]+[R[-1][0]],.0125,8),m.M['trim'],m.t.parent)
def bacak(m,sx,A,pole,toe):
    if not hasattr(m,'ank'): m.ank={}; m.pol={}; m.ph=0
    m.ank[sx]=V(A); m.pol[sx]=pole; m.leg(sx,A,pole,toe,skirt=False); key='sal'+('R' if sx<0 else 'L'); m.dyn[key].hide_render=True; A=V(A); k=ik(V((sx*.105,0,0)),A,.43,.43,pole); m._d('shn'+key,tube([k.lerp(A,.25),k.lerp(A,.5),k.lerp(A,.8)],[.072,.074,.066],18,8),m.M['salvar'],m.o)
def kos(b,m,t,sp=1.5,ph=0,lean=.22,arms=(1,1),z0=.86):
    """koşu döngüsü: sp devir/sn"""
    w=t*sp+ph; b.location.z=z0-.035+.055*abs(math.sin(2*pi*w))
    for sx,o in((-1,0),(1,.5)):
        u=(w+o)%1
        if u<.42: q=u/.42; y=lerp(-.36,.42,q); z=-.80+.03*abs(q-.5)*2-(b.location.z-z0+.035)*.9; toe=(sx*.1,-1,-.25-.5*max(0,q-.6))
        else: q=(u-.42)/.58; y=lerp(.42,-.36,ease(q)); z=-.80+.42*math.sin(pi*min(1,q*1.08))**.9; toe=(sx*.1,-.65-.35*q,-1+1.25*q)
        bacak(m,sx,(sx*.115,y,z),(sx*.16,-3,-.1),toe)
        s=math.sin(2*pi*(w+o)+.6)
        if arms[(sx+1)//2]: m.arm(sx,(sx*(.25-.05*s),-.16-.24*s,.30+.12*s),(-sx*.25,-.75,.65),(sx*.9,-.1,.35),1.35,(sx*.9,.7,-.2))
    m.ph=w; etek(m); m.t.rotation_euler=(lean+.03*math.sin(4*pi*w),.03*math.sin(2*pi*w),.09*math.sin(2*pi*w)); return w
class Toz:
    def __init__(s,root,n,seed=1):
        r=random.Random(seed); m=mat('toz','#b9a27c',1,var=.2,vs=3,haze=True); s.o=[(sph((0,0,-9),1,m,root,seg=10),[r.random() for _ in range(5)]) for _ in range(n)]
    def at(s,t,x,yf,life=.55):   # yf(t): koşanın y'si
        for o,q in s.o:
            u=(t/life+q[0])%1; t0=t-u*life
            if t0<-.6: o.location=(0,0,-9); continue
            k=.018+.05*u*q[1]; o.location=(x+(q[2]-.5)*.5,yf(t0)+.25+.25*(q[3]-.5),.03+.20*u*q[4]); o.scale=(k*(1-u)**.5+1e-4,)*3
def parkur(root):
    garden(root); r=random.Random(12); hm=mat('cit','#3f6a26',.9,var=.5,vs=3,bump=1,bs=9,haze=True); [sph((sx*(1.55+.05*r.random()),y*.5,.16),(.24,.34,.27*r.uniform(.8,1.15)),hm,root,seg=10) for y in range(2,74) for sx in(-1,1)]
def kupa(par,kind,s=1.0):   # şerbet kâsesi: ayaklı, dolu; taban (0,0,0)
    e=empty('kp',par); e.scale=(s,)*3; c,l=(('#f3efe4','#fffaf0') if kind=='b' else ('#a8101c','#d4141f')); g=mat('trimk','#d9a441',.34,.85,bump=.2,bs=60); m=mat('kupa'+kind,c,.10,coat=1,emit=c,es=.10 if kind=='b' else .22); mesh('k1',*lathe([(.036,0),(.034,.006),(.012,.016),(.010,.034),(.024,.044),(.046,.064),(.054,.092),(.052,.110),(.047,.110),(.047,.100)],40,cap=False),m,e); torus((0,0,.110),.0495,.0035,g,e,n=40,k=8); torus((0,0,.034),.012,.004,g,e,n=20,k=6); mesh('sv',*lathe([(.048,.098),(.03,.0985),(.001,.099)],36,cap=False),mat('serb'+kind,l,.05,coat=1,emit=l,es=.25),e); return e
def tepsi(par): 
    e=empty('tp',par); g=mat('trimk','#d9a441',.34,.85,bump=.2,bs=60); mesh('tp',*lathe([(.001,0),(.19,0),(.215,.014),(.222,.030),(.214,.030),(.206,.016),(.185,.008),(.001,.008)],56),g,e); [sph((.165*math.cos(a),.165*math.sin(a),.009),(.012,.012,.003),mat('tpt','#8a5a1e',.4,.8),e,seg=10) for a in [i*pi/10 for i in range(20)]]; return e
def salon(root): dark(sc_[0],(.03,.028,.035)); tiles(root,-3,3,1.75,0,3.6); box((0,-1,-.03),(8,8,.06),mat('hali','#6a1c22',.95,var=.35,vs=3,bump=.4,bs=30),root)
sc_=[None]
V0=4.3
# 0 kanca: sadrazam kameraya doğru koşar, bostancıbaşı arkasında yetişir
def s0(sc,cam,D):
    morning(sc,1.0,3.2,1.9); root=empty('r'); parkur(root); b,m=kisi(root,'sad'); b2,m2=kisi(root,'bos'); lp=lamp(120,None,(0,0,0),1.6,'#ffe9cf'); Y=lambda t:31-V0*t; Y2=lambda t:Y(t)+lerp(2.5,1.45,ease(t/D))
    def up(t):
        x,x2=-.17,.36; b.location.x=x; b.location.y=Y(t); b2.location.x=x2; b2.location.y=Y2(t); kos(b,m,t,1.75,.1,.20); r=fr(t,D*.45,D*.70); kos(b2,m2,t,1.65,.45,.30,(0 if r>0 else 1,1))
        if r>0: m2.arm(-1,V((-.27,-.24,.34)).lerp(V((-.24,-.52,.60)),r),(0,-1,.12),(-.3,0,1),lerp(1.2,.25,r),(-.9,.3,-.2))
        g=bump_(t,D*.52,.42); m.head.o.rotation_euler=(-.12,0,.62*min(1,g*1.4)); m.head.look(.35*min(1,g*1.5),-.03); m.head.face(1.0,.1,.65+.3*math.sin(t*11)); m.head.blink(.0+.8*bump_(t,D*.80,.07),.6); m2.head.o.rotation_euler=(-.24,0,-.06); m2.head.look(-.05,-.06); m2.head.face(-.1,1.0,.25); m2.head.blink(.22,0)
        e=ease(t/D); sh=.012*math.sin(t*21); cam.location=(lerp(.35,.02,e)+sh,Y(t)-lerp(2.75,2.15,e),lerp(1.12,1.32,e)+.01*math.sin(t*27)); aim(cam,(lerp(.10,.04,e),Y(t),lerp(1.17,1.22,e))); cam.data.lens=27; lp.location=(-1.6,Y(t)-2.6,2.9); aim(lp,(0,Y(t),1.3))
    return up
# 1 yakın plan: korku; bostancı omzunun arkasında
def s1(sc,cam,D):
    morning(sc,1.0,3.2,1.9); root=empty('r'); parkur(root); b,m=kisi(root,'sad'); b2,m2=kisi(root,'bos'); lp=lamp(80,None,(0,0,0),1.2,'#ffe9cf'); Y=lambda t:27-V0*t; tm=mat('ter','#dfeefa',.05,coat=1,emit='#dfeefa',es=.3); TR=[(sph((0,0,-9),.007,tm,root,seg=10),i) for i in range(7)]; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.4
    def up(t):
        b.location.x=.02; b.location.y=Y(t); b2.location.x=.74; b2.location.y=Y(t)+lerp(1.60,1.05,t/D); kos(b,m,t,1.75,.3,.16); kos(b2,m2,t,1.65,.7,.28); g=fr(t,.35,.6)*(1-fr(t,D*.52,D*.66)); m.head.o.rotation_euler=(-.10,.04*math.sin(t*11),.75*g); m.head.look(.16*g,-.02); m.head.face(1.1,.0,.45+.35*abs(math.sin(t*5.5))); m.head.blink(.8*bump_(t,D*.60,.07),.7); m2.head.o.rotation_euler=(-.22,0,-.12); m2.head.look(-.1,-.05); m2.head.face(.0,1.0,.15); m2.head.blink(.2,0)
        for o,i in TR: u=(t*1.9+i/7)%1; sx=(-1,1)[i%2]; o.location=(b.location.x+sx*(.13+.16*u),Y(t)-.12+.55*u,1.78+.14*math.sin(pi*u)-.10*u-.02*(i%3)); o.scale=(.007*(1-u*.5),)*2+(.012*(1-u*.5),)
        e=ease(t/D); cam.location=(lerp(-.22,-.16,e),Y(t)-lerp(1.48,1.28,e),1.52+.008*math.sin(t*24)); aim(cam,(.13,Y(t)+.1,1.53)); cam.data.lens=29; cam.data.dof.focus_distance=(cam.location-V((b.location.x,Y(t)-.12,1.6))).length; lp.location=(-1.3,Y(t)-2.0,2.6); aim(lp,(0,Y(t),1.5))
    return up
# 2 tepside iki şerbet: beyaz af, kırmızı ölüm
def s2(sc,cam,D):
    sc_[0]=sc; root=empty('r'); salon(root); b,m=kisi(root,'bos',(0,.45,0),0,True); tp=tepsi(root); w=kupa(root,'b',1.35); k=kupa(root,'k',1.35); lamp(115,root,(-1.4,-2.3,2.9),1.3,'#ffe2c0',to=(0,.2,1.3)); lamp(45,root,(1.7,-1.7,2.1),.9,'#ffcf9c',to=(0,.2,1.2)); P=light('POINT',(0,0,0),1,'#fff6e6',.05,root); G=Glint(root,3,4,.07); T1,T2=D*.487,D*.682
    def up(t):
        q=fr(t,0,.5); z=lerp(1.02,1.13,q); y=.45-.42; tp.location=(0,y,z); [m.arm(sx,(sx*.215,-.36,z-.86+.0),(-sx*.35,-1,.05),(sx*.2,.0,-1) if 0 else (sx*.7,0,.7),.35,(sx*.9,.2,-.6)) for sx in(-1,1)]; a=fr(t,T1-.1,T1+.2)*(1-fr(t,T2-.15,T2+.05)); r=fr(t,T2-.05,T2+.30); w.location=(-.095,y-.02-.05*a,z+.010+.055*a); k.location=(.095-.07*r,y-.02-.16*r,z+.010+.10*r); k.scale=(1.35*(1+.22*r),)*3; P.data.energy=.1+2.2*a+2.6*r; P.data.color=lin('#fff6e6') if a>=r else lin('#ff5040'); P.location=V((-.095,y-.25,z+.30)).lerp(V((.03,y-.42,z+.34)),r)
        G.at(t,[w.location+V(v) for v in((.05,-.07,.15),(-.05,-.07,.10),(.0,-.08,.17))],cam,a); m.head.o.rotation_euler=(.14*(1-r)-.02*r,0,.0); m.head.look(-.18*a+.05*r,.14*(1-r)); m.head.face(-.1,.75+.25*r,.02); m.head.blink(.30+.6*bump_(t,T1-.35,.09),0); e=ease(t/D); cam.location=mixv((.0,-1.62,1.62),(.02,-1.30,1.50),e); aim(cam,mixv((0,.1,1.33),(.01,.1,1.33),e)); cam.data.lens=28
    return up
# 3 kırmızı gelir: kâse düşer, sadrazam fırlar
def s3(sc,cam,D):
    sc_[0]=sc; root=empty('r'); salon(root); b,m=kisi(root,'sad',(0,.25,0)); k=kupa(root,'k',1.35); lamp(120,root,(-1.4,-2.3,2.9),1.3,'#ffe2c0',to=(0,.2,1.3)); lamp(45,root,(1.7,-1.7,2.1),.9,'#ffcf9c',to=(0,.2,1.2)); P=light('POINT',(0,-.35,1.28),2.2,'#ff4a3a',.05,root); T1=D*.46; T2=D*.74; r=random.Random(4); dm=mat('damla','#c4121c',.08,coat=1); DR=[(sph((0,0,-9),.010,dm,root,seg=10),[r.random() for _ in range(4)]) for _ in range(46)]
    def up(t):
        f=max(0,t-T1); u=fr(t,.1,T1*.8); z=1.16; k.location=(.0+.02*f,.25-.40-.10*f,z+.055-2.6*f*f+.10*f); k.rotation_euler=(1.9*f,.9*f,0); k.hide_render=False; P.data.energy=2.2*(1-fr(t,T1,T1+.25)); w=fr(t,T1,T1+.22); g=max(0,t-T2)
        for o,q in DR: a=q[0]*6.283; v=V((math.cos(a)*(.3+.6*q[1]),math.sin(a)*(.2+.5*q[1])-.3,.5+1.1*q[2])); p=V((.02,-.17,z+.15))+v*f+V((0,0,-4.9*f*f)); o.location=p if f>0 and p.z>0 else (0,0,-9); o.scale=(.006+.010*q[3],)*3
        if g<=0:
            [bacak(m,sx,(sx*.14,.02,-.80),(sx*.3,-2,0),(sx*.25,-1,-.1)) for sx in(-1,1)]; etek(m); b.location=(0,.25,.86-.05*fr(t,T1+.1,T2)); m.t.rotation_euler=(.06*(1-w)-.10*w,0,0); [m.arm(sx,V((sx*.075,-.385,.36)).lerp(V((sx*.30,-.40,.62)),w),V((-sx*.25,-.6,.55)).lerp(V((sx*.2,-.25,1)),w),V((sx*.9,-.3,.2)).lerp(V((0,1,.2)),w),lerp(.55,.12,w),(sx*.9,.2,-.6)) for sx in(-1,1)]; b.rotation_euler.z=0
        else: b.rotation_euler.z=1.15*fr(t,T2,T2+.22); b.location.x=.25*g+2.6*g*g; b.location.y=.25-.15*g; kos(b,m,t,2.0,.2,.30)
        m.head.o.rotation_euler=(.26*(1-w)*u+.02,0,0); m.head.look(0,.24*(1-w)); m.head.face(.2+1.0*w,.6*(1-w),.05+.95*w); m.head.blink(.22*(1-w)+.8*bump_(t,T1-.25,.08),.8*w); e=ease(t/D); cam.location=mixv((0,-1.55,1.58),(.0,-1.95,1.52),e); aim(cam,mixv((0,.1,1.36),(.05,.1,1.30),e)+V((min(.55,1.0*b.location.x*.55),0,0))); cam.data.lens=28
    return up
# 4 kapı: deniz tarafı; eşiği önce sadrazam geçer
def kapi(root,y,w=1.45,h=2.7,H=5.6,t=1.5,X=9):
    st=stone(); n=36
    for s in(-1,1): box((s*(w+(X-w)/2),y,H/2),(X-w,t,H),st,root)
    vs=[];fs=[]; A=[(-w+2*w*i/n) for i in range(n+1)]; zz=[h+ (H-h)*0 + math.sqrt(max(0,w*w-x*x))*.95-0.0 for x in A]
    for yy in(y-t/2,y+t/2): vs+=[(x,yy,z) for x,z in zip(A,zz)]+[(x,yy,H) for x in A]
    N=n+1
    for i in range(n): fs+=[(i,i+1,N+i+1,N+i),(2*N+i+1,2*N+i,3*N+i,3*N+i+1),(i+1,i,2*N+i,2*N+i+1)]
    mesh('kem',vs,fs,st,root,smooth=False); vo=mat('kemt','#c9b48c',.8,var=.2,vs=4,bump=.3); [box((x_,y-t/2-.03,z_),(.30,.12,.34),vo,root,(0,pi/2-a,0),.02) for a,x_,z_ in [(a,(w+.16)*math.cos(a),h+(w+.16)*.95*math.sin(a)) for a in [pi*i/11 for i in range(12)]]]
    [box((-X+.75*i+.3,y,H+.35),(.45,t,.7),st,root,bev=.02) for i in range(int(2*X/.75))]; [torch(root,(s*(w+.75),y-t/2-.25,1.0),1.4) for s in(-1,1)]; box((0,y-9,-.05),(3.2,24,.12),stone(),root)
def s4(sc,cam,D):
    sunset(sc,1.0,3.4,2.2); HAZE.update(H=260.0); root=empty('r'); G_=9.0; kapi(root,G_); g=mat('grass','#5f8a34',.95,var=.45,vs=1.4,bump=.8,bs=9,haze=True); box((0,-1,-.5),(60,20,1-.02),g,root); se,an=sea(G_+3.4,700,-.55); box((0,G_+2.2,-.35),(18,3.2,.7),stone(),root); farshore(root); ky=kayik(root,(1.5,G_+7.0,-.45),1.3,3,L=6); [cypress(root,(s*(4.0+i*1.5),G_-2.2-i*1.2,0),7+i,i) for i in range(3) for s in(-1,1)]; b,m=kisi(root,'sad',(0,0,0),pi); b2,m2=kisi(root,'bos',(0,0,0),pi); lp=lamp(170,None,(0,0,0),1.8,'#ffd9b0'); v=(G_+1.0)/(D*.86); Y=lambda t:min(-.2+v*t,G_+1.9)
    def up(t):
        an(t); y=Y(t); y2=y-lerp(1.05,1.75,ease(t/D)); b.location.x=-.32; b.location.y=y; b2.location.x=.52; b2.location.y=y2; w=fr(t,D*.60,D*.76); kos(b,m,t,1.75,.1,.22,(1-(w>0),1-(w>0))); kos(b2,m2,t,1.65,.5,.30)
        if w>0: [m.arm(sx,V((sx*.25,-.2,.35)).lerp(V((sx*.30,-.12,.98)),w),(sx*.15,-.2,1),(0,1,.1),.2,(sx*1.2,.1,.3)) for sx in(-1,1)]
        m.head.o.rotation_euler=(-.15,0,0); m2.head.o.rotation_euler=(-.2,0,0); e=ease(t/D); cy=y2-lerp(3.0,3.5,e); cam.location=(lerp(.35,.0,e),cy,lerp(1.95,2.15,e)); aim(cam,(lerp(.15,.05,e),y2+3,lerp(1.35,1.85,e))); cam.data.lens=lerp(27,25,e); lp.location=(-1.2,cy-.3,3.2); aim(lp,(0,y2+.6,1.1))
    return up
# 5 kapıda nefes nefese: kurtuldu
def s5(sc,cam,D):
    morning(sc,.9,2.6,1.7); root=empty('r'); kapi(root,3.0); garden(root); b,m=kisi(root,'sad',(-.28,.0,0)); b2,m2=kisi(root,'bos',(.42,1.05,0),0,True); lamp(120,root,(-1.5,-2.6,2.9),1.4,'#ffe9cf',to=(0,.2,1.3)); d=digit(root,'1822',.40,isilti(),.10); d.rotation_quaternion=Qn((1,0,0),pi/2); d.location=(0,1.9,2.62); T1=D*.46
    def up(t):
        w=fr(t,T1,T1+.45); n=.5+.5*math.sin(t*7.5); [bacak(m,sx,(sx*.17,.02,-.80),(sx*.3,-2,0),(sx*.3,-1,-.1)) for sx in(-1,1)]; etek(m); b.location.z=.86-.015*(1-w); m.t.rotation_euler=(lerp(.62+.03*n,-.04,w),0,0)
        [arm2(b,m,sx,V((-.28+sx*.17,-.20,.72)).lerp(V((-.28+sx*(.05 if sx<0 else .29),-.24 if sx<0 else -.16,1.27 if sx<0 else .84)),w),V((-sx*.1,-.6,-1)).lerp(V((1,-.2,.25)) if sx<0 else V((.1,-.3,-1)),w),V((sx*.4,-1,.4)).lerp(V((-.2,-1,.2)) if sx<0 else V((1,0,.1)),w),.4,(sx*.9,.3,-.2)) for sx in(-1,1)]
        m.head.o.rotation_euler=(lerp(-.30+.03*n,-.08,w),0,.0); m.head.look(0,-.02); m.head.face(.7,0,lerp(.35+.5*n,.38,w)); m.head.blink(lerp(.35,.46,w)+.5*bump_(t,T1,.1),0); m.t.scale=(1,1+.025*n,1)
        q=fr(t,T1+.3,T1+.7); [m2.arm(sx,(sx*.235,-.06,.10),(-sx*.8,-.4,-.3),(sx*.3,-.6,.6),.8,(sx*1.3,.1,.2)) for sx in(-1,1)]; m2.t.rotation_euler=(.05,0,0); m2.head.o.rotation_euler=(.10,0,-.32+.13*math.sin((t-T1)*8)*q*(1-fr(t,T1+1.2,T1+1.5))); m2.head.look(-.12,.05); m2.head.face(.1-.2*q,.7,.05); m2.head.blink(.28+.7*bump_(t,T1+.5,.09),0); s_=ease((t-.12)/.3); d.scale=(.40*(1e-3+s_*(1+.18*bump_(t,.42,.15))),)*3; e=ease(t/D); cam.location=mixv((.08,-2.75,1.42),(.0,-2.45,1.55),e); aim(cam,mixv((.05,.3,1.42),(.05,.3,1.58),e)); cam.data.lens=27
    return up
# 6 son soru: biri beyaz, biri kırmızı şerbetle
def s6(sc,cam,D):
    sc_[0]=sc; root=empty('r'); salon(root); b,m=kisi(root,'sad',(-.40,.0,0),.20,True); b2,m2=kisi(root,'bos',(.40,.0,0),-.20,True); w=kupa(root,'b',1.35); k=kupa(root,'k',1.35); lamp(130,root,(-1.5,-2.8,2.9),1.4,'#ffe2c0',to=(0,0,1.3)); lamp(55,root,(1.8,-2.2,2.1),.9,'#ffcf9c',to=(.2,0,1.3)); G=Glint(root,3,4,.08); T1=D*.50
    def up(t):
        q=fr(t,.15,.45)*(1-fr(t,T1,T1+.3)); u=.5+.5*math.sin(t*2.2); P1=V((-.17,-.40,1.20+.06*q+.008*u)); P2=V((.17,-.40,1.20+.06*fr(t,T1,T1+.3)+.008*(1-u))); w.location=P1; k.location=P2
        for bb,mm,P,sx in((b,m,P1,1),(b2,m2,P2,-1)): arm2(bb,mm,sx,P+V((-sx*.115,.045,.02)),(sx*1,-.35,.05),(-.2*sx,-.9,.35),.95,(sx*.6,.5,-.9)); rahat(mm,-sx)
        g=fr(t,.35,.7)*(1-fr(t,T1+.35,T1+.7)); m.head.o.rotation_euler=(.02,0,.50*g-.20*(1-g)); m.head.look(.22*g,.06); m.head.face(.7,0,.12+.10*g); m.head.blink(.16+.8*bump_(t,T1+.5,.08),.1); m2.head.o.rotation_euler=(.04,0,-.46*g+.20*(1-g)); m2.head.look(-.20*g,.04); m2.head.face(-.05,.9-.4*(1-g),.04); m2.head.blink(.26+.7*bump_(t,T1+.45,.08),0); G.at(t,[w.location+V(v) for v in((.05,-.08,.15),(-.05,-.08,.10),(.0,-.09,.17))],cam,q)
        e=ease(t/D); cam.location=mixv((0,-3.0,1.62),(0,-2.62,1.62),e); aim(cam,mixv((0,0,1.44),(0,0,1.47),e)); cam.data.lens=28
    return up
ALL={f's{i}':globals()[f's{i}'] for i in range(7)}; ALL={k:gizli_isik(f) for k,f in ALL.items()}; _k['ALL']=ALL
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
