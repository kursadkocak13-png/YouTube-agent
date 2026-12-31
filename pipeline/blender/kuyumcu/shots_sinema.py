# shots.py — "Kuyumcunun çırağı" sahneleri (özgün 3B; kişiler temsilî). Dükkân takımı: elmas (elmas_shots.py).
import elmas_shots as _E; globals().update({k:v for k,v in vars(_E).items() if not k.startswith('__')})
from lib3 import _M
from actor import hand
gold=lambda: mat('altin','#f6bb42',.26,.80,bump=.10,bs=60,emit='#c97a12',es=.16)
def sakla(m,pre): [setattr(o,'hide_render',True) for o in m.head.o.children if o.type=='MESH' and o.name.split('.')[0] in pre]
def sariksiz(m): [setattr(o,'hide_render',True) for o in list(m.head.o.children) if o.type=='MESH' and (o.name.startswith('cap') or (o.name.startswith('t') and o.data.materials and o.data.materials[0]==m.M['turb']))]
def ustad(root,loc,rot=0):   # Rum kuyumcu: lacivert sarık, kır sakal, deri önlük
    recol(kaf='#7a4a2a',sash='#c9842c',turb='#34507c',hair='#b9b2a6',skin='#c98f68',capm='#6a1719',boot='#4a2614'); b,m=stander(root,loc,rot); d=mat('onluk','#4a2816',.6,var=.35,vs=5,bump=.4,bs=40,coat=.15)
    n=24   # önlük iki parça: göğüslük gövdeye bağlı (eğilince birlikte döner), etek kalçaya bağlı
    for nm,par,Z in (('onlg',m.t,[(.45,.232),(.38,.230),(.30,.214),(.22,.218),(.14,.226),(.06,.235),(-.01,.238)]),('onl',b,[(.04,.239),(-.05,.245),(-.35,.305),(-.62,.335)])):
        vs=[(r*1.03*math.cos(a),r*.86*math.sin(a),z) for z,r in Z for a in [-pi/2+lerp(-.92,.92,i/n)*(.62 if z>.4 else .80 if z>.36 else 1) for i in range(n+1)]]
        mesh(nm,vs,[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1) for j in range(len(Z)-1) for i in range(n)],d,par).modifiers.new('s','SOLIDIFY').thickness=.010
    [setattr(o,'hide_render',True) for o in m.t.children if o.name.startswith('knot')]; return b,m
def cirak(root,loc,rot=pi,s=.86):   # genç şehzade: YALNIZ arkadan; önlük bağı sırtta fiyonk
    recol(kaf='#1f5f78',sash='#d9b25a',turb='#f4ecda',hair='#2a180f',skin='#d6a27c',capm='#a3201c',boot='#7a3a1c'); b,m=stander(root,loc,rot); b.location.z=loc[2]+.86*s; b.scale=(s,)*3; sakla(m,('mus','beard')); H=m.head.o; hm=m.M['hair']; sph((0,.026,.030),(.121,.116,.124),hm,H,seg=32); sph((0,.055,-.045),(.092,.080,.080),hm,H,seg=28); [mesh('tel',*tube([(.112*math.cos(a),.030+.108*math.sin(a),.05),(.108*math.cos(a),.034+.106*math.sin(a),-.03),(.088*math.cos(a),.050+.086*math.sin(a),-.112)],[.018,.017,.006],8,10,flat=.6),hm,H) for a in[pi*(i+.5)/11 for i in range(11)]]
    k=mat('bagk','#c9a06a',.8,var=.2,vs=9,bump=.4,bs=60); mesh('bg',*lathe([(.243,-.035),(.246,-.018),(.243,-.0)],48,lambda a,z:(1,.80),cap=False),k,b)
    for sx in(-1,1): mesh('fy',*tube([(0,.200,-.018),(sx*.055,.215,.020),(sx*.085,.212,-.012),(sx*.045,.212,-.040),(0,.200,-.018)],[.008,.016,.018,.014,.008],8,20,flat=.4),k,b); mesh('uc',*tube([(0,.203,-.02),(sx*.030,.225,-.10),(sx*.045,.245,-.20)],[.010,.014,.016],8,12,flat=.35),k,b)
    sph((0,.208,-.018),(.018,.014,.018),k,b,seg=14); return b,m
def hatun(root,loc,rot=pi):   # valide: YALNIZ arkadan; hotoz üstünden sırta inen sırma kenarlı tül
    recol(kaf='#6a2a6e',sash='#d9a441',turb='#f6f1e6',hair='#2a180f',skin='#dcaa86',capm='#d9a441',boot='#6a2a6e'); b,m=stander(root,loc,rot); [setattr(o,'hide_render',True) for o in m.head.o.children_recursive if o.type=='MESH']; y=mat('tul','#6b4c98',.75,var=.08,vs=5,bump=.35,bs=40,sheen=.7); g=mat('trimk','#d9a441',.34,.85,bump=.2,bs=60); go=empty('tl',m.t)
    f=lambda a,z:(1+(.016+.05*max(0,.52-z))*math.sin(12*a+z*5),.80+.10*min(1,max(0,z-.45)/.2)+(.016+.05*max(0,.52-z))*math.sin(12*a+z*5)); P=[(.300,.02),(.285,.14),(.268,.28),(.250,.42),(.215,.53),(.165,.61),(.142,.70),(.146,.80),(.140,.89),(.124,.97),(.112,1.05),(.095,1.095),(.05,1.112),(.001,1.115)]
    mesh('tl',*lathe(P,96,f,cap=False),y,go); mesh('tk',*lathe([(.299,.0),(.303,.010),(.303,.036),(.298,.046)],96,f,cap=False),g,go); torus((0,.0,1.035),.119,.009,g,go,n=60,k=10); [sph((.128*math.cos(a),.120*math.sin(a),1.035),.012,mat('inci','#f4efe6',.2,coat=.8),go,seg=12) for a in[2*pi*i/18 for i in range(18)]]
    for j,(z,r) in enumerate(((.12,.290),(.25,.274),(.38,.257))):
        for i in range(12): a=2*pi*(i+.5*(j%2))/12; w=f(a,z); sph((r*1.012*w[0]*math.cos(a),r*1.012*w[1]*math.sin(a),z),(.014,.014,.018),g,go,seg=8)
    return b,m
def temiz(root,X):   # ustanın başının arkasındaki raf eşyaları (saç gibi görünmesin)
    [setattr(o,'hide_render',True) for o in root.children if o.type=='MESH' and 1.5<o.location.y<1.75 and 1.32<o.location.z<1.80 and abs(o.location.x-X)<.27]
def tezgah(root,W=1.7,y=-.30):
    w=mat('desk','#5a3318',.5,var=.45,vs=2.2,bump=.3,bs=9,coat=.25); box((0,y,.87),(W,.86,.06),w,root,bev=.01); box((0,y+.02,.42),(W-.12,.74,.84),mat('plk','#4a2a14',.7,var=.45,vs=3,bump=.5,bs=18),root)
def ors(root,loc,s=1):   # küçük kuyumcu örsü
    e=empty('ors',root,loc); e.scale=(s,)*3; i=mat('demir','#4a4a4c',.35,.85,var=.3,vs=9,bump=.2); cyl((0,0,0),.085,.07,mat('kutuk','#6a4526',.8,var=.4,vs=6,bump=.6,bs=30),e,n=24); box((0,0,.095),(.09,.07,.05),i,e,bev=.008); box((0,0,.135),(.15,.075,.035),i,e,bev=.008); mesh('bz',*lathe([(.032,0),(.022,.05),(.004,.11)],20),i,e).matrix_basis=Matrix.Translation((.07,0,.135))@Matrix.Rotation(pi/2,4,'Y'); return e
def cekic(par): # sap orijinde -Z..+Z, baş +Z
    e=empty('ck',par); cyl((0,0,-.10),.011,.27,mat('sapm','#7a4a22',.5,var=.3,vs=9),e,n=14); mesh('cb',*lathe([(.014,-.055),(.022,-.05),(.022,.02),(.012,.04),(.016,.055)],18),mat('celik','#c9c7c2',.18,.9),e).matrix_basis=Matrix.Translation((0,0,.17))@Matrix.Rotation(pi/2,4,'X'); return e
def degnek(par,L=.78):   # sap ucu orijinde; ucu +Z
    e=empty('dg',par); w=mat('degnek','#8a5a2c',.55,var=.4,vs=9,bump=.45,bs=30); mesh('dn',*tube([(0,0,-.14),(0,0,0),(.006,.004,L*.35),(-.004,0,L*.68),(.004,0,L)],[.016,.0165,.0145,.0135,.010],14,40),w,e); [sph((.003,0,z),(.018,.018,.012),w,e,seg=12) for z in(.24,.47)]; return e
def bilezik(par,s=.05,kirik=.9):
    e=empty('blz',par); g=gold(); P=[(s*math.cos(a),s*math.sin(a),0) for a in[lerp(kirik/2,2*pi-kirik/2,i/28) for i in range(29)]]; mesh('bl',*tube(P,s*.16,12),g,e); [sph((P[i][0]*1.12,P[i][1]*1.12,0),s*.17,mat('ruby','#b00016',.1,coat=1),e,seg=12) for i in(6,14,22)]; return e
def altin(par,s=.034,rot=0): c=empty('al',par); g=gold(); cyl((0,0,0),s,.0075,g,c,n=22); torus((0,0,.0075),s*.80,.0024,g,c,n=22,k=6); sph((0,0,.0075),(s*.35,s*.35,.002),g,c,seg=10); c.rotation_euler.z=rot; return c
def yigin(n,s,R,seed=2):   # altın yığını noktaları: (x,y,z,eğim)
    r=random.Random(seed); O=[]; k=0
    while len(O)<n:
        q=R*(1-k*.17); m=max(1,int(5.2*(q/s)**1.25*.62)); [O.append((q*math.sqrt(r.random())*math.cos(a),q*math.sqrt(r.random())*.72*math.sin(a),k*.0115+.004,r.uniform(-.28,.28),r.uniform(-.28,.28))) for a in[2*pi*(j+r.random()*.7)/m for j in range(m)]]; k+=1
    return O[:n]
def tut(o,W,d): o.location=V(W); o.rotation_mode='QUATERNION'; o.rotation_quaternion=V(d).normalized().to_track_quat('Z','Y')
def demet(par,L=.74,n=70):   # altın tel demeti: sap orijinde, uçlar +Z; kırmızı kurdeleli
    e=empty('dm',par); g=gold(); r=random.Random(4); vs=[];fs=[]
    for i in range(n):
        a=r.uniform(0,2*pi); q=math.sqrt(r.random()); x0,y0=.020*q*math.cos(a),.020*q*math.sin(a); f=2.6+r.uniform(-.5,.9); l=L*r.uniform(.93,1.02); v,fc=tube([(x0*1.3,y0*1.3,-.13),(x0,y0,.0),(x0*1.5,y0*1.5,l*.5),(x0*f,y0*f,l)],.0026,5,9); b=len(vs); vs+=v; fs+=[tuple(k+b for k in F) for F in fc]
    mesh('tel',vs,fs,g,e); k=mat('kurdele','#b5201c',.45,sheen=.4); mesh('kr',*lathe([(.024,-.035),(.031,-.03),(.031,.045),(.025,.05)],28),k,e); torus((0,0,.10),.027,.006,k,e,n=28,k=8); return e
# --- gölge: duvarda koyu leke
def gm():
    if 'golge' in _M: return _M['golge']
    m=bpy.data.materials.new('golge'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); a=N.new('ShaderNodeBsdfTransparent'); d=N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(*lin('#120804'),1); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=.86; L.new(a.outputs[0],x.inputs[1]); L.new(d.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); _M['golge']=m; return m
def duz(par,P,y=0): return mesh('gp',[(x,y,z) for x,z in P],[tuple(range(len(P)))],gm(),par,smooth=False)
def govde_g(): # tek parça padişah silueti (arkadan): kürklü kaftan + büyük kavuk
    R=[(.60,-1.25),(.55,-.55),(.50,-.10),(.46,.12),(.42,.22),(.31,.295),(.17,.325),(.13,.34),(.125,.40),(.20,.43),(.275,.50),(.300,.60),(.275,.70),(.20,.765),(.135,.80),(.125,.90),(.09,.965),(0,.985)]
    S_=[(p.x,p.z) for p in spline([(x,0,z) for x,z in R],90)]; return S_+[(-x,z) for x,z in S_[::-1][1:]]
# ---------------------------------------------------------------- 0 kanca: usta değneği tezgâha indirir; çırak (arkadan) irkilir
EL=eval(os.environ['EL']) if 'EL' in os.environ else ((.34,-.20,.54),(.15,-.15,1),(.9,-.5,.1))
def s0(sc,cam,D):
    dark(sc,(.03,.026,.03)); root=empty('r'); mat('siva2','#5c6470',.95,var=.22,vs=1.8,bump=.4,bs=14); fl=dukkan(root); temiz(root,0.23); tezgah(root); tz=terazi(root,(.66,-.02,.90),.90); b,m=ustad(root,(.20,.42,0),-.10); c,n=cirak(root,(-.29,-1.08,0),pi-.30); dg=degnek(root); dg.rotation_mode='QUATERNION'; bl=bilezik(root,.062); br2=bilezik(root,.045,3.4); G=Glint(root,4,3,.09); r=random.Random(5); J=[(altin(root,.026,i),V((r.uniform(-.38,.42),r.uniform(-.58,-.40),.90)),r.uniform(.6,1.2),r.uniform(-6,6)) for i in range(7)]; lamp(85,root,(-.6,-2.6,2.5),.9,'#ffe4c8',to=(.2,.4,1.55)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=4; T0=.36
    def up(t):
        fl(t); a=1-min(1,max(0,(t-.10)/.26))**2; k=fr(t,T0+.30,T0+.75); q=fr(t,D*.62,D*.62+.35); sh=.012*math.sin(t*26)*k
        U=V((-.13,.06,1.92)); DN=V((.02,-.20,1.03)); YM=V((-.16,.02,1.80)); W=U.lerp(DN,1-a).lerp(YM,k); du=V((-.25,.35,1)); dd=V((.42,-.90,-.08)); dy=V((.18,-.38,1)); d=du.lerp(dd,1-a).lerp(dy,k)+V((sh*3,0,0)); arm2(b,m,-1,W,d.cross(V((0,1,.2))) if 0 else V((.35,-.85,.35)).lerp(V((.2,-1,-.1)),(1-a)*(1-k)),V((-1,-.2,.2)),1.25,(-1,.2,-.3)); tut(dg,W+V((.035,-.075,.02)),d)
        arm2(b,m,1,V((.54,-.06,1.10)).lerp(V((.35,-.02,1.30)),k),V((-.3,-1,-.2)).lerp(V((-1,-.15,.15)),k),V((0,0,1)).lerp(V((0,-1,.1)),k),.35,(.9,.2,-.4))
        im=max(0,t-T0); s=math.exp(-im*3.2)*(im>0); m.t.rotation_euler=(.02+.20*(1-a)*(1-k),0,.04*math.sin(t*2)); m.head.o.rotation_euler=(.10+.08*(1-a)*(1-k)+.03*math.sin(t*9)*k,0,-.10+.02*math.sin(t*23)*s); m.head.look(-.18,.12); m.head.face(-.1,1.5,.25+.55*abs(math.sin(t*8.5))*(t>.15)); m.head.blink(.32+.6*bump_(t,T0,.07)+.7*bump_(t,D*.80,.08))
        h=.045*bump_(im,.09,.09)*(im>0); g=fr(t,T0,T0+.10); c.location=(-.29-.03*g,-1.08-.10*g*(1-.4*q),.86*.86+h-.03*g); c.rotation_euler=(.06*g,0,pi-.30); n.t.rotation_euler.x=-.10*g; n.head.o.rotation_euler=(.10*(1-g)+.16*g,.03*math.sin(t*17)*g*(1-q),.04); [n.arm(sx,V((sx*.30,-.12,.02)).lerp(V((sx*EL[0][0],EL[0][1],EL[0][2])),g),V((sx*.1,-.25,-1)).lerp(V((sx*EL[1][0],EL[1][1],EL[1][2])),g),V((sx,0,.1)).lerp(V((sx*EL[2][0],EL[2][1],EL[2][2])),g),.45,(sx*.95,.25,-.4)) for sx in(-1,1)]
        for o,p,v,w in J: z=max(0,v*1.5*im-4.6*im*im) if im<v/3.0+.02 else 0; o.location=p+V((0,0,z*.9)); o.rotation_euler=(w*im if z>0 else 0,0,0)
        zb=max(0,1.7*im-4.8*im*im) if im<.36 else 0; bl.location=(.13,-.44,.912+zb*.8); bl.rotation_euler=(zb*7,0,.5); br2.location=(.27,-.50,.910+zb*.5); br2.rotation_euler=(0,zb*6,2.2); G.at(t,[V((.13,-.50,.96)),V((.27,-.55,.95)),V((.0,-.5,.95))],cam,.8); tz(.05*math.sin(t*2)+.20*math.sin(im*13)*s)
        e=ease(t/D); cam.location=mixv((.14,-3.05,1.70),(.12,-2.72,1.76),e)+V((.016*math.sin(im*52),0,.024*math.cos(im*47)))*s; aim(cam,mixv((.04,.1,1.42),(.06,.2,1.46),e)); cam.data.lens=27; cam.data.dof.focus_distance=(cam.location-V((0,.3,1.6))).length
    return up
# 1 çırak örste çekiç sallar (arkadan); mum ışığında duvardaki gölgesi büyük bir padişaha dönüşür
def s1(sc,cam,D):
    dark(sc,(.020,.018,.024)); root=empty('r'); wl=mat('siva3','#a8794a',.95,var=.20,vs=1.6,bump=.35,bs=14); box((0,1.30,2),(8,.2,4.6),wl,root); box((0,-1,-.03),(8,6,.06),mat('hali','#5e1a1f',.95,var=.35,vs=6,bump=.7,bs=60),root); tezgah(root,1.6,-.02); ors(root,(.02,-.10,.90),1.25); yz=bilezik(root,.050,.5); yz.location=(.02,-.10,1.108); c,n=cirak(root,(-.06,-.82,0),pi,.88); ck=cekic(root); G=Glint(root,5,6,.10); an=candle(root,(-.52,-.24,.90),16); candle(root,(.60,-.22,.90),7); [canak(root,(x,.16,.90),.10,q) for x,q in((-.30,'#2f6a70'),(.38,'#7d3f22'))]
    g=empty('glg',root,(0,1.188,1.10)); duz(g,govde_g()); tu=empty('sor',g,(.12,-.002,.70)); Q_=spline([(0,0,0),(.03,0,.17),(.10,0,.32),(.21,0,.40),(.29,0,.34)],30); W_=interp([.012,.052,.066,.056,.006],30); L_=[];R_=[]
    for i,p in enumerate(Q_): d_=(Q_[min(30,i+1)]-Q_[max(0,i-1)]).normalized(); q_=V((-d_.z,0,d_.x))*W_[i]*(1+.10*math.sin(i*2.6)); L_.append(p+q_); R_.append(p-q_)
    mesh('sg',L_+R_,[(i,i+1,32+i,31+i) for i in range(30)],gm(),tu,smooth=False); sph((0,0,-.02),(.036,.004,.046),gm(),tu,seg=16)
    W1=lamp(64,root,(-1.5,-1.6,1.2),.7,'#ffb060',to=(0,1.2,2.0)); lamp(34,root,(1.5,-2.8,2.6),1.1,'#8fa8ff',to=(0,-.6,1.2)); lamp(38,root,(-1.4,-2.6,2.3),.9,'#ffd0a0',to=(0,-.7,1.3)); hl=light('AREA',(0,.55,2.0),30,'#ffb868',1.6,root); aim(hl,(0,1.3,2.0)); hl.visible_camera=False; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=5; T1=D*.46; TS=T1+.42; P0=.42
    SP=[(sph((0,0,0),.007,glow('kvl','#ffc860',14),root,seg=6),i) for i in range(16)]; rr=random.Random(3); VV=[V((rr.uniform(-1,1),rr.uniform(-.6,.4),rr.uniform(.4,1.4))) for _ in SP]
    def up(t):
        an(t); q=fr(t,T1,T1+.75); st=fr(t,T1-.12,T1+.1); ph=(t%P0)/P0; hit=.5-.5*math.cos(2*pi*ph) if ph<.999 else 0; hh=hit*(1-st)+.35*st   # 0 vuruş, 1 yukarı
        W=V((.17,-.38,1.24)).lerp(V((.27,-.42,1.56)),hh); d=V((-.52,.80,-.12)).lerp(V((-.05,.45,1)),hh); arm2(c,n,-1,W,V((-.35,.9,.1)).lerp(V((-.2,.6,.8)),hh),V((1,.2,.3)),1.25,(1,-.6,-.4)); tut(ck,W+V((-.03,.075,.02)),d); arm2(c,n,1,V((-.16,-.36,1.13)),(.55,.9,-.1),(-.3,0,1),.7,(-1,-.5,-.4)); n.t.rotation_euler.x=.10-.03*st; n.head.o.rotation_euler=(.26-.30*st,0,.03*math.sin(t*2)); 
        tk=(t%P0); 
        for (o,i),v in zip(SP,VV): o.hide_render=tk>.24 or t<.03 or (t>T1-.05); o.location=V((.02,-.12,1.125))+v*tk*1.5-V((0,0,3.2*tk*tk))
        s=lerp(.72,1.52,q)+.012*math.sin(t*5)+.05*math.sin(pi*fr(t,T1+.55,T1+.95)); g.scale=(s*lerp(.78,1,q),1,s); g.location=(lerp(-.10,.06,q)+.01*math.sin(t*3.1),1.188,lerp(1.02,1.36,q)); u=fr(t,TS,TS+.35); tu.scale=(max(.001,u*(1+.15*math.sin(pi*u))),1,max(.001,u*(1+.15*math.sin(pi*u)))); tu.rotation_euler.y=.10*math.sin(t*4)*u; [setattr(o,'hide_render',u<=0) for o in tu.children]; W1.data.energy=64*(1+.10*MN.noise(V((t*6,0,0)))); G.at(t,[V((.02,-.17,1.15)),V((-.03,-.17,1.12))],cam,.7)
        e=ease(t/D); cam.location=mixv((.10,-2.55,1.42),(.02,-3.70,1.62),e); aim(cam,mixv((.0,.0,1.30),(.02,.5,1.72),e)); cam.data.lens=27; cam.data.dof.focus_distance=(cam.location-V((0,-.2,1.4))).length
    return up
# 2 valide (yaşmaklı) keseyi boşaltır, altınlar tezgâha dökülür
def kese(par):
    e=empty('kse',par); k=mat('kesek','#6d1c5a',.7,var=.2,vs=9,bump=.35,bs=60,sheen=.7); mesh('ks',*lathe([(.030,.0),(.034,.012),(.028,.03),(.075,.10),(.098,.17),(.085,.235),(.04,.262),(.001,.268)],36,lambda a,z:1+.05*math.sin(8*a)*(z<.12)),k,e); torus((0,0,.028),.033,.007,mat('trimk','#d9a441',.34,.85),e,n=26,k=8); return e   # ağzı orijinde (-Z'ye döker)
def s2(sc,cam,D):
    dark(sc,(.03,.026,.03)); root=empty('r'); mat('siva2','#5c6470',.95,var=.22,vs=1.8,bump=.4,bs=14); fl=dukkan(root); temiz(root,-0.19); tezgah(root); b,m=ustad(root,(-.18,.44,0),.12); h,v=hatun(root,(.40,-1.18,0),pi+.34); ks=kese(root); G=Glint(root,8,7,.10); N=100; Y=yigin(N,.036,.25); C=[altin(root,.036,i*.7) for i in range(N)]; r=random.Random(8); B=V((-.12,-.36,.90)); ors(root,(-.66,-.10,.90),.95); lamp(26,root,(-.1,-1.2,2.3),.5,'#ffe2b0',to=(-.12,-.36,.9)); lamp(62,root,(-1.0,-2.6,2.4),.8,'#ffe4c8',to=(-.2,.4,1.5)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.6; t0,t1=.30,D*.72; TS=[t0+(t1-t0)*i/N for i in range(N)]; X=[(r.uniform(-.03,.03),r.uniform(-.03,.03),r.uniform(4,11)) for _ in range(N)]
    def up(t):
        fl(t); q=fr(t,0,.30); e2=fr(t,t1-.05,t1+.35); M=V((-.08,-.42,1.27+.02*math.sin(t*13)*(1-e2))); ks.location=M; ks.rotation_euler=(.25*math.sin(t*9)*.3-.25,lerp(.9,.35,q)+.25*e2,0); 
        W=M+V((.14,-.14,.10)); arm2(h,v,1,W,(-.75,.65,.0),(-.1,-.2,1),.75,(-.6,-.3,-1)); arm2(h,v,-1,V((.52,-.86,1.12+.03*math.sin(t*3))),(-.3,.9,.3),(.3,.2,1),.3,(1,-.3,-.4)); v.t.rotation_euler=(.10,0,.03*math.sin(t*2.2)); v.head.o.rotation_euler=(.06,0,0); h.location.y=-1.18+.02*math.sin(t*2.2)
        for i,(c,(x,y,z,rx,ry)) in enumerate(zip(C,Y)):
            u=(t-TS[i])/.24; [setattr(o,'hide_render',u<=0) for o in c.children]; a=max(0,min(1,u)); p=B+V((x,y,z)); s=M+V((X[i][0],X[i][1],-.02)); w=s.lerp(p,a); w.z=lerp(s.z,p.z,a*a); w.z+=.03*max(0,math.sin(pi*min(1,max(0,(u-1)/.7))))*(u>1); c.location=w; c.rotation_euler=(rx+X[i][2]*(1-a),ry+X[i][2]*.6*(1-a),i*.7)
        arm2(b,m,-1,V((-.40,.02,1.14)),(.9,-.5,.1),(0,-.6,.8),.5,(-1,.2,-.4)); arm2(b,m,1,V((.10,-.0,1.19)),(-.9,-.4,.1),(0,-.7,.7),.5,(.9,.4,-1)); w=fr(t,D*.45,D*.6); m.head.o.rotation_euler=(.16-.08*w,.04*math.sin(t*1.5),.10+.14*w); m.head.look(.0+.12*w,.16*(1-w)); m.head.face(.4,.7,.05); m.head.blink(.22+.7*bump_(t,D*.55,.09)); G.at(t,[B+V(p) for p in((.05,-.16,.08),(-.10,-.12,.05),(.12,-.12,.05),(0,-.05,.12),(-.04,-.18,.03))],cam,fr(t,.6,1.2))
        e=ease(t/D); cam.location=mixv((-.20,-3.00,1.80),(-.12,-3.60,1.86),e); aim(cam,mixv((.0,-.1,1.20),(.02,.0,1.28),e)); cam.data.lens=27; cam.data.dof.focus_distance=(cam.location-V((-.1,-.1,1.35))).length
    return up
# 3 usta başını sallar, altın yığınını çırağın (arkadan) önüne sürer
def s3(sc,cam,D):
    dark(sc,(.03,.026,.03)); root=empty('r'); mat('siva2','#5c6470',.95,var=.22,vs=1.8,bump=.4,bs=14); fl=dukkan(root); temiz(root,0.03); tezgah(root); b,m=ustad(root,(.05,.40,0),0); c,n=cirak(root,(-.40,-1.22,0),pi-.24); Yg=empty('yg',root); N=100; lamp(26,root,(.1,-1.2,2.3),.5,'#ffe2b0',to=(0,-.4,.9)); [((lambda o,p:(setattr(o,'location',p[:3]),setattr(o,'rotation_euler',(p[3],p[4],i*.7))))(altin(Yg,.036),p)) for i,p in enumerate(yigin(N,.036,.25))]; G=Glint(root,7,9,.11); lamp(80,root,(-.6,-2.6,2.5),.9,'#ffe4c8',to=(.1,.4,1.5)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.8; T1=D*.46; T2=D*.72
    def up(t):
        fl(t); k=fr(t,T1,T2); no=1-fr(t,T1-.25,T1); B=V((.10,-.22,.90)).lerp(V((-.02,-.48,.90)),k); Yg.location=B; s=math.sin(t*9.0)*no
        W0=V((-.24,.02,1.36)); f=V((-.05+.10*s,-.25,1)); W1=B+V((-.16,.24,.075)); w=fr(t,T1-.28,T1); arm2(b,m,-1,(W0+V((.05*s,0,0))).lerp(W1,w),f.lerp(V((.25,-1,-.15)),w),V((0,1,.1)).lerp(V((-.4,.1,1)),w),(lerp(.08,.25,w),)*5 if w>.5 else (.02,1.25,1.3,1.3,1.0),(-1,.2,-.4)); arm2(b,m,1,V((.34,-.02,1.02)).lerp(B+V((.18,.24,.075)),w),(-.25,-1,-.15),(.4,.1,1),.25,(1,.2,-.4)); m.t.rotation_euler.x=.05+.20*k
        m.head.o.rotation_euler=(.06+.10*k,0,.20*s+(-.16)*w); m.head.look(-.16*w,.14*w); m.head.face(.2+.7*k,.8*(1-k),.10+.35*abs(math.sin(t*8))*no+.10*k); m.head.blink(.40*no*.6+.14+.7*bump_(t,T2+.2,.08),.2*k)
        g=fr(t,T2-.1,T2+.3); n.head.o.rotation_euler=(.02+.22*g,0,.08*math.sin(t*1.6)); n.t.rotation_euler.x=.05*g; [n.arm(sx,(sx*.30,-.12,.0),(sx*.1,-.25,-1),(sx,0,.1),.45,(sx*.95,.25,-.4)) for sx in(-1,1)]
        G.at(t,[B+V(p) for p in((.05,-.16,.08),(-.10,-.12,.05),(.12,-.12,.05),(0,-.05,.12),(-.04,-.18,.03))],cam); e=ease(t/D); cam.location=mixv((.10,-3.60,1.90),(.10,-3.15,1.98),e); aim(cam,mixv((.0,.1,1.30),(.0,.0,1.22),e)); cam.data.lens=27; cam.data.dof.focus_distance=(cam.location-V((.05,.2,1.5))).length
    return up
# 4 hadde: altın tel delikten çekilir, teller tezgâhta çoğalır
def el(par,yon=1):   # mavi yenli sağ el, parmaklar -X'e; bilek (.14,0,.02) dolayında
    e=empty('elk',par); kc=mat('ckaf','#1f5f78',.75,var=.18,vs=5,bump=.25,bs=60,sheen=.4); mats(); recol(skin='#d6a27c') if 0 else None
    mesh('hnd',*hand(None,V((.135,-.015,.035)),V((-1,.12,-.10)),V((.10,-.35,1)),-1,(1.0,1.05,1.1,1.1,.75),k=1.0),mats()['skin'],e); mesh('yen',*tube([(.150,-.020,.040),(.30,-.10,.075),(.52,-.26,.15),(.95,-.60,.34)],[.054,.075,.105,.140],26,30,fold=.04),kc,e); mesh('kur',*tube([(.140,-.016,.037),(.175,-.034,.046)],[.060,.063],24,3),mat('trim','#d9a441',.38,.75,bump=.3,bs=90),e); return e
def pense(par):   # küçük kıskaç; ağzı orijinde, kollar +X
    e=empty('pns',par); i=mat('demir','#4a4a4c',.35,.85,var=.3,vs=9,bump=.2)
    for s in(-1,1): mesh('pk',*tube([(-.005,0,s*.004),(.03,0,s*.012),(.05,0,-s*.004),(.11,0,-s*.020),(.20,0,-s*.016)],[.006,.010,.010,.008,.007],10,20),i,e)
    sph((.045,-.012,0),.010,i,e,seg=12); return e
def s4(sc,cam,D):
    dark(sc,(.03,.026,.03)); root=empty('r'); mat('siva2','#5c6470',.95,var=.22,vs=1.8,bump=.4,bs=14); fl=dukkan(root); temiz(root,-0.15); tezgah(root,2.4); recol(skin='#c98f68'); b,m=ustad(root,(-.10,.62,0),-.05); g=gold(); i_=mat('demir','#4a4a4c',.35,.85,var=.3,vs=9,bump=.2)
    H=empty('hd',root,(-.24,-.34,.90)); box((0,0,.015),(.10,.34,.03),mat('kutuk','#6a4526',.8,var=.4,vs=6,bump=.6,bs=30),H,bev=.006); box((0,0,.115),(.020,.30,.18),i_,H,bev=.006); [[cyl((.004,-.12+.04*j,.065+.045*k),.0085-.0012*k,.008,mat('delik','#050404',.9),H,n=12,rot=(0,pi/2,0)) for j in range(7)] for k in range(3)]; yh=-.34; zh=.90+.110
    rod=mesh('rod',*tube([(0,0,0),(1,0,0)],.0105,12),g,root); wire=mesh('wr',*tube([(0,0,0),(1,0,0)],.0042,8),g,root); E=el(root); Pn=pense(root); r=random.Random(6); N=60; T=[]
    for k in range(N): y=lerp(-.70,-.47,(k%20)/19+0)+r.uniform(-.004,.004); z=.9035+.0062*(k//20); a=r.uniform(-.012,.012); x=.30+r.uniform(-.015,.015); o=mesh('t',*tube([(-.36,-a*36*.36/.36*.36,0),(0,0,.001),(.36,a*.36,0)],.0030,6,10),g,root); o.location=(x,y,z); T.append(o)
    G=Glint(root,9,12,.075); lamp(52,root,(.9,-2.2,2.2),.7,'#ffe0b4',to=(.1,-.4,.95)); gl=light('AREA',(-.8,-1.5,1.7),16,'#fff4dc',.22,root); (aim(gl,(.1,-.5,.95)), setattr(gl,'visible_glossy',True), setattr(gl,'visible_camera',False)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.6; P0=.62
    def up(t):
        fl(t); n=int(t/P0); f=(t/P0)%1; pull=ease(f/.70) if f<.70 else 1-ease((f-.70)/.30); x=lerp(-.17,.40,pull); vib=.0025*math.sin(t*60)*(f<.70); setmesh(wire.data,*tube([(-.24,yh,zh),((-.24+x)/2,yh,zh+vib),(x,yh,zh)],.0042,8)) ; wire.hide_render=f>=.74; L=.62-.17*pull if f<.70 else .45+.17*fr(f,.74,1); setmesh(rod.data,*tube([(-.24-L,yh,zh-.004),(-.24,yh,zh)],.0105,12)); E.location=(x+.10,yh,zh); Pn.location=(x-.01,yh,zh); E.rotation_euler=(0,.03*math.sin(t*9),0)
        u=t/D; k=int(N*min(1,(u/.86))**1.25)
        for j,o in enumerate(T): o.hide_render=j>=k
        G.at(t,[V((-.24,yh-.02,zh+.02)),V((.10,-.62,.93)),V((.35,-.55,.93)),V((.52,-.66,.93)),V((.22,-.50,.93)),V((-.02,yh-.02,zh+.01))],cam); m.t.rotation_euler.x=.30; m.head.o.rotation_euler=(.12,.04*math.sin(t*2),.05-.04*math.sin(t*1.2)); m.head.look(.05,.22); m.head.face(.9,0,.08+.08*math.sin(t*3)); m.head.blink(.18+.7*bump_(t,D*.4,.09),.1); arm2(b,m,-1,V((-.46,.0,.96)),(.3,-1,-.1),(0,0,1),.25,(-1,.2,-.3)); arm2(b,m,1,V((.24,.05,.96)),(-.3,-1,-.1),(0,0,1),.25,(1,.2,-.3))
        e=ease(t/D); cam.location=mixv((-.02,-1.62,1.62),(.20,-1.92,1.92),e); aim(cam,mixv((.00,-.18,1.10),(.10,-.16,1.10),e)); cam.data.lens=28; cam.data.dof.focus_distance=(cam.location-V((.05,-.45,.95))).length
    return up
# 5 usta altın demetle çırağın çizme tabanlarına iki kez dokunur
VUR=(.42,.62)
def s5(sc,cam,D):
    dark(sc,(.03,.026,.03)); root=empty('r'); mat('siva2','#5c6470',.95,var=.22,vs=1.8,bump=.4,bs=14); fl=dukkan(root); temiz(root,0.24); b,m=ustad(root,(.16,.62,0),-.10); c,n=cirak(root,(-.30,-.62,0),pi-.52,.88); c.location.z=.50; [setattr(o,'hide_render',True) for o in c.children if o.name.startswith(('hem','fy','uc'))]; [setattr(o,'hide_render',False) for o in c.children_recursive if o.name.startswith('sal')]; mn=mat('minder','#7a1f2a',.85,var=.2,vs=6,bump=.4,bs=40,sheen=.6); sph((-.30,-.62,.27),(.40,.36,.17),mn,root,seg=36); box((-.30,-.62,.10),(.62,.56,.20),mat('kutuk','#6a4526',.8,var=.4,vs=6,bump=.6,bs=30),root,bev=.02)
    ot=empty('ot',root,(.06,.02,.0)); box((0,0,.20),(.52,.34,.40),mat('desk','#5a3318',.5,var=.45,vs=2.2,bump=.3,bs=9,coat=.25),ot,bev=.02); sph((0,0,.42),(.27,.18,.07),mn,ot,seg=30); dm=demet(root); G=Glint(root,10,14,.15); K=[(sph((0,0,0),rq,glow('kvl2','#ffd070',9),root,seg=6),V(vq),rq) for rq,vq in[(q.uniform(.006,.012),(q.uniform(-1,1),q.uniform(-.8,.3),q.uniform(.5,1.6))) for q in[random.Random(i) for i in range(26)]]]; lamp(75,root,(-.8,-2.6,2.5),.8,'#ffe4c8',to=(.15,.6,1.45)); lamp(30,root,(1.7,-1.4,2.5),.8,'#ffcf9c',to=(0,-.2,.8)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=4.5; T=__import__('json').load(open('vur.json'))['vur'] if os.path.exists('vur.json') else [D*VUR[0],D*VUR[1]]
    A=[V((-.02,.02,.60)),V((.14,.05,.60))]; Mi=None
    def up(t):
        fl(t); c.rotation_euler=(-.10,0,pi-.52); bpy.context.view_layer.update(); I=c.matrix_world.inverted(); h=sum(bump_(t,q+.04,.12) for q in T)
        for sx,p in zip((1,-1),A): q=I@(p+V((0,0,.02*h))); n.leg(sx,q,(sx*.4,-.6,2.5),I.to_quaternion()@V((.10,.25,1)),skirt=False)
        def yk(q): return max(0,1-abs(t-q)/.20)
        s=max(ease(yk(q)) for q in T); rs=fr(t,T[1]+.10,T[1]+.55); W=V((-.12,.18,1.60)).lerp(V((-.24,.12,1.24)),rs).lerp(V((-.20,.22,1.08)),s); W.x+=.015*math.sin(t*3); d=V((.10,-.35,1)).lerp(V((-.30,-.30,1)),rs).lerp(V((.62,-.55,-.62)),s); arm2(b,m,-1,W,V((.3,-.9,.3)).lerp(V((.3,-1,-.3)),s),(-1,-.2,.3),1.25,(-1,.2,-.3)); tut(dm,W+V((.035,-.075,.02)),d); arm2(b,m,1,V((.46,.28,1.02)),(-.3,-1,.1),(.2,0,1),.4,(1,.2,-.4))
        m.t.rotation_euler.x=.10+.12*s; e2=fr(t,T[1]+.25,T[1]+.6); m.head.o.rotation_euler=(.16-.04*e2,.10*e2,-.12); m.head.look(-.12,.14); m.head.face(1.0,0,.12+.45*e2+.25*s); m.head.blink(.15+.45*e2+.6*bump_(t,T[0]-.3,.08),.1)
        n.t.rotation_euler=(-.14,0,0); n.head.o.rotation_euler=(.02+.10*h,.05*math.sin(t*2),.04); [n.arm(sx,(sx*.36,.16,-.06),(sx*.3,.5,-1),(sx*.3,.6,.6),.2,(sx*.9,.8,.1)) for sx in(-1,1)]; tk=[t-q for q in T if t>=q-.01]; tt=tk[-1] if tk else 9
        for o,v,rq in K: o.hide_render=tt>.55; o.location=V((.06,.0,.70))+v*tt*1.0-V((0,0,1.6*tt*tt)); o.scale=(rq*max(.1,1-tt*1.6),)*3
        tip=W+d.normalized()*.5; G.at(t,[tip+V((.03,-.05,.02)),tip+V((-.05,-.05,.06)),tip+V((.10,-.08,-.10)),V((.06,-.06,.74)),W+d.normalized()*.3+V((0,-.06,0))],cam,.55+.6*(tt<.4)); sk=math.exp(-tt*6) if tt<.5 else 0
        e=ease(t/D); cam.location=mixv((-.06,-3.05,1.92),(.02,-2.70,1.76),e)+V((0,0,.012*math.sin(tt*50)*sk)); aim(cam,mixv((.02,.0,1.02),(.04,.0,1.08),e)); cam.data.lens=27; cam.data.dof.focus_distance=(cam.location-V((.05,.1,1.0))).length
    return up
# 6 soru: bir elde altın, öbür elde değnek; sonunda değnek yine kalkar (döngü)
def s6(sc,cam,D):
    dark(sc,(.03,.026,.03)); root=empty('r'); mat('siva2','#5c6470',.95,var=.22,vs=1.8,bump=.4,bs=14); fl=dukkan(root); temiz(root,0.23); tezgah(root); tz=terazi(root,(.66,-.02,.90),.90); b,m=ustad(root,(.20,.42,0),-.10); c,n=cirak(root,(-.29,-1.08,0),pi-.30); dg=degnek(root); av=empty('av',root); R=random.Random(3); [(lambda o,i:(setattr(o,'location',(.045*math.cos(i*2.4)*(i%6)/5,.040*math.sin(i*2.4)*(i%6)/5,.0085*(i//2))),setattr(o,'rotation_euler',(R.uniform(-.2,.2),R.uniform(-.2,.2),i))))(altin(av,.030),i) for i in range(14)]; G=Glint(root,5,17,.10); lamp(85,root,(-.6,-2.6,2.5),.9,'#ffe4c8',to=(.2,.4,1.55)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=4; TA=D*.10; TB=D*.48; TC=D*.86
    def up(t):
        fl(t); a=fr(t,TA,TA+.4)*(1-.55*fr(t,TB,TB+.35)); y=fr(t,TB,TB+.4); z=fr(t,TC,D-.03); Wl=V((.50,-.08,1.13)).lerp(V((.47,-.20,1.36)),a); arm2(b,m,1,Wl,(-.05,-1,.12),(0,.12,-1),.22,(1,.2,-.4)); av.location=Wl+V((-.005,-.095,.045))
        W=V((-.13,-.06,1.12)).lerp(V((-.13,-.14,1.40)),y).lerp(V((-.13,.06,1.92)),z); d=V((-.22,-.50,.85)).lerp(V((-.02,-.30,1)),y).lerp(V((-.25,.35,1)),z); arm2(b,m,-1,W,V((.35,-.85,.35)),(-1,-.2,.2),1.25,(-1,.2,-.3)); tut(dg,W+V((.035,-.075,.02)),d)
        m.t.rotation_euler=(.04,0,.05*(a-y)); m.head.o.rotation_euler=(.03+.03*math.sin(t*2)+.07*z,.10*(a-y),.24*a*(1-y)-.24*y*(1-z)-.10*z); m.head.look(.20*a*(1-y)-.18*y,.08); m.head.face(.9*(1-z)-.1*z,1.5*z,.12+.25*abs(math.sin(t*7))*(1-z)+.4*z); m.head.blink(.16+.75*bump_(t,D*.44,.08)); n.head.o.rotation_euler=(.06,0,-.26*a*(1-y)+.24*y); n.t.rotation_euler.x=0; [n.arm(sx,(sx*.30,-.12,.02),(sx*.1,-.25,-1),(sx,0,.1),.45,(sx*.95,.25,-.4)) for sx in(-1,1)]; tz(.10*math.sin(t*1.9)); G.at(t,[Wl+V(p) for p in((-.03,-.15,.10),(.04,-.13,.08),(0,-.16,.05))],cam,a)
        e=ease(t/D); cam.location=mixv((.12,-2.72,1.76),(.14,-3.05,1.70),e); aim(cam,mixv((.06,.2,1.46),(.04,.1,1.42),e)); cam.data.lens=27; cam.data.dof.focus_distance=(cam.location-V((0,.3,1.6))).length
    return up
import look; look.kur(); LK=dict(s4=dict(isik=dict(key=92),poz=.22)); LC=dict(s4=dict(f=2.6),s1=dict(f=1.8))
ALL=dict(s0=s0,s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6)
def go(name,D,times,scale,spp,out,step=None):
    hz=name not in('s0','s6') and 'LK' not in os.environ; spp=3 if hz else spp   # hizli kip: pus cizilmez, enc.sh pus_sN.png ile montajda ekler (3 kat hizli)
    sc,cam=start(spp,scale); up0=ALL[name](sc,cam,D); up0(0); look.uygula(sc,cam,**(json.loads(os.environ['LK']) if 'LK' in os.environ else LK.get(name,{}))); [setattr(bpy.data.objects['hv'],'hide_render',True) for _ in range(hz)]; up=lambda t:(up0(t),look.kamera(cam,t,int(name[1:]),**LC.get(name,{}))); im=sc.render.image_settings; im.file_format='PNG'; im.compression=15
    [setattr(m.cycles,'emission_sampling','NONE') for m in bpy.data.materials]; [setattr(o,'visible_camera',False) for o in sc.objects if o.type=='LIGHT']
    if 'BRD' in os.environ: r=sc.render; r.use_border=r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=[float(x) for x in os.environ['BRD'].split(',')]
    if times: up(times[0][1]); bpy.context.view_layer.update()
    for i,t in times:
        fn=f'{out}{i:04d}.png'
        if os.path.exists(fn): continue
        a=time.time(); up(t); tp=out+'tmp%d.png'%os.getpid(); sc.render.filepath=tp; bpy.ops.render.render(write_still=True); os.rename(tp,fn); print('T',name,i,round(time.time()-a,1),flush=True)
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
