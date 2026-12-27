# shots.py — "Kaşıkçı Elması" sahneleri (özgün 3B)
from gshots import *; from at import duzelt; from gem import *; from gem import _k; from lib3 import _M; Qt=__import__('mathutils').Quaternion
def stander(par,loc,rot=0,hk=1.22):
    b=empty('st',par,(loc[0],loc[1],loc[2]+.86)); b.rotation_euler.z=rot; m=Man(b,hk); [m.leg(sx,(sx*.14,.02,-.80),(sx*.3,-2,0),(sx*.25,-1,-.1),skirt=False) for sx in(-1,1)]; [setattr(o,'hide_render',True) for o in b.children_recursive if o.name.startswith('sal')]
    mk=mesh('hem',*lathe([(.33,-.74),(.29,-.4),(.225,0),(.2,.1)],60,lambda a,z:(1+.05*max(0,-z)*2*math.sin(11*a),.8+.05*max(0,-z)*2*math.sin(11*a)),cap=False),m.M['kaf'],b); so=mk.modifiers.new('s','SOLIDIFY'); so.thickness=.012; return b,m
def garip(root,loc,rot=0):   # çöpteki adam: yamalı, yalınayak
    recol(kaf='#8f7a58',sash='#6d4326',turb='#cdbb94',hair='#23160e',skin='#b9805a',capm='#7d5a3c',boot='#b9805a'); mat('trim','#6d5a3c',.8,var=.3,vs=8,bump=.3) if 0 else None
    old=_M.pop('trim',None); _M['trim']=mat('trimg','#6b5740',.85,var=.3,vs=9,bump=.3,bs=60); b,m=stander(root,loc,rot,1.24); _M.pop('trim'); (_M.__setitem__('trim',old) if old else None)
    for x,z,c,a in((-.10,.33,'#6a4a3a',.2),(.115,.42,'#5b6a4a',-.15)): y=-.76*math.sqrt(max(.01,(.235 if z>.4 else .215)**2-x*x))-.004; q=box((x,y,z),(.085,.008,.095),mat('yama'+c,c,.9,var=.25,vs=12,bump=.5,bs=60),m.t,(0,a,math.atan2(x,.2)*.8),bev=.004)
    return b,m
def usta(root,loc,rot=0): recol(kaf='#2f5d4a',sash='#c9842c',turb='#efe6d2',hair='#7d7268',skin='#c98f68',capm='#9c2018',boot='#5a2a16'); return stander(root,loc,rot)
def kuyumcu(root,loc,rot=0,i=0): recol(kaf=('#5a2a5e','#23476e')[i],sash=('#d9a441','#b5371f')[i],turb='#f2ead8',hair=('#2a1a10','#4a3a2c')[i],skin=('#d0a07c','#c08a62')[i],capm=('#23476e','#9c2018')[i],boot='#5a2a16'); return stander(root,loc,rot)
def arm2(b,m,side,p,d,up,curl=.3,pole=None):   # p,d,up: kök uzayında
    M=(b.matrix_basis@m.t.matrix_basis).inverted(); R=M.to_quaternion(); m.arm(side,M@V(p),R@V(d),R@V(up),curl,pole)
def rahat(m,sx,k=0): m.arm(sx,(sx*.30,-.10+k,-.02),(sx*.1,-.25,-1),(sx,0,.1),.45,(sx*.9,.4,-.1))
def canak(root,p,s,c,i=0): mesh('cn',*lathe([(.02,0),(.6,.02),(.95,.35),(1.0,.62),(.93,.62),(.8,.32),(.02,.12)],26),mat('canak'+c,c,.35,var=.25,vs=6,coat=.4),root); o=bpy.context.scene.collection.objects[-1]; o.location=p; o.scale=(s,s,s*1.2); return o
def pazar(root):   # kaşıkçı tezgâhı
    gun=mat('kaldirim','#8c7a5c',.9,var=.35,vs=2.5,bump=.8,bs=9); box((0,3,-.05),(20,16,.1),gun,root); w=mat('tezg','#6b3f1f',.55,var=.4,vs=2.4,bump=.35,bs=11,coat=.15); d=mat('plk','#4a2a14',.7,var=.45,vs=3,bump=.5,bs=18)
    box((.42,-.08,.93),(1.75,.74,.06),w,root,bev=.01); box((.42,-.06,.45),(1.62,.62,.9),d,root); [box((x,-.385,.45),(.035,.02,.9),w,root) for x in(-.30,.06,.42,.78,1.14)]
    wl=mat('siva','#b99a6b',.95,var=.22,vs=1.6,bump=.4,bs=12); box((1.2,1.72,1.7),(4.4,.3,3.4),wl,root); st=stone(); box((-3.4,2.6,1.9),(5.0,.4,3.8),st,root)
    dk=mat('karanlik','#1d130c',.95); box((-1.75,2.35,1.0),(1.3,.3,2.0),dk,root); mesh('km',*tube([(-2.4,2.18,0),(-2.4,2.18,1.7),(-2.15,2.18,2.2),(-1.75,2.18,2.42),(-1.35,2.18,2.2),(-1.1,2.18,1.7),(-1.1,2.18,0)],.10,8,40),mat('kemer','#8a7458',.8,var=.12,vs=2),root)
    for z in(1.45,1.98): box((.95,1.46,z),(2.3,.26,.035),w,root)
    r=random.Random(4)
    for z in(1.47,2.0):
        for i in range(7): x=-.02+.32*i; canak(root,(x,1.44,z),.11,('#7d3f22','#2f6a70','#b98a4a')[i%3])
    H=[]; box((.62,.98,2.50),(2.4,.05,.05),w,root); [cyl((x,.98,0),.035,2.5,w,root,n=10) for x in(-.52,1.76)]
    for i in range(11): q=empty('ask',root,(-.38+.2*i,.98,2.47)); mesh('ip',*tube([(0,0,0),(0,0,-.10)],.003,5,2),mat('rope','#a88654',.85),q); k=kasik(q,.95,i); k.location=(0,0,-.29); k.rotation_euler=(0,pi,r.uniform(-.4,.4)); H.append((q,r.random()*6))
    vs=[];n=48   # çizgili tente
    for j in range(9):
        for i in range(n+1): x=lerp(-.75,2.05,i/n); y=lerp(1.6,.10,j/8); vs.append((x,y,lerp(3.05,2.62,j/8)-.05*math.sin(j/8*pi)+.012*math.sin(i*1.3)-(.10+.03*abs(math.sin(i*pi/6)) if j==8 else 0)))
    te=mesh('tente',vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(8) for i in range(n)],mat('tente1','#a3342a',.85,var=.15,vs=5,bump=.3,bs=50,sheen=.3),root); te.data.materials.append(mat('tente2','#e6d8b4',.85,var=.1,vs=5,bump=.3,bs=50)); [setattr(p,'material_index',(p.index%n)//6%2) for p in te.data.polygons]; te.modifiers.new('s','SOLIDIFY').thickness=.012
    for i in range(6): k=kasik(root,.9,i); k.location=(1.02+.075*i,-.10+.03*(i%2),.975); k.rotation_euler=(-pi/2,0,.15*math.sin(i*2.1))
    lamp(150,root,(-1.6,-3.6,3.2),1.6,'#ffe6c8',to=(0,.1,1.4)); lamp(40,root,(1.6,.4,2.45),.7,'#ffd9a8',to=(.6,.7,1.2)); return H
def hsal(H,t): [setattr(q.rotation_euler,'y',.10*math.sin(t*2.3+p)) or setattr(q.rotation_euler,'x',.04*math.sin(t*1.9+p)) for q,p in H]
def yatik(e,p,rz=0): e.location=p; e.rotation_euler=(-pi/2,0,rz)
ZT=.962
# 0 kanca: taş tezgâhta yuvarlanır, üç kaşık düşer
def s0(sc,cam,D):
    sunset(sc,1.0,2.6,1.7); root=empty('r'); H=pazar(root); b,m=garip(root,(-.68,-.10,0),1.05); b2,m2=usta(root,(.44,.56,0),-.35); h=ham(root,.078); K=[kasik(root,1.45,i) for i in range(3)]; G=Glint(root,5,2,.13); T=(.38,.74,1.10); gl=light('AREA',(-.5,-1.3,2.0),26,'#fff4dc',.25,root); (aim(gl,(.1,-.2,1)), setattr(gl,'visible_camera',False)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=4
    def up(t):
        hsal(H,t); u=min(1,t/.95); q=1-(1-u)**2.2; p=V((lerp(-.17,.30,q),lerp(-.30,-.20,q),ZT+.072+.10*abs(math.sin(u*pi*2.2))*(1-u)**1.3)); h.location=p; h.rotation_euler=(.3,q*9.5,.4); G.at(t,[p+V(v) for v in((.03,-.07,.06),(-.05,-.07,.02),(.05,-.06,-.02),(0,-.05,.085))],cam)
        for i,k in enumerate(K):
            a=max(0,min(1,(t-T[i]+.22)/.22)); k.hide_render=a<=0; [setattr(c,'hide_render',a<=0) for c in k.children]; bo=.05*abs(math.sin(min(1,max(0,(t-T[i])/.22))*pi)); yatik(k,(-.27+.135*i,-.27,ZT+.055+(1-a*a)*.75+bo),lerp(1.6,.22-.10*i,a)); k.rotation_euler.x=-pi/2+.22+(1-a)*1.4
        g=fr(t,.0,.35); g2=fr(t,1.2,1.8); arm2(b,m,1,V((-.47,-.30,1.10)).lerp(V((-.44,-.24,1.13)),g2),(1,.2,-.25),(0,0,1),.25+.5*g2,(.2,.4,-1)); arm2(b,m,-1,V((-.56,-.42,1.02)).lerp(V((-.50,-.40,1.10)),g2),(1,.35,0),(0,0,1),.3+.6*g2,(-.3,-.5,-1))
        w=fr(t,.55,1.0); arm2(b2,m2,-1,V((.28,.10,1.10)).lerp(V((.33,-.04,1.09)),w),(-.1,-1,-.35),(0,0,1),.25+.7*w,(-.9,.2,-.3)); arm2(b2,m2,1,V((.70,.08,1.05)),(-.15,-1,-.1),(0,0,1),.25,(.9,.2,-.3)); m.t.rotation_euler.x=.14; m2.t.rotation_euler.x=.12
        m.head.o.rotation_euler=(.20-.10*g2,0,.05); m.head.look(-.1,.12-.05*g2); m.head.face(.5+.7*g2,0,.15+.55*g2); m.head.blink(.22+.7*bump_(t,2.4,.09)); m2.head.o.rotation_euler=(.22,0,-.05+.10*g2); m2.head.look(-.05,.12); m2.head.face(.2,.5*(1-g2),.05); m2.head.blink(.30+.6*bump_(t,1.7,.09))
        e=ease((t-.35)/(D-.7)); cam.location=mixv((.0,-1.70,1.78),(-.03,-3.25,2.02),e); aim(cam,mixv((-.01,-.2,1.02),(-.05,.1,1.22),e)); cam.data.lens=lerp(26,28,e); cam.data.dof.focus_distance=(cam.location-mixv((.0,-.25,1.0),(-.1,.1,1.5),e)).length
    return up
# 1 adam taşa bakar, omuz silker, kaşıklara sevinir
def s1(sc,cam,D):
    sunset(sc,1.0,2.6,1.7); root=empty('r'); H=pazar(root); b,m=garip(root,(-.62,-.62,0),.12); h=ham(m.t,.070); K=[kasik(m.t,.92,i) for i in range(3)]; G=Glint(m.t,4,3,.10); gl=light('AREA',(-1.6,-2.2,2.4),22,'#fff4dc',.25,root); (aim(gl,(-.7,-.8,1.5)), setattr(gl,'visible_camera',False)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=2.4
    def up(t):
        hsal(H,t); a=fr(t,.15,.6)*(1-fr(t,1.15,1.55)); W=V((-.17,-.33,.33)).lerp(V((-.13,-.35,.52)),a); d=V((.25,-1,.10)); m.arm(-1,W,d,(0,.15,-1),.35,(-.9,.1,-.5)); c=W+d.normalized()*.085+V((0,0,.085)); h.location=c; h.rotation_euler=(.4,t*1.1,.3); G.at(t,[c+V(v) for v in((.03,-.07,.05),(-.04,-.06,.02),(.0,-.06,-.03))],cam)
        s=fr(t,1.25,1.7); W2=V((.20,-.31,.30)).lerp(V((.27,-.30,.43+.012*math.sin(t*16)*s)),s); m.arm(1,W2,(-.25,-1,.1),(1,-.1,.0),1.25,(.9,.1,-.5))
        for i,k in enumerate(K): f=(i-1)*.30; k.location=W2+V((-.055,-.10,.03))+V((math.sin(f)*.11,.012*i,math.cos(f)*.11)); k.rotation_euler=(.10,f,.1)
        m.t.rotation_euler=(.03,0,0); m.head.o.rotation_euler=(.10*a-.02,.10*math.sin(s*pi)-.05*a,-.24*a+.22*s); m.head.look(-.26*a+.26*s,.14*a+.05); m.head.face(.2+1.0*s,.7*a,.05+.65*s); m.head.blink(.42*a+.20*(1-a)+.8*bump_(t,1.2,.08),.2*s)
        hd=V((-.60,-.72,1.62)); e=ease(t/D); cam.location=mixv((-.42,-2.65,1.60),(-.50,-2.30,1.64),e); aim(cam,mixv((-.62,-.7,1.42),(-.60,-.7,1.48),e)); cam.data.lens=lerp(27,28,e); cam.data.dof.focus_distance=(cam.location-V((-.62,-.92,1.5))).length
    return up
def cop(root,seed=3):   # çöp yığını
    r=random.Random(seed); n=64; T=lambda x,y:max(0,.60*math.exp(-((x/1.15)**2+((y+.05)/.62)**2)))+.05*MN.noise(V((x*3,y*3,2)))+.03*MN.noise(V((x*9,y*9,4))); X=lambda i:-3+6*i/n; Y=lambda j:-1.7+3.4*j/n
    mesh('yigin',[(X(i),Y(j),T(X(i),Y(j))-.02) for j in range(n+1) for i in range(n+1)],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],mat('yigin','#5a452c',.95,var=.5,vs=5,bump=1,bs=30),root)
    C=['#7d3f22','#a8623a','#2f6a70','#8a7a5a']
    for i in range(26):
        x,y=r.gauss(0,.75),r.uniform(-.85,.5); z=T(x,y); k=i%5
        if abs(x-.02)<.20 and y>-.55: continue
        if k<2: o=mesh('kup',*lathe([(.05,0),(.11,.06),(.12,.16),(.07,.24),(.075,.27),(.06,.27),(.055,.22),(.1,.14)],22,cap=False),mat('ck%d'%(i%4),C[i%4],.6,var=.3,vs=6,coat=.15),root); o.location=(x,y,z-.02); o.rotation_euler=(r.uniform(.6,2.2),r.uniform(-.6,.6),r.uniform(0,6)); o.scale=(r.uniform(.7,1.15),)*3
        elif k==2: box((x,y,z+.04),(r.uniform(.3,.6),.07,.025),mat('tahta','#6a4a2c',.8,var=.5,vs=5,bump=.6,bs=20),root,(r.uniform(-.4,.4),r.uniform(-.5,.5),r.uniform(0,3)))
        elif k==3: sph((x,y,z+.02),(r.uniform(.08,.14),r.uniform(.08,.12),.05),mat('bez%d'%(i%3),('#7a2f28','#51616b','#b9a57a')[i%3],.95,var=.3,vs=6,bump=1,bs=22,sheen=.3),root,rot=(r.uniform(-.4,.4),r.uniform(-.4,.4),0))
        else: torus((x,y,z+.03),.12,.015,mat('kasnak','#8a6a40',.8,var=.4,vs=9),root,(r.uniform(.2,1.2),r.uniform(-.4,.4),0),24,6)
    for i in range(120): x,y=r.gauss(0,.9),r.uniform(-1.1,.6); mesh('sm',*tube([(0,0,0),(r.uniform(-.08,.08),r.uniform(-.08,.08),r.uniform(.0,.07))],.0035,5,2),mat('saman','#c2a25a',.9),root).location=(x,y,T(x,y)-.005)
    return T
# 2 Eğrikapı: sur dibinde çöplük
def s2(sc,cam,D):
    sunset(sc,1.0,2.8,1.5); root=empty('r'); g=mat('grass','#6b6a38',.95,var=.45,vs=1.2,bump=.8,bs=9,haze=True); box((0,30,-.55),(200,120,1),g,root); T=cop(root); wall(root,-34,34,17,7.5,2.4,(-13,4.5,21)); wall(root,-34,34,11,3.2,1.2); [cypress(root,(x,y,0),h,i) for i,(x,y,h) in enumerate(((-7,8,6.5),(8.5,8.5,7.2),(10.5,9,5.5),(-10,9,5.2)))]
    b,m=garip(root,(.05,.62,.05),0); h=ham(root,.075); G=Glint(root,5,4,.13); lamp(150,root,(-2.4,-3.6,2.8),1.6,'#ffe0bc',to=(0,.2,1.0)); gl=light('AREA',(.9,-1.8,1.6),16,'#fff4dc',.25,root); (aim(gl,(0,0,.9)), setattr(gl,'visible_camera',False)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3; T1=min(1.75,D*.45); rr=random.Random(12); KR=[(sph((0,0,0),rr.uniform(.010,.026),mat('kir%d'%(i%3),('#5a452c','#8a6a3a','#7d3f22')[i%3],.95),root,seg=8),rr.random(),rr.choice((-1,1)),rr.uniform(.6,1.3),rr.uniform(.5,1.1)) for i in range(22)]
    def up(t):
        f=fr(t,T1,T1+.75); dg=(1-fr(t,T1-.3,T1)); q=math.sin(t*11)*dg; m.t.rotation_euler=(lerp(.62,.10,f),0,.05*q); P=V((-.05,.10,.60)); Hp=V((-.17,.20,1.40)); w=P.lerp(Hp,f); arm2(b,m,-1,w+V((.0,.05*q,.02*q)),(.1,-.75,lerp(-.7,.45,f)),(-.3+.0*f,lerp(-.3,.2,f),lerp(1,-1,f)),lerp(.55,.40,f),(-.9,.2,-.3)); arm2(b,m,1,V((.18,.08,.60)).lerp(V((.32,.30,.96)),f)+V((0,-.05*q,-.02*q)),(-.1,-.8,lerp(-.7,-.2,f)),(.3,-.3,1),.55,(.9,.2,-.3))
        hp=(P+V((.03,-.06,-.22))).lerp(Hp+V((.03,-.085,.115)),f); h.location=hp; h.rotation_euler=(.4,t*.8*f,.3); G.at(t+.2,[hp+V(v) for v in((.03,-.07,.05),(-.04,-.06,.02),(.0,-.07,.08))],cam,fr(t,T1-.9,T1-.3)); 
        for o,p_,sx,vx,vz in KR: c=(t*1.5+p_); u=(c%1)/1.0; o.hide_render=t>T1+.1 or c<1 and t<.02; o.location=(sx*(.12+vx*u*.9),.05-.25*u,.58+1.9*vz*u-2.6*u*u)
        m.head.o.rotation_euler=(.05-.02*f,0,-.10*f+.10*math.sin(t*2)*dg); m.head.look(-.12*f,.12-.06*f); m.head.face(.2+.9*f,.5*(1-f),.05+.55*f); m.head.blink(.30-.18*f+.8*bump_(t,T1+.9,.09),.3*f)
        e=ease(t/D); cam.location=mixv((.55,-3.5,.95),(.12,-1.95,1.38),e); aim(cam,mixv((.05,.5,1.35),(-.02,.35,1.42),e)); cam.data.lens=lerp(25,28,e); cam.data.dof.focus_distance=(cam.location-V((0,.3,1.4))).length
    return up
def dukkan(root,mm=True):   # kuyumcu dükkânı
    box((0,2,-.05),(9,8,.1),mat('hali','#5e1a1f',.95,var=.35,vs=6,bump=.7,bs=60),root); wl=mat('siva2','#7d5c3c',.95,var=.25,vs=1.8,bump=.4,bs=14); box((0,1.85,2),(8,.2,4.4),wl,root); w=mat('desk','#5a3318',.5,var=.45,vs=2.2,bump=.3,bs=9,coat=.25); br=mat('brass','#b8862f',.3,.9); r=random.Random(5)
    for z in(1.30,1.92,2.54):
        box((0,1.62,z),(4.6,.30,.04),w,root)
        for i in range(12):
            x=-2.05+.37*i+r.uniform(-.04,.04); k=(i+int(z*3))%4; q=(x,1.58,z+.02)
            if k==0: mesh('ib',*lathe([(.05,0),(.055,.01),(.03,.03),(.085,.09),(.09,.16),(.04,.24),(.03,.32),(.045,.34),(.001,.38)],24),br,root).location=q
            elif k==1: o=cyl((x,1.70,z+.17),.15,.012,br,root,rot=(pi/2+.18,0,0),n=30); torus((x,1.68,z+.17),.11,.006,mat('trim','#d9a441',.38,.75,bump=.3,bs=90),root,(pi/2+.18,0,0),30,6)
            elif k==2: box((x,1.58,z+.09),(.2,.16,.13),mat('sandik','#7a4320',.45,var=.35,vs=4,coat=.3),root,bev=.01); box((x,1.495,z+.10),(.03,.01,.04),br,root)
            else: canak(root,q,.10,('#2f6a70','#7d3f22')[i%2])
    A=[mum(root,x,y,2.4) for x,y in((-1.35,1.0),(1.35,1.0))]; LL=[light('POINT',(x,.85,1.55),30,'#ff9c4a',.05,root) for x in(-1.3,1.3)]; [setattr(l,'visible_glossy',False) for l in LL]; lamp(62,root,(-1.8,-2.6,3.0),1.3,'#ffd8ae',to=(0,.1,1.3)); lamp(26,root,(2.0,-2.0,2.6),1,'#ffcf9c',to=(.1,.2,1.3))
    return lambda t:([setattr(l.data,'energy',30*(1+.16*MN.noise(V((t*6,i*9,0))))) for i,l in enumerate(LL)],[a(t) for a in A if a])
def mum(root,x,y,k=2.6):
    candle(root,(x,y,0),1); C=[o for o in root.children if o.type=='EMPTY' and o.name.split('.')[0]=='c' and o.scale.x<2][-1]; C.scale=(k,)*3
# 3 kuyumcu: taş önünde, on akçe sayılır
def s3(sc,cam,D):
    dark(sc,(.03,.026,.03)); root=empty('r'); fl=dukkan(root); w=mat('desk','#5a3318',.5); box((0,-.30,.87),(1.7,.86,.06),w,root,bev=.01); box((0,-.28,.42),(1.58,.74,.84),mat('plk','#4a2a14',.7,var=.45,vs=3,bump=.5,bs=18),root); tz=terazi(root,(-.60,-.08,.90),.95); b,m=kuyumcu(root,(-.05,.52,0),0,0); b2,m2=usta(root,(.98,-.16,0),-1.10); kd=mat('kadife','#17384a',.95,var=.2,vs=9,bump=.4,bs=60,sheen=.8); sph((-.20,-.40,.905),(.15,.13,.018),kd,root,seg=30); h=ham(root,.082); h.location=(-.20,-.40,.985); G=Glint(root,5,6,.12); gl=light('AREA',(-.7,-1.5,2.0),12,'#fff4dc',.22,root); (aim(gl,(-.2,-.4,1)), setattr(gl,'visible_glossy',False)); C=[akce(root,(0,0,0),.036,i) for i in range(10)]; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.4; t0,dt=.75,.19
    def up(t):
        fl(t); tz(.05*math.sin(t*1.7)); h.rotation_euler=(.35,.0,.5+t*.25); G.at(t,[V((-.20,-.40,.985))+V(v) for v in((.04,-.08,.05),(-.05,-.07,.02),(.01,-.07,.09))],cam)
        for i,c in enumerate(C):
            u=(t-t0-dt*i)/.16; c.hide_render=False; [setattr(o,'hide_render',u<=0) for o in c.children]; a=max(0,min(1,u)); P=V((.10+.088*(i%5),-.36-.10*(i//5),.901)); S=V((.02,-.06,1.20)); c.location=S.lerp(P,a)+V((0,0,.06*math.sin(a*pi)+.012*abs(math.sin(max(0,u-1)*7))*math.exp(-max(0,u-1)*2.5))); c.rotation_euler=(9*(1-a),0,i*.7)
        k=(t-t0)/dt; tap=.03*max(0,math.sin((k%1)*pi))*(0<k<10); arm2(b,m,1,V((.13,.04,1.14+tap)),(-.15,-1,-.35),(.2,0,1),.65,(.9,.2,-.3)); arm2(b,m,-1,V((-.26,-.10,1.05)),(.15,-1,-.25),(0,0,1),.35+.05*math.sin(t*3),(-.9,.2,-.3)); s=fr(t,.3,.7); arm2(b2,m2,-1,V((.62,-.44,1.04)),(-1,.05,-.1),(0,0,-1),.25+.1*math.sin(t*4),(0,-.6,-.6)); arm2(b2,m2,1,V((.60,.02,1.02)),(-1,-.1,-.1),(0,0,1),.4,(.2,.8,-.6))
        m.t.rotation_euler.x=.13; m.head.o.rotation_euler=(.17,0,-.10+.16*fr(t,1.6,2.0)-.2*fr(t,2.7,3.0)); m.head.look(-.24+.40*fr(t,1.6,2.0)-.5*fr(t,2.7,3.0),.16); m.head.face(.9,0,.12+.2*fr(t,2.7,3.0)); m.head.blink(.12+.85*bump_(t,1.55,.08),.5); m2.t.rotation_euler.x=.06; m2.head.o.rotation_euler=(.16,0,.10); m2.head.look(-.05,.14); m2.head.face(.7,0,.30); m2.head.blink(.22+.7*bump_(t,2.2,.08))
        e=ease(t/D); cam.location=mixv((-.06,-2.45,1.95),(.24,-3.20,1.76),e); aim(cam,mixv((.0,-.15,1.10),(.31,.1,1.24),e)); cam.data.lens=lerp(28,27,e); cam.data.dof.focus_distance=(cam.location-V((0,-.1,1.2))).length
    return up
# 4 iki kuyumcu taşı çekiştirir; taş ellerinden fırlar
def s4(sc,cam,D):
    dark(sc,(.03,.026,.03)); root=empty('r'); fl=dukkan(root); X=.47; b,m=kuyumcu(root,(-X,.05,0),1.12,0); b2,m2=kuyumcu(root,(X,.05,0),-1.12,1); h=ham(root,.085); G=Glint(root,5,7,.13); gl=light('AREA',(-.3,-1.7,2.3),14,'#fff4dc',.22,root); (aim(gl,(0,-.1,1.4)), setattr(gl,'visible_glossy',False)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.4; T1=D*.60
    def up(t):
        fl(t); a=1-fr(t,T1-.14,T1+.05); s=.075*math.sin(t*9.5)*a; tt=max(0,t-T1); pz=1.30+.02*math.sin(t*19)*a+(2.1*tt-1.7*tt*tt if tt>0 else 0); p=V((s,-.16,pz)); h.location=p; h.rotation_euler=(.3+tt*5,tt*7+s*3,.4); G.at(t,[p+V(v) for v in((.03,-.08,.05),(-.05,-.07,.02),(.0,-.07,.085))],cam,1); u=fr(t,T1-.07,T1+.24)   # eller ve baş yumuşak kalkar (tek karede sıçramasın)
        for B,M,sg in((b,m,-1),(b2,m2,1)):
            for q in(-1,1):   # iki el
                g=V((s+sg*.085,-.16+(.055 if q*sg>0 else -.055),1.30+.02*math.sin(t*19)-.02)); W=g+V((sg*.075,0,0)); o=V((sg*(.20+.03*q),-.20-.03*q,1.50+.05*math.sin(t*13+q))); arm2(B,M,q,W.lerp(o,u),(-sg,.0,.05+.9*u),(0,q*-sg*.8,.6-1.0*u),lerp(.75,.25,u),(sg*.4,-.3 if q*sg<0 else .5,-.9))
            M.t.rotation_euler=(-.06-sg*0+.10*math.sin(t*9.5+(pi if sg>0 else 0))*a+.02*u,0,0); up_=-.38*u; M.head.o.rotation_euler=(.04+up_,0,-sg*.16*0+sg*.30*(1-0)*.6); M.head.look(sg*-.10,.10*a-.30*u); M.head.face(.0+1.1*u,1.3*a,.45*a+.8*u+.1*math.sin(t*15)*a); M.head.blink(.32*a+.04,.6*u)
        e=ease(t/D); cam.location=mixv((.0,-3.05,1.62),(.0,-2.75,1.66),e)+V((.012*math.sin(t*23)*a,0,0)); aim(cam,mixv((0,0,1.30),(0,0,1.40),e)); cam.data.lens=27; cam.data.dof.focus_distance=(cam.location-V((0,-.1,1.5))).length
    return up
# 5 saray: taş padişaha sunulur (padişah arkadan)
def s5(sc,cam,D):
    dark(sc,(.03,.034,.05)); root=empty('r'); tiles(root,-2.7,2.7,2.9,0,3.9); box((0,1,-.05),(9,9,.1),mat('zemin','#8a7a66',.5,var=.25,vs=2,coat=.3),root); box((0,.6,.006),(2.2,5.6,.012),mat('hali','#5e1a1f',.95,var=.35,vs=6,bump=.7,bs=60),root); go=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); [box((x,.6,.012),(.06,5.6,.012),go,root) for x in(-1.02,1.02)]
    recol(kaf='#c9a24a',sash='#8e1420',turb='#f6f1e4',hair='#6a5f55',skin='#c98f68',capm='#1f5a4c',boot='#5a2a16'); b,m=stander(root,(-.18,1.3,0),.10); recol(capm='#9c2018',turb='#efe6d2'); su=Sultan(root,(.62,-.82,0),pi+.30); duzelt(su); kb=empty('ystk',m.t); kd=mat('kadife2','#8e1420',.9,var=.15,vs=9,bump=.3,bs=60,sheen=.8); sph((0,0,0),(.20,.15,.055),kd,kb,seg=34); [sph((sx*.19,sy*.12,0),.020,go,kb) for sx in(-1,1) for sy in(-1,1)]; h=ham(kb,.080); h.location=(0,0,.115); G=Glint(kb,6,8,.13)
    [mum(root,x,2.1,3) for x in(-1.55,1.55)]; LL=[light('POINT',(x,1.9,1.6),40,'#ff9c4a',.05,root) for x in(-1.5,1.5)]; [setattr(l,'visible_glossy',False) for l in LL]; lamp(80,root,(-2.2,-2.2,3.3),1.3,'#ffd8ae',to=(-.1,.9,1.3)); lamp(30,root,(2.4,-2.6,2.8),1,'#ffcf9c',to=(.6,-.8,1.4)); gl=light('AREA',(-.4,-1.2,2.4),14,'#fff4dc',.22,root); (aim(gl,(-.1,.6,1.2)), setattr(gl,'visible_glossy',False)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.4
    def up(t):
        [setattr(l.data,'energy',40*(1+.16*MN.noise(V((t*6,i*9,0))))) for i,l in enumerate(LL)]; w=fr(t,0,1.15); b.location.y=lerp(1.55,.78,w); b.location.z=.86+.018*abs(math.sin(t*6.5))*(1-fr(t,.9,1.2)); bow=fr(t,1.15,1.75); m.t.rotation_euler.x=.05+.20*bow; C=V((0,-.40,.27+.10*bow)); kb.location=C; kb.rotation_euler.x=-.05-.12*bow; h.rotation_euler=(.35,0,t*.7); [m.arm(sx,C+V((sx*.17,.05,-.045)),(-sx*.35,-1,.05),(0,.1,-1),.25,(sx*.9,.1,-.5)) for sx in(-1,1)]; G.at(t,[V((.04,-.08,.17)),V((-.05,-.08,.13)),V((.0,-.07,.20))],cam)
        m.head.o.rotation_euler=(.02+.20*bow,0,.10); m.head.look(.12,-.10*(1-bow)+.05); m.head.face(.5,0,.05); m.head.blink(.28+.25*bow+.7*bump_(t,.8,.08)); q=fr(t,1.5,2.1); su.o.rotation_euler=(.05*q,0,pi+.30-.10*q); e=ease(t/D); cam.location=mixv((-.10,-3.45,1.80),(-.22,-3.0,1.74),e); aim(cam,mixv((.16,.6,1.36),(.17,.6,1.30),e)); cam.data.lens=lerp(27,29,e); cam.data.dof.focus_distance=(cam.location-V((-.15,.5,1.3))).length
    return up
# 6 ham taş çatlar, içinden elmas doğar
def s6(sc,cam,D):
    dark(sc,(.012,.014,.022)); root=empty('r'); w=mat('zm','#1a1014',.25,coat=.6); mesh('ayak',*lathe([(.30,-.42),(.30,-.36),(.10,-.32),(.07,-.24),(.13,-.205),(.13,-.19),(.001,-.19)],48),mat('brass','#b8862f',.3,.9),root); box((0,.6,-.46),(6,5,.08),w,root); rt=empty('rt',root); h=ham(rt,.185); K=Kasikci(rt,.36); G=Glint(root,9,9,.17); r=random.Random(6); S=[]
    for i in range(26): o=facet([(0,0,1),(.9,0,-.5),(-.5,.8,-.5),(-.4,-.8,-.5)],[(0,1,2),(0,2,3),(0,3,1),(1,3,2)],root,True,i,'krk'); a=r.uniform(0,6.28); z=r.uniform(-.8,1); S.append((o,V((math.cos(a),math.sin(a)-.25,z)).normalized(),r.uniform(.7,1.5),r.uniform(.018,.045),r.uniform(4,11)))
    A=[light('AREA',p,e,c,z,root) for p,e,c,z in(((-1.2,-1.5,1.1),20,'#fff2dc',.35),((1.3,-1.1,.5),12,'#9cc4ff',.3),((.2,.9,1.3),16,'#ffd08a',.4),((0,-1.6,-.2),5,'#ffffff',.25))]; [(aim(a,(0,0,0)),setattr(a,'visible_camera',False)) for a in A]; fl=light('POINT',(0,-.35,.0),0,'#fff0cc',.08,root); T1=min(1.35,D*.42); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=5
    def up(t):
        q=fr(t,T1-.06,T1+.06); sh=.010*math.sin(t*70)*fr(t,T1-.6,T1)*(1-q); h.location=(sh,0,0); h.rotation_euler=(.3,.2,t*.9); h.scale=(max(1e-3,1-q),)*3; [setattr(o,'hide_render',q>=.99) for o in h.children]; k=fr(t,T1,T1+.35); pop=k*(1+.22*math.sin(pi*min(1,(t-T1)/.45)) if t>T1 else 1); K.o.scale=(max(1e-3,pop),)*3; K.e.children[0].hide_render=k<=0; K.o.rotation_euler=(0,0,.55*math.sin((t-T1)*1.5+.4)); K.o.location.z=.11*k; K.ring(fr(t,T1+.35,T1+1.35) if t>T1 else 0)
        for o,d,v,z,wv in S: tt=t-T1; o.hide_render=tt<=0 or tt>1.1; T_=max(0,tt); o.location=d*(.16+v*T_*1.1)+V((0,0,-1.3*T_*T_)); o.rotation_euler=(T_*wv,T_*wv*.7,1); o.scale=(z*max(.05,1-T_*.8),)*3
        fl.data.energy=30*max(0,1-abs(t-T1-.05)/.30); G.at(t,[V(v) for v in((.10,-.16,.16),(-.12,-.15,.06),(.06,-.16,-.12),(-.05,-.15,.21),(.2,-.1,-.02),(-.2,-.1,-.12))],cam,fr(t,T1,T1+.3)+.35*(t<T1)); e=ease(t/D); cam.location=mixv((-.30,-1.55,.32),(.10,-2.05,.10),e); aim(cam,(0,0,lerp(-.05,-.12,e))); cam.data.lens=lerp(28,27,e); cam.data.dof.focus_distance=(cam.location-V((0,-.1,0))).length
    return up
# 7 Topkapı hazinesi: elmas ve yanında tahta kaşık
def s7(sc,cam,D):
    dark(sc,(.024,.028,.045)); root=empty('r'); tiles(root,-1.8,1.8,1.0,-1.2,2.7); st=mat('mermer','#cfc6b4',.4,var=.16,vs=3,bump=.2,bs=22,coat=.3); go=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); box((0,.25,-.32),(3.2,1.3,.14),st,root,bev=.015)
    for sx in(-1,1): cyl((sx*.98,.52,-.25),.085,1.55,st,root,n=30); mesh('bs',*lathe([(.13,0),(.13,.06),(.09,.12)],30),go,root).location=(sx*.98,.52,-.25); mesh('bs2',*lathe([(.09,0),(.14,.10),(.14,.15)],30),go,root).location=(sx*.98,.52,1.25)
    mesh('kmr',*tube([(sx*.98 if 0 else x,.52,z) for x,z in((-.98,1.42),(-.93,1.72),(-.62,2.05),(0,2.30),(.62,2.05),(.93,1.72),(.98,1.42))],.075,14,50),st,root); kd=mat('kadife2','#8e1420',.9,var=.15,vs=9,bump=.3,bs=60,sheen=.8); mesh('ms',*lathe([(.44,-.25),(.42,-.16),(.30,-.06),(.24,.02),(.001,.03)],48,lambda a,z:(1+.015*math.sin(12*a),.62+.015*math.sin(12*a))),kd,root); torus((0,0,-.235),.44,.018,go,root).scale=(1,.64,1)
    K=Kasikci(root,.40); K.ring(1); K.o.location=(0,-.06,.42); k=kasik(root,2.35,1); G=Glint(root,9,10,.17); [mum(root,x,.20,1.5) for x in(-.70,.70)]; [setattr(o,'location',(o.location.x,o.location.y,-.25)) for o in root.children if o.name.split('.')[0]=='c' and o.type=='EMPTY']
    A=[light('AREA',p,e,c,z,root) for p,e,c,z in(((-1.2,-1.6,1.8),24,'#fff2dc',.35),((1.4,-1.3,1.0),12,'#9cc4ff',.3),((0,-2,.3),7,'#ffffff',.3))]; [(aim(a,(0,0,.4)),setattr(a,'visible_camera',False)) for a in A]; LL=[light('POINT',(x,.10,.45),7,'#ff9c4a',.03,root) for x in(-.70,.70)]; [setattr(l,'visible_glossy',False) for l in LL]; lamp(36,root,(-1.5,-1.4,2.6),1.2,'#ffcf9c',to=(0,.6,.8)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=5; T1=D*.52
    def up(t):
        [setattr(l.data,'energy',7*(1+.18*MN.noise(V((t*6,i*9,0))))) for i,l in enumerate(LL)]; s=fr(t,T1,T1+.7); K.o.rotation_euler=(0,0,.38*math.sin(t*1.1)); K.o.location=(-.26*s,-.06,.42+.01*math.sin(t*2)); k.location=(lerp(1.15,.44,s),-.10,.34+.01*math.sin(t*2+1)); k.rotation_euler=(0,(1-s)*1.2+.02*math.sin(t*2),-.10); [setattr(c,'hide_render',s<=0) for c in k.children]; c=K.o.location; G.at(t,[c+V(v) for v in((.10,-.18,.18),(-.14,-.17,.06),(.06,-.18,-.14),(-.05,-.17,.24),(.24,-.1,-.02),(-.22,-.1,-.14))],cam)
        e=ease(t/D); cam.location=mixv((-.22,-1.30,.58),(.03,-2.60,.62),ease(t/(D*.8))); aim(cam,mixv((0,0,.42),(.05,.1,.42),e)); cam.data.lens=lerp(27,27,e); cam.data.dof.focus_distance=(cam.location-V((0,-.1,.4))).length
    return up
# 8 soru: adam üç kaşıkla, kaşıkçı on akçeyle
def s8(sc,cam,D):
    sunset(sc,1.0,2.6,1.7); root=empty('r'); H=pazar(root); b,m=garip(root,(-.52,-.55,0),.42); b2,m2=usta(root,(.42,-.62,0),-.42); K=[kasik(m.t,.92,i) for i in range(3)]; ke=empty('ks2',m2.t); C=[akce(ke,(.026*math.cos(i*2.4)*(.4+.1*(i%5)),.026*math.sin(i*2.4)*(.4+.1*(i%5)),.007*i),.034,i) for i in range(10)]; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.4; T1=D*.55
    def up(t):
        hsal(H,t); q=fr(t,T1,T1+.35); W2=V((.17,-.35,.30+.01*math.sin(t*3))); m.arm(1,W2,(-.25,-1,.1),(1,-.1,0),1.25,(.9,.1,-.5)); rahat(m,-1)
        for i,k in enumerate(K): f=(i-1)*.30; k.location=W2+V((-.055,-.10,.03))+V((math.sin(f)*.11,.012*i,math.cos(f)*.11)); k.rotation_euler=(.10,f,.1)
        W=V((-.10,-.36,.36)); m2.arm(-1,W,(.25,-1,.05),(0,.1,-1),.35,(-.9,.1,-.5)); ke.location=W+V((.025,-.095,.040)); rahat(m2,1); g=fr(t,.25,.7)*(1-q)
        m.head.o.rotation_euler=(.10*(1-g-q*0)*(1-q),0,.30*g-.42*q); m.head.look(.16*g,.08*(1-g)*(1-q)); m.head.face(.5+.6*q,.3*g,.10+.55*q); m.head.blink(.24-.14*q+.8*bump_(t,T1-.1,.08),.5*q); m2.head.o.rotation_euler=(.10*(1-g)*(1-q),0,-.30*g+.42*q); m2.head.look(-.16*g,.08*(1-g)*(1-q)); m2.head.face(.3+.8*q,.6*g,.05+.55*q); m2.head.blink(.28-.18*q+.8*bump_(t,T1-.05,.08),.5*q)
        for B,M in((b,m),(b2,m2)): M.t.rotation_euler=(.02+.01*math.sin(t*2),0,0)
        e=ease(t/D); cam.location=mixv((-.04,-4.45,1.56),(-.05,-4.12,1.60),e); aim(cam,mixv((-.05,-.4,1.34),(-.05,-.4,1.40),e)); cam.data.lens=28; cam.data.dof.focus_distance=(cam.location-V((0,-.75,1.5))).length
    return up
def gizli_isik(f):   # alan ışıkları kadraja girince beyaz leke yapmasın
    def g(sc,cam,D): u=f(sc,cam,D); [setattr(o,'visible_camera',False) for o in sc.objects if o.type=='LIGHT']; return u
    return g
ALL=dict(s0=s0,s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6,s7=s7,s8=s8); ALL={k:gizli_isik(f) for k,f in ALL.items()}; _k['ALL']=ALL
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
