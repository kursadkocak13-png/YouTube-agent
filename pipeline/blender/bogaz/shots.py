# shots.py — "Boğaz dondu" sahneleri (özgün 3B; kişiler temsilî). Takım: esir_kral (esir_shots.py) üstüne.
import esir_shots as _E; globals().update({k:v for k,v in vars(_E).items() if not k.startswith('__')})
GOK=(.17,.245,.36)
def kis(sc,col=GOK,H=420.0,sun=2.7,fill=.95,sr=(.95,0,-.75)):   # kapalı kış göğü + yumuşak ışık; çatı ve tepeler karlı
    HAZE.update(col=col,H=H); dark(sc,col)
    for n,c in(('hroof','#e6edf2'),('fhill','#cfd9e0'),('mlead','#d3dce3'),('hwin','#30261f'),('lead','#d3dce3')): mat(n,c,.85,var=.10,vs=.4,haze=True)
    mat('cyp','#2a3a30',.9,var=.5,vs=2,haze=True); mat('mst','#8f8176',.85,haze=True)
    a=light('SUN',(0,0,0),sun,'#ffdcae',.05); a.rotation_euler=sr; b=light('SUN',(0,0,0),fill,'#9dbcff',.9); b.rotation_euler=(.7,0,1.1); return a,b
def karmat(): return mat('karm','#eef3f7',.9,var=.06,vs=3,bump=.25,bs=30,sheen=.3,sub=.05,haze=True)
def buzmat(): return mat('buzm','#8fb3c6',.16,var=.35,vs=.7,bump=.12,bs=5,coat=.7,haze=True)
def buz(root,x=(-9,9),y=(-6,20),seed=3,k=.0,far=True):   # buz düzlemi + rüzgârla birikmiş kar yamaları
    if far: box((0,150,-.36),(1200,420,.7),karmat(),root).location.z=-.40
    box(((x[0]+x[1])/2,(y[0]+y[1])/2,-.05),(x[1]-x[0],y[1]-y[0],.1),buzmat(),root); nx,ny=150,180; vs=[]
    for j in range(ny+1):
        for i in range(nx+1):
            X=lerp(*x,i/nx); Y=lerp(*y,j/ny); h=.085*MN.noise(V((X*.45,Y*.9,seed)))+.030*MN.noise(V((X*1.7,Y*2.6,seed+5)))+.008*MN.noise(V((X*7,Y*7,1)))+k+.10*ease((Y-9)/9); vs.append((X,Y,h))
    mesh('karz',vs,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],karmat(),root)
def serit(P,w,m,par,z=.004):   # yüzeyde ince çatlak şeridi
    vs=[]; n=len(P)
    for i,p in enumerate(P): d=(V(P[min(n-1,i+1)])-V(P[max(0,i-1)])); q=V((-d.y,d.x,0)).normalized()*w*(1-.8*i/n)*(.7+.6*random.Random(i).random()); vs+=[V((p[0],p[1],z))-q,V((p[0],p[1],z))+q]
    return mesh('ctl',vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],m,par,smooth=False)
class Catlak:   # noktadan dallanarak yayılan çatlak
    def __init__(s,par,c,R,n=9,seed=1,w=.016,z=.075,a0=0,a1=2*pi):
        r=random.Random(seed); m=mat('catl','#123243',.35); k=mat('catk','#f7fbff',.5,emit='#dff1ff',es=.25); s.L=[]
        def dal(p,a,L,w,t0,d):
            P=[p]; q=V(p); st=.09; N=max(2,int(L/st))
            for i in range(N): a+=r.uniform(-.42,.42); q=q+V((math.cos(a),math.sin(a),0))*st; P.append(tuple(q)); 
            for i in range(0,N,2): T=t0+i*st; s.L.append((serit(P[i:i+4],w*(1-.7*i/N),m,par,z),serit([(x+.007,y-.007) for x,y,*_ in P[i:i+4]],w*1.5*(1-.7*i/N),k,par,z-.0015),T))
            if d: [dal(P[j],a+r.choice((-1,1))*r.uniform(.5,1.1),L*r.uniform(.3,.5),w*.6,t0+j*st,d-1) for j in r.sample(range(1,N),min(3,N-1))]
        for i in range(n): dal((c[0],c[1],0),a0+(a1-a0)*(i+.5*r.random())/n,R*r.uniform(.6,1.0),w,0,1)
    def at(s,d):   # d: yayılan yarıçap (m)
        for a,b,T in s.L: a.hide_render=b.hide_render=T>=d
def kurk(m,c='#6b5846'):
    f=mat('krk'+c,c,.9,var=.5,vs=25,bump=1,bs=60); mesh('kk',*tube([(-.055,-.185,.22),(-.110,-.175,.38),(-.165,-.085,.555),(-.13,.075,.615),(0,.125,.625),(.13,.075,.615),(.165,-.085,.555),(.110,-.175,.38),(.055,-.185,.22)],[.034,.048,.062,.066,.066,.066,.062,.048,.034],14,44),f,m.t)
def adam(par,loc=(0,0,0),rot=0,kaf='#5a4030',sash='#8e2a1c',hem=True,ten='#c98f68',sac='#2a1d14',krk='#6b5846',capm='#9c2018'):
    recol(kaf=kaf,sash=sash,hair=sac,skin=ten,boot='#3a2114',salvar='#8a7a62',turb='#efe6d2',capm=capm); b,m=stander(par,loc,rot,hem); kurk(m,krk); sph((0,.046,-.018),(.112,.104,.140),m.M['hair'],m.head.o,seg=28); [sph((sx*.103,-.004,.045),(.018,.040,.050),m.M['hair'],m.head.o,seg=14) for sx in(-1,1)]; return b,m
def sopa(m,sx=-1,W=(.33,-.30,.22),h=1.62):
    m.arm(sx,(sx*W[0],W[1],W[2]),(-sx*.10,-1,.05),(sx,0,.25),1.3,(sx*.9,.2,-.4)); c=cyl((sx*(W[0]-.012),W[1]-.085,-.86),.019,h,mat('sopa','#6a4526',.7,var=.4,vs=9,bump=.4,bs=30),m.t,n=10); return c
def uskudar(root,y,seed):   # karşı yaka: 1621'de iki minareli, daha küçük camiler
    import croc; old=croc.mosque; croc.mosque=lambda par,loc,s=1,mn=4: old(par,loc,s*.72,2)
    try: farshore(root,y,seed)
    finally: croc.mosque=old
def kule(root,loc,s=1):   # Kız Kulesi: 17. yy başı, alçak taş kule
    o=empty('kule',root,loc); o.scale=(s,)*3; st=stone('kst','#9a8f80'); k=karmat(); r=random.Random(4)
    [sph((r.uniform(-7,7),r.uniform(-5,5),-.4),(r.uniform(1.4,2.6),r.uniform(1.2,2.2),r.uniform(.7,1.3)),k if i%3 else st,o,seg=10) for i in range(22)]; box((0,0,1.6),(11,9,3.2),st,o,bev=.1); box((0,0,3.3),(11.2,9.2,.3),k,o); box((0,0,6.6),(5,5,7),st,o,bev=.08); box((0,0,10.2),(5.7,5.7,.4),mat('eave','#5a3318',.7,haze=True),o); mesh('kr',*rings([[V((a*3.1,b*3.1,10.4)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[V((a*.05,b*.05,14.2)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]]),k,o,smooth=False); cyl((0,0,14.1),.07,1.6,mat('gold','#d9a441',.35,.9),o,n=8); sph((0,0,15.7),.2,mat('gold','#d9a441',.35,.9),o,seg=10)
    [box((x,-2.52,z),(.6,.1,1.1),mat('dark','#0b0a0c',.9),o) for x in(-1.2,1.2) for z in(5.6,8.2)]
def gemi(root,loc,rot=0,s=1,yat=0,seed=1):   # buza sıkışmış iki direkli yelkenli
    o=empty('gm',root,loc); o.rotation_euler=(0,yat,rot); o.scale=(s,)*3; w=mat('stave','#6a4024',.7,var=.4,vs=3,bump=.5,bs=14); d=mat('wood2','#7a4d27',.6,var=.3,vs=4); k=karmat(); L=13; R=[];r=random.Random(seed)
    B=lambda f:2.0*(1-abs(f)**2.8)**.7+.03; Z=lambda f:1.35+1.3*abs(f)**2.6+(.35 if f>.45 else 0)
    for i in range(33): f=-1+2*i/32; b=B(f); h=Z(f); R.append([V((b*math.sin(a),f*L/2,h-(h+.75)*max(0,math.cos(a))**.62)) for a in[-pi/2+pi*j/18 for j in range(19)]])
    h=mesh('hull',*rings(R,False,False),w,o); so=h.modifiers.new('s','SOLIDIFY'); so.thickness=.10; [mesh('kus',*tube([V((sx*(B(-1+2*i/32)+.03)*v,(-1+2*i/32)*L/2,Z(-1+2*i/32)-q)) for i in range(33)],.055,8,40),m_,o) for sx in(-1,1) for q,v,m_ in((0,1,d),(.42,.985,d),(-.06,1,k))]; dk=mat('derzk','#2e1a0e',.9); [mesh('drz',*tube([V((sx*(B(-1+2*i/32)*math.sqrt(max(0,1-(q/(Z(-1+2*i/32)+.75))**3.2))+.045),(-1+2*i/32)*L/2,Z(-1+2*i/32)-q)) for i in range(33)],.014,5,40),dk,o) for sx in(-1,1) for q in(.20,.62,.84,1.06,1.28)]
    mesh('gvt',*rings([[V((sx*B(-1+2*i/32)*.96,(-1+2*i/32)*L/2,1.02)) for sx in(-1,1)] for i in range(33)],False,False),k,o,smooth=False); box((0,4.9,1.9),(2.2,2.2,1.5),w,o,bev=.06); box((0,4.9,2.68),(2.4,2.4,.14),k,o,bev=.05)
    ip_=mat('ip','#4a3a28',.9); yl=mat('yelken','#d9cdb2',.85,var=.15,vs=4,bump=.4,bs=30)
    for y,H,Y in((-1.9,9.6,3.7),(2.3,7.6,2.8)):
        cyl((0,y,.4),.15,H,d,o,r2=.08,n=14); A=V((-.25,y-Y*.75,H*.62)); C=V((-.25,y+Y,H*1.10)); mesh('srn',*tube([A,A.lerp(C,.5),C],[.05,.07,.03],10,20),d,o); P=[A.lerp(C,.08+.80*i/14)+V((0,0,-.18-.05*(i%2))) for i in range(15)]; mesh('yl',*tube(P,[.05]+[.17+.06*(i%2) for i in range(13)]+[.04],14,60,fold=.10),yl,o); mesh('yk',*tube([p+V((0,0,.15)) for p in P],[.02]+[.10]*13+[.02],10,40),k,o)
        for sx in(-1,1):
            for q in(-.8,0,.8): mesh('hl',*tube([V((0,y,H*.92)),V((sx*B((y+q)/L*2)*1.0,y+q,1.45))],.016,5,3),ip_,o)
    for i in range(46): sx=(-1,1)[i%2]; f=r.uniform(-.92,.92); h_=r.uniform(.18,.62); mesh('srk',*lathe([(.045,0),(.030,-h_*.45),(.001,-h_)],8),mat('sarkit','#cfe6f2',.08,coat=1,sub=.15),o).location=(sx*(B(f)+.07),f*L/2,Z(f)-.02)
    return o
def bloklar(root,L,seed=2):   # yığılmış buz levhaları (x,y,boy)
    r=random.Random(seed); m=mat('buzb','#bcd8e4',.12,var=.25,vs=2,bump=.15,bs=8,coat=.8,sub=.1,haze=True); [box((x+r.uniform(-.2,.2),y+r.uniform(-.2,.2),s*.12),(s*r.uniform(.8,1.4),s*r.uniform(.6,1.0),s*.16),m if i%3 else karmat(),root,(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,3)),bev=.02*s) for i,(x,y,s) in enumerate(L)]
def halk(root,loc,rot,i,s=1): return person(root,loc,rot,('#5a4030','#3a4a5a','#6a3a2a','#4a4a34','#54405a','#2f4f4a')[i%6],('#efe6d2','#d8d0bd','#c9b08a')[i%3],s,i)
def yuru(L,t):   # (nesne, x0,y0, hız x,y, faz)
    for o,x,y,vx,vy,p in L: o.location=(x+vx*t,y+vy*t,.045*abs(math.sin(t*5.0+p))+.02); o.rotation_euler.y=.045*math.sin(t*5.0+p)
# 0 kanca: tek adam buzda kameraya yürür; altında buz çatlar, donakalır
def s0(sc,cam,D):
    kis(sc); root=empty('r'); buz(root,k=-.012); farshore(root,150); kule(root,(-17,78,0),1.0); b,m=adam(root,(0,0,0)); sopa(m); c=Catlak(root,(0,.15),3.6,9,seed=5,w=.020,z=.080,a0=-pi*.98,a1=-pi*.02); K=Kar(root,150,(-3.2,3.2),(-2.6,9),(0,4.6),.013); K2=Kar(root,16,(-1.3,1.3),(-2.5,-1.6),(.3,3.2),.011,seed=9)
    lamp(210,root,(-2.6,-4.2,3.4),1.6,'#ffe3c2',to=(0,0,1.3)); T=D*.50
    def up(t):
        K.at(t*1.5); K2.at(t*1.5); w=min(t,T); q=fr(t,T-.05,T+.18); y=lerp(2.5,.15,w/T); g=1-q; b.location=(.05*math.sin(t*4)*g,y,.86+.045*abs(math.sin(t*5.4))*g-.03*q); b.rotation_euler=(.05*q,.05*math.sin(t*5.4)*g,.06*math.sin(t*2.7)*g)
        x=fr(t,T+.05,T+.55); m.arm(1,V((.30,-.10-.16*math.sin(t*5.4)*g,.0)).lerp(V((.52,-.16,.36)),q),mixv((.1,-.3,-1),(.75,-.6,.25),q),mixv((1,0,.1),(.1,.3,1),q),lerp(.5,.05,q),(.9,.3,-.4)); dn=q*(1-fr(t,D*.80,D*.90)); m.head.o.rotation_euler=(.10*g+.42*dn-.04,0,.05*math.sin(t*3)*g); m.head.look(0,.18*dn); m.head.face(.2+.9*q,.15*g,.05+.22*x*(1-dn*.4)); m.head.blink(.22*g+.8*bump_(t,D*.30,.08),.55*q)
        c.at(max(0,(t-T)*3.4)); u=t/D; e=1-(1-u)**2; sh=.012*math.sin(t*46)*max(0,1-abs(t-T-.12)/.28); cam.location=mixv((.35,-3.6,1.05),(.08,-3.05,1.22),e)+V((sh,0,sh)); aim(cam,mixv((0,2.0,1.32),(0,.15,1.02),e)); cam.data.lens=26
    return up
# 1 yukarıdan: iki yaka arası bembeyaz, sıkışmış kayıklar, yürüyen insan zinciri
def s1(sc,cam,D):
    kis(sc,H=480.0,sun=3.2); root=empty('r'); box((0,120,-.45),(900,460,.9),karmat(),root); r=random.Random(8); bm=mat('buzy','#9cc3d6',.2,var=.4,vs=.06,bump=.2,bs=1,coat=.5,haze=True)
    for i in range(34): a=r.uniform(4,13); n=18; x,y=r.uniform(-60,60),r.uniform(-8,130); mesh('ym',[(x+a*(1+.45*MN.noise(V((math.cos(q*2*pi/n)*1.6+i,math.sin(q*2*pi/n)*1.6,i))))*math.cos(q*2*pi/n)*1.5,y+a*.6*(1+.45*MN.noise(V((math.cos(q*2*pi/n)*1.6+i,math.sin(q*2*pi/n)*1.6,i+9))))*math.sin(q*2*pi/n),.02+.002*i) for q in range(n)],[tuple(range(n))],bm,root,smooth=False)
    cm=mat('catl','#2f6078',.35,haze=True)
    for i in range(16):
        q=V((r.uniform(-45,45),r.uniform(0,110),0)); a=r.uniform(0,6.28); P=[]
        for _ in range(22): P.append(tuple(q)); a+=r.uniform(-.4,.4); q=q+V((math.cos(a),math.sin(a),0))*1.7
        serit(P,.16,cm,root,.10)
    farshore(root,150); kule(root,(-13,64,0),1.15); [gemi(root,(x,y,-.3),a,1.0,k,i) for i,(x,y,a,k) in enumerate(((15,40,.5,.16),(-27,96,-.9,-.12),(33,92,1.2,.1)))]; [kayik(root,(x,y,.28),a,i,6,False).rotation_euler.__setitem__(1,.35) for i,(x,y,a) in enumerate(((-9,27,.7),(7.5,20,-.5),(21,62,1.4)))]; L=[]
    for i in range(46): f=i/45; y=6+104*f; x=1.5+5*math.sin(f*3.2)+r.uniform(-1.0,1.0); L.append((halk(root,(x,y,0),0 if i%3 else pi,i,1.25),x,y,.1,(-1.5 if i%3 else 1.4),r.random()*6))
    K=Kar(root,170,(-9,9),(-3,22),(0,16),.040,m=glow('kar','#ffffff',.9))
    def up(t): K.at(t*3); yuru(L,t); e=ease(t/D); cam.location=mixv((3.5,-9,5.0),(-1.5,-17,14.5),e); aim(cam,mixv((1.5,24,2.2),(0,44,3.0),e)); cam.data.lens=25
    return up
def kizak(root,loc):   # çuval yüklü kızak, ipi öne uzanır (-X yönü)
    o=empty('kz',root,loc); w=mat('wood2','#7a4d27',.6,var=.3,vs=4); [mesh('ky',*tube([(-.78,sy*.24,.20),(-.68,sy*.24,.05),(-.4,sy*.24,.03),(.62,sy*.24,.03)],.026,8,20),w,o) for sy in(-1,1)]; [box((x,0,.12),(.10,.60,.035),w,o,bev=.008) for x in(-.5,-.2,.1,.4)]; c=mat('cuval','#b99a6a',.95,var=.25,vs=6,bump=.8,bs=70); [mesh('cv',*lathe([(.02,0),(.17,.02),(.21,.12),(.20,.26),(.15,.38),(.06,.44),(.075,.50),(.001,.50)],28,lambda a,z:(1+.05*math.sin(3*a+z*9),.85+.05*math.sin(4*a))),c,o).__setattr__('location',(x,y,.14)) for x,y in((-.32,-.05),(.05,.08),(.40,-.03))]; return o
# 2 kalabalık buzun üstünde Üsküdar'a yürür
def s2(sc,cam,D):
    kis(sc,H=480.0,sun=3.4,sr=(.95,0,.7)); root=empty('r'); buz(root,(-10,10),(-5,20),7,-.01); uskudar(root,130,9); b,m=adam(root,(0,0,0),-pi/2+.35,'#27506b','#c0392b'); kz=kizak(root,(1.55,.1,0)); ip_=mesh('ipk',*tube([(-.1,-.3,.95),(.9,.05,.3)],.012,6,6),mat('ip','#4a3a28',.9),root); c,n=adam(root,(0,0,0),-pi/2+.45,'#6a3a2a','#d9a441',ten='#d6a27c',sac='#4a2f1c',krk='#3a3028'); d=empty('ck',root); d.scale=(.62,)*3; g,p=adam(d,(0,0,0),-pi/2+.5,'#2f6b3f','#e6c25a',ten='#d9a684',sac='#2a1d14',krk='#d8cdb8')
    for o in p.head.o.children: 
        if o.type=='MESH' and o.name.split('.')[0] in('mus','beard'): o.hide_render=True
    r=random.Random(3); L=[]
    for i in range(24): x=r.uniform(-7,9); y=r.uniform(3.2,16); L.append((halk(root,(x,y,0),(-pi/2 if i%4 else pi/2)+r.uniform(-.3,.3),i,1),x,y,(-.85 if i%4 else .8),0,r.random()*6))
    K=Kar(root,130,(-4,4),(-3.4,9),(0,4.6),.013); lamp(260,root,(-2.4,-4.6,3.6),1.8,'#ffe6c8',to=(0,0,1.2))
    def w_(b,m,x,y,ph,t,k=1,arm=True): b.location=(x,y,.86+.04*abs(math.sin(t*5.2+ph))); b.rotation_euler.y=.0; b.rotation_euler.x=.07; m.head.blink(.2+.8*bump_((t+ph)%1.9,.9,.08))
    def up(t):
        K.at(t*1.5); yuru(L,t); X=.55-.62*t; w_(b,m,X,.0,0,t); b.rotation_euler.x=.16; [m.arm(sx,(sx*.10,.06+.0*sx,.12) if 0 else (sx*.13,-.27,.13+.03*sx),(-sx*.5,-1,-.1),(sx*.3,0,1),1.3,(sx*.9,.3,-.4)) for sx in(-1,1)]; m.head.o.rotation_euler=(0,0,.35+.1*math.sin(t*3)); m.head.look(.1,0); m.head.face(.1,.45,.05)
        kz.location=(X+1.38,.12,.03+.012*abs(math.sin(t*9))); setmesh(ip_.data,*tube([(X-.25,-.10,1.00),(X+.28,.0,.62),(X+.70,.10,.24)],.012,6,10))
        x2=-.62-.62*t+.35; w_(c,n,x2,.75,1.3,t); n.arm(1,(.36,-.10,.06),(.25,-.2,-1),(1,0,.1),.6,(.9,.3,-.3)); n.arm(-1,(-.26,-.24+.10*math.sin(t*5),.05),(.1,-.4,-1),(-1,0,.1),.5,(-.9,.3,-.3)); n.head.o.rotation_euler=(.1,0,.45); n.head.look(.15,.1); n.head.face(.2,.6,.12)
        d.location=(x2+.10,.05,0); g.location=(0,0,.86+.09*abs(math.sin(t*8))); g.rotation_euler.x=.03; p.arm(-1,(-.30,-.02,.52),(-.3,.1,1),(-1,0,0),.9,(-.9,.2,.1)); p.arm(1,(.42,-.16,.50+.08*math.sin(t*9)),(.8,-.3,.5),(0,.2,1),.05,(.9,.2,-.1)); p.head.o.rotation_euler=(-.10,0,.62); p.head.look(.1,-.1); p.head.face(.8,.9,.35); p.head.blink(.0+.8*bump_(t,D*.5,.08),.3)
        e=ease(t/D); cam.location=mixv((.35,-5.9,1.60),(-.75,-5.5,1.50),e); aim(cam,mixv((.28,.4,1.10),(-.80,.4,1.08),e)); cam.data.lens=25
    return up
# 3 buza sıkışmış gemi; iki tayfa buzu kırmaya çalışır
def s3(sc,cam,D):
    kis(sc,H=480.0,sun=3.0); root=empty('r'); buz(root,(-11,11),(-7,20),12,-.005); farshore(root,140,4); g=gemi(root,(1.0,6.6,-.15),.62,1.0,.20); r=random.Random(5); bloklar(root,[(1.0+5.2*math.cos(a)*r.uniform(.75,1.05),6.0+4.4*math.sin(a)*r.uniform(.85,1.1),r.uniform(.5,1.25)) for a in[2*pi*i/30 for i in range(30)]]); A=[]
    for i,(x,y,ro,kf) in enumerate(((-.62,.35,-.55,'#3a4a5a'),(.72,.75,.55,'#6a3a2a'))):
        b,m=adam(root,(x,y,0),ro+pi*.0,kf,'#b5371f',krk='#4a4038',ten=('#c98f68','#b57c56')[i]); s=empty('bl',m.t); cyl((0,0,-.95),.020,1.55,mat('wood2','#7a4d27',.6,var=.3,vs=4),s,n=10); mesh('dmr',*lathe([(.001,-1.22),(.035,-1.06),(.040,-.98),(.024,-.90)],14),mat('celik','#b9b7b2',.25,.9),s); A.append((b,m,s,x,y,ro,i))
    c=[Catlak(root,(x,y),.62,6,seed=4+i,w=.010,z=.085) for i,(x,y) in enumerate(((-.42,-.22),(.48,.20)))]; K=Kar(root,140,(-4,4),(-2.6,10),(0,5.5),.013); lamp(220,root,(-2.8,-4.4,3.8),1.8,'#ffe6c8',to=(0,.4,1.2)); sp=[sph((0,0,-1),.014+.008*(i%3),mat('buzb','#bcd8e4',.12,coat=.8),root,seg=8) for i in range(22)]; rr=random.Random(3); Q=[(rr.uniform(-1,1),rr.uniform(-1,.4),rr.uniform(1.2,2.4)) for _ in sp]
    def up(t):
        K.at(t*1.6)
        for b,m,s,x,y,ro,i in A:
            f=(t*1.45+i*.5+.15)%1; h=ease(f/.55) if f<.55 else 1-((f-.55)/.13)**2 if f<.68 else 0; Z=.30+.42*h; b.location=(x,y,.86-.03*(1-h)); b.rotation_euler=(.20-.24*h,0,ro); s.location=(0,-.33+.05*h,Z); s.rotation_euler=(-.16,0,0)
            for sx,dz in((-1,.13),(1,-.15)): m.arm(sx,(sx*.045,-.335+.05*h+dz*.16,Z+dz),(-sx*.75,-.75,0),(sx*.6,-.5,.5),1.3,(sx*.95,.25,-.2))
            m.head.o.rotation_euler=(.26-.30*h,0,0); m.head.look(0,.15); m.head.face(-.6,.0,.10+.15*h); m.head.blink(.30,.0)
            c[i].at(.12+.30*t); k=(f-.68)/.32 if f>=.68 else -1
            for j in range(11): q=Q[i*11+j]; o=sp[i*11+j]; T=k*.22/1.45*2.2; P=((-.42,-.22),(.48,.20))[i]; o.location=(P[0]+q[0]*T*1.6,P[1]+q[1]*T*1.6,.08+q[2]*T-4.9*T*T) if k>=0 else (0,0,-1)
        e=ease(t/D); cam.location=mixv((-.55,-3.6,1.25),(-.15,-4.5,1.75),e); aim(cam,mixv((.10,1.2,1.35),(.25,3,2.55),e)); cam.data.lens=lerp(25,23,e)
    return up
def ekmek(par,p,s=1): 
    m=mat('ekmek','#b9752f',.75,var=.45,vs=5,bump=.5,bs=18,sub=.05); e=empty('ek',par,p); e.scale=(s,)*3; sph((0,0,.045),(.15,.15,.055),m,e,seg=28); [torus((0,0,.085),.075,.008,mat('ekc','#7a4315',.8),e,n=24,k=6),sph((0,0,.090),(.03,.03,.012),mat('ekc','#7a4315',.8),e,seg=10)]; return e
# 4 fırın: tezgâhta tek ekmek, uzanan eller
def s4(sc,cam,D):
    dark(sc,(.10,.13,.18)); root=empty('r'); tasduvar(root,-3,-1.25,1.0,0,3.4,seed=1); tasduvar(root,1.25,3,1.0,0,3.4,seed=2); tasduvar(root,-1.25,1.25,1.0,2.45,3.4,seed=3); tasduvar(root,-3,3,3.4,0,3.4,seed=5); w=mat('desk2','#6a3a1c',.55,var=.4,vs=5,bump=.3,bs=20); box((0,.55,.90),(2.7,.62,.08),w,root,bev=.012); [box((x,.62,.45),(.30,.42,.86),w,root,bev=.01) for x in(-1.15,-.4,.4,1.15)]; box((0,.70,.45),(2.5,.05,.86),w,root); box((0,.2,-.05),(9,9,.1),mat('taszem','#6a6a6c',.9,var=.4,vs=3,bump=.7,bs=9),root); [box((0,.72,z),(2.7,.75,.08),mat('sacak','#4a2c18',.7),root,(.22,0,0)) for z in(2.62,)]; box((0,.62,2.70),(2.8,.82,.10),karmat(),root,(.22,0,0),bev=.04)
    oc=[mesh('oc',*tube([(-.42,3.18,.75),(-.42,3.18,1.15),(-.25,3.18,1.45),(0,3.18,1.55),(.25,3.18,1.45),(.42,3.18,1.15),(.42,3.18,.75)],.09,10,40),mat('tugla','#8a4a2c',.9,var=.3,vs=8),root),box((0,3.20,1.05),(.80,.06,.78),glow('kor','#ff6a1a',2.6),root)]; fl=light('POINT',(0,2.7,1.3),60,'#ff8a35',.25,root); [box((x,2.95,z),(1.0,.35,.05),w,root) for x in(-1.0,1.0) for z in(1.35,1.85)]; e1=ekmek(root,(.02,.50,.94),1.15)
    b,m=saray(root,5,(0,1.32,0),0,ten='#d6a27c',sac='#4a2f1c'); A=[]
    for i,(x,y,kf,ro) in enumerate(((-.74,-.62,'#3a4a5a',pi-.42),(.78,-.56,'#6a3a2a',pi+.44))): c,n=adam(root,(x,y,-.0 if i<2 else -.16),ro,kf,'#8e2a1c',krk=('#6b5846','#3a3028','#8a7a68')[i]); mesh('sac',*lathe([(.09,-.10),(.118,-.02),(.120,.06),(.10,.10)],30),n.M['hair'],n.head.o).location=(0,.030,0); A.append((c,n,x,y,ro,i))
    an=candle(root,(-1.05,.55,.94),7); lamp(120,root,(-1.6,-3.6,3.2),1.4,'#cfe0ff',to=(0,.2,1.2)); lamp(70,root,(1.2,-.6,2.35),.8,'#ffcf9c',to=(0,1.0,1.35)); K=Kar(root,22,(-1.8,1.8),(-1.6,-.4),(0,3.4),.008)
    def up(t):
        an(t); K.at(t*1.3); fl.data.energy=60*(1+.25*MN.noise(V((t*7,0,1)))); q=fr(t,D*.10,D*.38); sh=.05*math.sin(t*7)*q
        for sx in(-1,1): m.arm(sx,V((sx*.20,-.30,.18)).lerp(V((sx*.40,-.26,.34)),q),mixv((-sx*.3,-1,0),(sx*.75,-.55,.35),q),mixv((0,0,1),(sx*.1,.7,-.7),q),lerp(.5,.08,q),(sx*.9,.3,-.4))
        m.t.rotation_euler=(.06,0,0); m.head.o.rotation_euler=(.06,.08*q,sh*2.6); m.head.look(sh,.05); m.head.face(.95*q,-.7*q,.10+.20*max(0,math.sin(t*11))); m.head.blink(.15+.8*bump_(t,D*.62,.08),.2*q)
        for c,n,x,y,ro,i in A:
            r_=fr(t,D*(.05+.10*i),D*(.32+.10*i)); w_=.035*math.sin(t*8+i*2); c.location=(x+w_*.5,y+.08*r_,.86-(0 if i<2 else .06)+.015*abs(math.sin(t*6+i))); c.rotation_euler=(.10*r_,0,ro+w_); sx=(1,-1,1)[i]; n.arm(sx,V((sx*.26,-.12,.10)).lerp(V((sx*.10,-.52,.50+.10*(i==2)+w_)),r_),mixv((0,-.4,-1),(0,-1,.25),r_),mixv((sx,0,0),(0,.2,1),r_),lerp(.5,.10,r_),(sx*.9,.2,-.4)); n.arm(-sx,(-sx*.28,-.12,.0),(0,-.3,-1),(-sx,0,0),.5,(-sx*.9,.3,-.3)); n.head.o.rotation_euler=(.10,0,.10*math.sin(t*5+i))
        e=ease(t/D); cam.location=mixv((.10,-3.5,2.12),(.02,-2.75,2.02),e); aim(cam,mixv((0,.6,1.28),(0,.7,1.32),e)); cam.data.lens=26
    return up
# 5 kıyıdan bekleyenler: buz yarılır, su ve güneş görünür
def s5(sc,cam,D):
    sn,fl=kis(sc,(.17,.245,.36),480.0,1.2,.95,(1.05,0,2.7)); root=empty('r'); uskudar(root,130,4); kule(root,(-9,62,-.6),1.0); st=tas(); box((0,-1.2,-.55),(16,4.2,1.1),stone(),root); [box((x,.93,.05),(.92,.34,.22),st,root,bev=.03) for x in[-5+.96*i for i in range(12)]]; box((0,-1.3,.012),(16,3.9,.05),karmat(),root); wm=mat('suk','#0d2f42',.06,coat=1,haze=True,bump=.25,bs=3); box((0,40,-1.35),(200,80,.5),wm,root); km=karmat(); bm=buzmat(); r=random.Random(9); PL=[]
    n=60; Y0,Y1=1.3,58
    for sx in(-1,1):   # yarık boyunca iki büyük levha
        E_=[(.25+.55*MN.noise(V((i*.35,3,1)))+.28*MN.noise(V((i*1.3,7,2))),lerp(Y0,Y1,(i/n)**1.7)) for i in range(n+1)]; vs=[V((x,y,z)) for z in(-1.02,-.80) for x,y in E_]+[V((sx*90,y,z)) for z in(-1.02,-.80) for x,y in E_]; N=n+1; fs=[(i,i+1,N+i+1,N+i) for i in range(n)]+[(N+i,N+i+1,3*N+i+1,3*N+i) for i in range(n)]+[(0,N,3*N,2*N)]; PL.append((mesh('lv',vs,fs,km,root,smooth=False),sx)); 
    ps=[]
    for i in range(9): y=lerp(2.4,34,(i/8)**1.5); s=r.uniform(.25,.7)*(1+y*.05); o=box((0,0,0),(s*1.3,s,.16),bm,root,bev=.03); ps.append((o,y,r.uniform(-.3,.3),r.uniform(0,3)))
    A=[adam(root,(-.62,-.70,0),pi+.10,'#5a4030'),adam(root,(.66,-.62,0),pi-.22,'#27506b','#c0392b',krk='#8a7a68')]; d=empty('ck',root,(.05,-.55,0)); d.scale=(.62,)*3; A.append(adam(d,(0,0,0),pi,'#8a3b1e','#e6c25a',krk='#d8cdb8'))
    for b,m in A: mesh('sac',*lathe([(.09,-.10),(.118,-.02),(.120,.06),(.10,.10)],30),m.M['hair'],m.head.o).location=(0,.030,0)
    lamp(120,root,(-3,-4.5,3.6),1.8,'#cfe0ff',to=(0,0,1.2)); ks=lamp(200,root,(3.4,3.2,3.4),1.6,'#ffc98a',to=(0,-.6,1.2)); K=Kar(root,60,(-3,3),(-2.2,8),(-.6,4.4),.012); bg=sc.world.node_tree.nodes['Background']
    def up(t):
        K.at(t); u=t/D; g=fr(t,D*.12,D*.95); a=.05+2.3*g
        for o,sx in PL: o.location.x=sx*a*.5; o.rotation_euler.z=-sx*.004*g
        for o,y,x,ro in ps: q=fr(t,D*.12+y*.012,D*.5+y*.012); o.location=(.25+.4*MN.noise(V((y,1,1)))+x*a,y,-.98+.05*math.sin(t*3+y)); o.rotation_euler=(.12*math.sin(t*2.3+y),.10*math.cos(t*2+y),ro+.2*t); o.hide_render=q<.35
        k=fr(t,D*.25,D*.9); sn.data.energy=.8+3.4*k; ks.data.energy=40+260*k; bg.inputs[0].default_value=(*V((.17,.245,.36)).lerp(V((.62,.46,.32)),k),1)
        for i,(b,m) in enumerate(A): h=.02*math.sin(t*3+i*2); m.head.o.rotation_euler=(-.02,0,(.18,-.18,0)[i]+h); m.arm(-1,(-.28,-.10,-.02),(0,-.3,-1),(-1,0,0),.5,(-.9,.3,-.3)); m.arm(1,(.28,-.10,-.02),(0,-.3,-1),(1,0,0),.5,(.9,.3,-.3)); b.location.z=.86+.006*math.sin(t*3+i)
        b,m=A[2]; q=fr(t,D*.40,D*.60); m.arm(1,V((.28,-.10,-.02)).lerp(V((.22,-.52,.60)),q),mixv((0,-.3,-1),(-.1,-1,.1),q),mixv((1,0,0),(0,.2,1),q),lerp(.5,.35,q),(.9,.2,-.3)); b.location.z=.86+.12*abs(math.sin(max(0,t-D*.55)*7))*(t>D*.55)
        e=ease(u); cam.location=mixv((.15,-4.3,1.75),(.05,-3.7,2.15),e); aim(cam,mixv((.0,2,1.05),(.05,3,1.05),e)); cam.data.lens=25
    return up
# 6 son soru: rıhtımın kenarında adam, ayağı buzun üstünde; basınca çatlar (ilk sahneye döner)
def s6(sc,cam,D):
    kis(sc); root=empty('r'); buz(root,(-9,9),(-6,1.2),3,-.012,False); st=tas(); box((0,2.2,.02),(14,3.0,.56),stone(),root); [box((x,.80,.24),(.92,.36,.16),st,root,bev=.03) for x in[-4.8+.96*i for i in range(11)]]; box((0,2.5,.325),(14,2.9,.05),karmat(),root); box((0,10.0,-.02),(90,14.0,.70),karmat(),root); wall(root,-40,40,17,6,2,(-14,3.5,19)); [box((x,16.9,6.1),(80,2.3,.25),karmat(),root) for x in(0,)]; mosque(root,(-13,62,2),.8,4); mosque(root,(24,80,3),.9,4); [box((x,y,2.0),(4.5,3,3.4),mat('hw%d'%(i%4),('#8a5f45','#a57d5c','#6f4a3a','#94735a')[i%4],.85,haze=True),root) for i,(x,y) in enumerate(((-7.5,13),(9.5,13.4),(14.6,13)))]; [box((x,y,3.8),(5.0,3.4,.35),karmat(),root) for x,y in((-7.5,13),(9.5,13.4),(14.6,13))]; wd=mat('eave','#5a3318',.7,haze=True); dk=mat('dark','#0b0a0c',.9); [(box((x+q,y-1.53,2.35),(.72,.08,1.0),wd,root),box((x+q,y-1.57,2.35),(.56,.08,.84),dk,root),[box((x+q+z,y-1.62,2.35),(.04,.04,.84),wd,root) for z in(-.14,.14)],box((x+q,y-1.70,1.82),(.80,.22,.07),karmat(),root)) for x,y in((-7.5,13),(9.5,13.4),(14.6,13)) for q in(-1.3,0,1.3)]
    b,m=adam(root,(0,.98,.32),0,hem=False); s=sopa(m,-1,(.36,-.26,.24),1.62); c=Catlak(root,(.14,.28),2.6,9,seed=5,w=.018,z=.080,a0=-pi,a1=0); K=Kar(root,140,(-3,3),(-2.6,7),(0,4.6),.013); lamp(230,root,(-2.4,-4.4,2.6),1.6,'#ffe3c2',to=(0,.6,1.2)); T1=D*.14; T2=D*.30; T3=D*.60; T4=D*.68
    def up(t):
        K.at(t*1.4); l=fr(t,T1,T2); dn=fr(t,T3,T4); w=.035*math.sin(t*9)*l*(1-dn); lean=.06*l+.05*dn; z=1.18-.05*l-.10*dn; b.location=(.02*math.sin(t*2),.98-.10*l-.10*dn,z); b.rotation_euler=(lean,.03*math.sin(t*5)*l*(1-dn),0)
        F=V((.13,-.03,-.80)).lerp(V((.14,-.46+w,-.62)),l).lerp(V((.13,-.50,-1.02)),dn); m.leg(1,F,(.3,-2.4,.4),(.15,-1,-.10-.15*l*(1-dn)),skirt=True); m.leg(-1,V((-.13,.02+.10*l+.12*dn,-.80+.05*l+.09*dn)),(-.3,-2,0),(-.25,-1,-.1),skirt=True)
        q=fr(t,T4,T4+.3); m.arm(1,V((.32,-.14,.02)).lerp(V((.50,-.12,.32)),l),mixv((.1,-.4,-1),(.85,-.4,.15),l),mixv((1,0,.1),(.1,.3,1),l),lerp(.5,.08,l),(.9,.3,-.4)); k=l*(1-q); m.head.o.rotation_euler=(.38*k+.05,0,.10*math.sin(t*2.2)*(1-l)); m.head.look(0,.18*k); m.head.face(.3+.6*q+.3*l,-.1,.05+.20*q); m.head.blink(.15+.8*bump_(t,D*.45,.08),.5*q)
        c.at(max(0,(t-T4+.03)*3.2)); e=ease(t/D); sh=.010*math.sin(t*46)*max(0,1-abs(t-T4-.10)/.25); cam.location=mixv((.75,-2.75,.62),(.30,-3.05,.95),e)+V((sh,0,sh)); aim(cam,mixv((.04,.7,.92),(0,.5,1.02),e)); cam.data.lens=25
    return up
ALL={f's{i}':globals()[f's{i}'] for i in range(7)}; ALL={k:gizli_isik(f) for k,f in ALL.items()}; _k['ALL']=ALL
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
