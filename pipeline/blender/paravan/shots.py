# shots.py — "Paravanın arkasındaki padişah" sahneleri (özgün 3B; kişiler temsilî). Takım: esir_kral (esir_shots.py) + tk (fesli memur).
import esir_shots as _E; globals().update({k:v for k,v in vars(_E).items() if not k.startswith('__')})
from tk import bey,fes,ev,arm2,rahat,Kar,gizle; from gem import Glint
ALT=lambda: mat('trimk','#d9a441',.34,.85,bump=.2,bs=60)
def kurk(m,c='#3a2618'):
    f=mat('krk'+c,c,.9,var=.5,vs=25,bump=1,bs=60); mesh('kk',*tube([(-.055,-.185,.22),(-.110,-.175,.38),(-.165,-.085,.555),(-.13,.075,.615),(0,.125,.625),(.13,.075,.615),(.165,-.085,.555),(.110,-.175,.38),(.055,-.185,.22)],[.034,.048,.062,.066,.066,.066,.062,.048,.034],14,44),f,m.t)
def saclar(m):   # fesin altından ense saçı düzgün insin
    sph((0,.050,-.022),(.110,.098,.128),m.M['hair'],m.head.o,seg=28)
def padisah(par,loc,rot=pi):   # yalnız arkadan: koyu kırmızı kürklü robdöşambr, fes
    b,m=bey(par,loc,rot,'#6a1420','#2a1d16','#c98f68'); kurk(m); saclar(m); a=ALT()
    [mesh('sr',*lathe([(r,z-.008),(r+.007,z),(r,z+.008)],50,lambda q,w:(1+.012*math.sin(9*q+w*8),.76+.012*math.sin(7*q-w*10)),cap=False),a,m.t) for r,z in((.222,.44),(.219,.415))]; return b,m
def isikpanel(name,c,R,cols=('#ffe0a0','#e8862c','#5a1f0c'),k=1.0):   # arkadan aydınlanan kumaş: ışık merkezi c (nesne uzayı)
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); tc=N.new('ShaderNodeTexCoord'); d=N.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=c; L.new(tc.outputs['Object'],d.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[1].default_value=R; L.new(d.outputs['Value'],q.inputs[0]); cr=N.new('ShaderNodeValToRGB'); E_=cr.color_ramp.elements; E_[0].color=(*lin(cols[0]),1); E_[1].color=(*lin(cols[2]),1); x=E_.new(.42); x.color=(*lin(cols[1]),1); L.new(q.outputs[0],cr.inputs[0])
    w=N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=26; w.inputs['Distortion'].default_value=.6; L.new(tc.outputs['Object'],w.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.90; mr.inputs[4].default_value=1.04; L.new(w.outputs['Fac'],mr.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=k; L.new(mr.outputs[0],mu.inputs[0]); L.new(cr.outputs[0],e.inputs[0]); L.new(mu.outputs[0],e.inputs[1]); L.new(e.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'
    return m,lambda v: setattr(mu.inputs[1],'default_value',k*v)
def cerceve(par,w,h,z0=.10):   # tek kanat: ceviz çerçeve + altın filet; kumaş yüzeyi y=0
    wd=mat('ceviz','#4a2412',.42,var=.4,vs=3,bump=.25,bs=14,coat=.4); a=ALT(); t=.075
    [box((s*(w/2-t/2),0,z0+h/2),(t,.05,h),wd,par,bev=.008) for s in(-1,1)]; [box((0,0,z),(w,.05,t),wd,par,bev=.008) for z in(z0+t/2,z0+h-t/2)]; [box((s*(w/2-t-.006),-.018,z0+h/2),(.012,.03,h-2*t),a,par) for s in(-1,1)]; [box((0,-.018,z),(w-2*t,.03,.012),a,par) for z in(z0+t+.006,z0+h-t-.006)]; [cyl((s*(w/2-t/2),0,0),.022,z0,wd,par,n=12) for s in(-1,1)]
    mesh('tac',*tube([(-w/2+.04,0,z0+h),(-w*.25,0,z0+h+.05),(0,0,z0+h+.13),(w*.25,0,z0+h+.05),(w/2-.04,0,z0+h)],[.022,.030,.040,.030,.022],10,30),wd,par); sph((0,-.03,z0+h+.115),(.035,.02,.035),a,par,seg=16); [sph((s*(w/2-t/2),0,z0+h+.035),.036,a,par,seg=14) for s in(-1,1)]
def paravan(root,loc,rot=0,W=(.72,1.30,.72),h=2.15,c=(0,0,1.25),R=1.55,arka=False):
    o=empty('prv',root,loc); o.rotation_euler.z=rot; F=[]
    for i,(w,x,a) in enumerate(((W[0],-(W[1]/2),.42),(W[1],0,0),(W[2],W[1]/2,-.42))):
        p=empty('kn',o,(x,0,0)); p.rotation_euler.z=a; q=empty('kq',p,((0,-w/2,w/2)[(i==0)+2*(i==2)] if i!=1 else 0,0,0)); cerceve(q,w,h)
        if arka: m=mat('prvk','#5a2a34',.75,var=.18,vs=5,bump=.3,bs=60,sheen=.5); f=lambda v:None
        else: m,f=isikpanel('ip%d'%i,(c[0]-(x+(0 if i==1 else (-w/2 if i==0 else w/2))),0,c[2]),R)
        mesh('km',[(-w/2+.07,.004,.17),(w/2-.07,.004,.17),(w/2-.07,.004,h+.03),(-w/2+.07,.004,h+.03)],[(0,1,2,3)],m,q,smooth=False); F.append(f)
        if arka:
            a_=ALT()
            for j in range(5):
                for k in range(-1,2): z=.42+.40*j; x_=k*w*.27+(w*.13 if j%2 else 0); abs(x_)<w/2-.12 and [sph((x_,-.002,z),(.020,.004,.045),a_,q,seg=12),*[sph((x_+s*.034,-.002,z-.02),(.022,.004,.012),a_,q,seg=10,rot=(0,s*.5,0)) for s in(-1,1)]]
    return o,lambda v:[f(v) for f in F]
# ---- gölge oyunu: düz siluetler (aynı renk, üst üste binince tek leke)
def gm(): return glow('golge','#2a0c06',.55)
def duz(par,P,y=0): return mesh('gp',[(x,y,z) for x,z in P],[tuple(range(len(P)))],gm(),par,smooth=False)
def daire(par,x,z,rx,rz=None,n=40): rz=rz or rx; return duz(par,[(x+rx*math.cos(2*pi*i/n),z+rz*math.sin(2*pi*i/n)) for i in range(n)])
def kol(par,P,w0,w1,seg=20):
    Q=spline([(x,0,z) for x,z in P],seg); L=[];R=[]
    for i,p in enumerate(Q): d=(Q[min(seg,i+1)]-Q[max(0,i-1)]).normalized(); q=V((-d.z,0,d.x))*lerp(w0,w1,i/seg); L.append(p+q); R.append(p-q)
    vs=L+R; n=seg+1; return mesh('gk',vs,[(i,i+1,n+i+1,n+i) for i in range(seg)],gm(),par,smooth=False)
def govde(par): duz(par,[(-.30,-1.0),(-.31,-.30),(-.27,-.12),(-.16,-.03),(-.07,.02),(.07,.02),(.14,-.04),(.22,-.14),(.25,-.32),(.24,-1.0)]); duz(par,[(-.06,-.02),(-.055,.12),(.06,.12),(.07,-.02)])
def profil(par,burun=.0,biyik=0,sakal=0):   # +X'e bakan baş; merkez (0,.21)
    daire(par,0,.22,.112,.128); duz(par,[(.085,.27),(.105,.235),(.150+burun,.195),(.140+burun,.182),(.100,.178),(.118,.160),(.100,.150),(.112,.135),(.092,.100),(.02,.09),(.0,.27)]); 
    if biyik: duz(par,[(.09,.182),(.140,.178),(.158,.150),(.150,.135),(.100,.158)])
    if sakal: duz(par,[(.02,.13),(.108,.15),(.125,.10),(.085,.045),(.03,.05),(-.03,.12)])
def g_okuyan(par):   # fesli okuyucu + havaya kalkan bıçak
    o=empty('go',par); govde(o); profil(o,0,1,1); f=empty('gf',o,(0,0,.30)); f.rotation_euler.y=-.05; duz(f,[(-.112,-.005),(.112,-.005),(.088,.150),(-.088,.150)]); kol(f,[(-.05,.15),(-.10,.16),(-.128,.10),(-.130,.03)],.006,.016); k=empty('gkol',o,(.16,0,-.13)); kol(k,[(-.02,0),(.13,.0),(.215,.15)],.062,.040); e=empty('gel',k,(.225,0,.165)); daire(e,0,0,.052); duz(e,[(-.052,.030),(-.045,.052),(.075,.052),(.078,.030)]); duz(e,[(-.018,-.02),(.018,-.02),(.018,.05),(-.018,.05)]); duz(e,[(-.024,.05),(.024,.05),(.022,.24),(.004,.335),(-.020,.24)]); return o,k,e
def g_holmes(par):
    o=empty('gh',par); govde(o); profil(o,.022); duz(o,[(-.215,.268),(-.11,.262),(.10,.262),(.200,.248),(.190,.270),(.115,.300),(.095,.365),(.035,.408),(-.035,.408),(-.095,.365),(-.118,.300)]); daire(o,0,.415,.024); kol(o,[(.110,.150),(.170,.125),(.200,.118)],.009,.010); duz(o,[(.178,.110),(.232,.112),(.226,.175),(.180,.175)]); duz(o,[(-.40,-1.0),(-.36,-.28),(-.24,-.04),(-.08,.05),(.10,.04),(.22,-.10),(.32,-.36),(.34,-1.0)]); return o
def g_yazar(par):   # melon şapkalı, pos bıyıklı yazar; eli uzanır
    o=empty('gy',par); govde(o); profil(o,.004,1); duz(o,[(.085,.185),(.150,.180),(.182,.128),(.160,.108),(.120,.148),(.08,.155)]); s=empty('gs',o,(0,0,.285)); duz(s,[(-.165,.010),(-.150,-.006),(.150,-.006),(.168,.010),(.165,.022),(.112,.014),(-.112,.014),(-.162,.022)]); duz(s,[(.112*math.cos(a),.012+.135*math.sin(a)) for a in[pi*i/20 for i in range(21)]]); k=empty('gk2',o,(.14,0,-.15)); kol(k,[(-.04,.02),(.10,-.07),(.22,.03)],.060,.040); daire(k,.25,.045,.050,.036); [kol(k,[(.27,.050+q),(.33,.060+q*1.3)],.011,.009,4) for q in(-.018,.0,.018)]; return o,s,k
def duman(root): return smoke(root,(0,0,-9))
def yatakodasi(root,sc,arkaz=1.55):
    dark(sc,(.020,.022,.036)); ev(root,2.55,'#33404f'); box((0,2.52,4.55),(8,.2,1.9),mat('ustd','#23303c',.9),root); box((0,2.40,3.62),(8,.10,.13),ALT(),root); h=mat('halik','#5a1a20',.95,var=.35,vs=3,bump=.4,bs=30); box((0,-.4,.006),(4.6,5.8,.012),h,root)
def yatak(root,y=-1.05,x=0,w=1.75):   # başucu kameraya yakın: oymalı başlık + yastıklar
    wd=mat('ceviz','#4a2412',.42,var=.4,vs=3,bump=.25,bs=14,coat=.4); a=ALT(); box((x,y,.46),(w,.09,.92),wd,root,bev=.015); mesh('bs',*tube([(x-w/2,y,.92),(x-w*.28,y,.97),(x,y,1.09),(x+w*.28,y,.97),(x+w/2,y,.92)],[.045,.050,.060,.050,.045],12,40),wd,root); mesh('bf',*tube([(x-w/2+.10,y-.05,.82),(x-w*.28,y-.05,.86),(x,y-.055,.955),(x+w*.28,y-.05,.86),(x+w/2-.10,y-.05,.82)],.011,8,40),a,root); [ (cyl((x+s*w/2,y,0),.048,1.02,wd,root,n=16),sph((x+s*w/2,y,1.07),.062,a,root,seg=16)) for s in(-1,1)]; sph((x,y-.055,1.03),(.05,.02,.04),a,root,seg=16)
    ys=mat('yastiky','#efe6d4',.9,var=.06,vs=5,bump=.25,bs=40)
    for s in(-1,1): p=sculpt([((0,0,0),(.30,.13,.20)),((-.22,0,0),(.13,.12,.17)),((.22,0,0),(.13,.12,.17))],ys,root,.02,6,'yst'); p.location=(x+s*.40,y+.20,.93); p.rotation_euler=(-.22,s*.10,0)
    q=mat('yorgany','#6d1c2c',.45,var=.12,vs=3,sheen=.7,coat=.15); box((x,y+1.25,.40),(w-.06,2.3,.42),q,root,bev=.10)
# ---------------------------------------------------------------- 0 kanca: paravanda bıçaklı gölge; padişah yatakta irkilir (arkadan)
def s0(sc,cam,D):
    root=empty('r'); yatakodasi(root,sc); o,F=paravan(root,(0,1.25,0),0,c=(.10,0,1.45)); g,k,e=g_okuyan(o); yatak(root); b,m=padisah(root,(-.40,-.52,-.26),pi-.10)
    lamp(60,root,(-1.7,-2.9,2.9),1.3,'#8fa8ff',to=(0,-.6,1.0)); R=[light('AREA',(sx*.30,1.10,1.5),34,'#ff9a45',.8,root) for sx in(-1,1)]; [aim(l,(0,-.6,1.2)) for l in R]; K=light('POINT',(0,.75,1.7),12,'#ffb060',.25,root)
    def up(t):
        fl=1+.10*MN.noise(V((t*5,0,1)))+.05*MN.noise(V((t*13,2,1))); F(fl); [setattr(l.data,'energy',34*fl) for l in R]
        a=fr(t,.05,.42); st=fr(t,D*.60,D*.60+.12)*(1-fr(t,D*.60+.40,D*.95)); sh=.03*math.sin(t*19)*a*(1-st); s=lerp(1.34,1.48,ease(t/D)); g.location=(-.19+.06*st,-.034,1.30-.02*math.sin(t*3)); g.scale=(s,1,s); g.rotation_euler.y=.05*st+.02*math.sin(t*2.6); k.rotation_euler.y=.75-1.05*a+.45*st+sh; e.rotation_euler.y=2.3-2.05*a+2.35*st+sh
        j=fr(t,.28,.46); r=fr(t,D*.60,D*.60+.14); h=.018*math.sin(t*34)*max(0,1-abs(t-D*.60-.18)/.30); b.location=(-.40+h,-.52-.05*j-.07*r,.60+.012*math.sin(t*2.4)); b.rotation_euler=(.05*j+.10*r,0,pi-.10); m.t.scale=(1,1,1+.03*j+.03*r); m.head.o.rotation_euler=(-.10*j-.10*r,.05*math.sin(t*1.7),.10*math.sin(t*1.3)); [rahat(m,q) for q in(-1,1)]
        q=ease(t/D); cam.location=mixv((.30,-3.55,2.10),(.06,-3.00,2.00),q); aim(cam,mixv((.0,.5,1.24),(0,.5,1.26),q)); cam.data.lens=27
    return up
def yaprakm(): return mat('syf','#eadcb8',.85,var=.10,vs=6)
def acik_kitap(par,loc,s=1,kap='#5a1420',yazi=True):   # masada açık kitap; satırlar soyut
    o=empty('ktp',par,loc); o.scale=(s,)*3; box((0,0,.008),(.50,.34,.016),mat('kap'+kap,kap,.5,var=.2,vs=6,coat=.3),o,bev=.004); H=lambda x:.020+.040*(1-(abs(x)/.24-.30)**2*1.35) if abs(x)>.002 else .030
    for sx in(-1,1):
        X=[sx*(.001+.236*i/16) for i in range(17)]; z=[H(x) for x in X]; vs=[(x,y,q) for y in(-.155,.155) for x,q in zip(X,z)]+[(x,y,.016) for y in(-.155,.155) for x in X]; n=17; fs=[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[(i,i+1,2*n+i+1,2*n+i) for i in range(n-1)]+[(n+i,n+i+1,3*n+i+1,3*n+i) for i in range(n-1)]+[(n-1,2*n-1,4*n-1,3*n-1)]; mesh('sy',vs,fs,yaprakm(),o)
        if yazi:
            r=random.Random(7+sx); ink=mat('murek','#2a1a12',.9)
            for j in range(9):
                y=.115-.028*j; a=.030; w=.175*(1 if j<8 else r.uniform(.4,.8)); L=[]
                x=a
                while x<a+w: l=r.uniform(.012,.040); L.append((x,min(a+w,x+l))); x+=l+.008
                for p,q in L: P=[(sx*(p+(q-p)*u/3),y+v,H(p+(q-p)*u/3)+.0012) for v in(-.0045,.0045) for u in range(4)]; mesh('sr',P,[(u,u+1,5+u,4+u) for u in range(3)],ink,o,smooth=False)
    return o,H
def lamba(par,loc,e=20,s=1):   # gaz lambası: pirinç hazne + cam fanus + alev
    o=empty('lmb',par,loc); o.scale=(s,)*3; br=mat('brass','#b8862f',.3,.9); mesh('lh',*lathe([(.075,0),(.080,.012),(.035,.03),(.022,.08),(.060,.11),(.075,.15),(.060,.19),(.030,.205),(.034,.225),(.020,.23)],36),br,o); f=sph((0,0,.275),(.015,.015,.040),glow('cf','#ffb040',22),o); cm=glow('fanus','#ffcf80',1.5); mesh('fn',*lathe([(.032,.232),(.060,.27),(.062,.31),(.040,.37),(.030,.44)],30,cap=False),jcam(),o); L=light('POINT',(0,-.02,.30),e,'#ff9c4a',.05,o)
    def an(t): q=MN.noise(V((t*6,0,0))); L.data.energy=e*(1+.18*q); f.rotation_euler=(.1*q,.1*q,0)
    return an
def jcam():
    if 'camf' in _M: return _M['camf']
    m=bpy.data.materials.new('camf'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); a=N.new('ShaderNodeBsdfTransparent'); g=N.new('ShaderNodeEmission'); g.inputs[0].default_value=(*lin('#ffc070'),1); g.inputs[1].default_value=.9; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; mx=N.new('ShaderNodeMixShader'); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.10; mr.inputs[4].default_value=.75; L.new(lw.outputs['Facing'],mr.inputs[0]); L.new(mr.outputs[0],mx.inputs[0]); L.new(a.outputs[0],mx.inputs[1]); L.new(g.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; _M['camf']=m; return m
from lib3 import _M
def bicak(par):   # kitap açacağı: sap orijinde, ağız +Z
    e=empty('bck',par); mesh('sp',*lathe([(.001,-.075),(.014,-.070),(.011,-.03),(.013,.0),(.010,.030)],20),mat('sapm','#5a1f14',.4,coat=.5),e); sph((0,0,-.078),.016,ALT(),e,seg=12); box((0,0,.034),(.060,.014,.012),ALT(),e,bev=.003); mesh('ag',[(-.016,0,.04),(0,-.004,.04),(.016,0,.04),(0,.004,.04),(-.015,0,.20),(0,-.003,.20),(.015,0,.20),(0,.003,.20),(.002,0,.275)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8)],mat('celik','#c9c7c2',.18,.9),e,smooth=False); return e
def okuyucu(root,loc,rot=0): b,m=bey(root,loc,rot,'#1c1d26','#8b8076','#c98f68'); saclar(m); return b,m
def tut(o,m,W,d,up=(0,0,1)):   # nesneyi torso uzayında elin avcuna yerleştir
    d=V(d).normalized(); o.location=V(W); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
# 1 paravanın öbür yüzü: bıçak, kitap açacağıymış
def s1(sc,cam,D):
    root=empty('r'); yatakodasi(root,sc); paravan(root,(0,1.35,0),0,arka=True); desk(root); b,m=okuyucu(root,(0,.42,.10)); kt,H=acik_kitap(root,(0,-.38,.90),1.15); an=lamba(root,(-.62,-.22,.90),16,1.15); [box((.62+dx,-.20,.925+.05*i),(.30-.02*i,.21,.045),mat('ck%d'%i,c,.5,var=.2,vs=6,coat=.3),root,(0,0,rz),bev=.004) for i,(c,dx,rz) in enumerate((('#1f4a4a',0,.2),('#7a2a1a',.01,-.1),('#2c3560',-.01,.3)))]
    L=lamp(70,root,(-1.3,-2.0,1.0),.8,'#ffb060',to=(0,.3,1.45)); L2=lamp(40,root,(1.6,-2.2,2.6),1.2,'#ffd9b0',to=(0,.2,1.3)); lamp(24,root,(1.4,.9,2.7),.7,'#8fa8ff',to=(0,.4,1.4)); bk=bicak(m.t); pg=mesh('pg',[(0,0,0)]*3,[(0,1,2)],yaprakm(),kt); T1=D*.40; T2=D*.56
    def up(t):
        an(t); w=fr(t,T1,T2); u=fr(t,0,.25); q=max(0,min(1,(t-T2-.05)/.55)); tr=.010*math.sin(t*31)*(1-w)
        W=V((-.33,-.14,.62+.03*u+tr)).lerp(V((-.10,-.36,.26)),w); d=V((.25,-.25,1)).lerp(V((.70,-.55,-.35)),w); m.arm(-1,W,mixv((.35,-.75,.35),(.35,-.9,-.3),w),mixv((-1,-.2,.2),(-.5,.2,1),w),1.25,(-1,.15,-.3)); tut(bk,m,W+V((.03,-.075,.02)).lerp(V((.03,-.09,-.012)),w),d); m.arm(1,(.23,-.33,.18),(-.35,-1,-.25),(.2,-.1,1),.3,(.9,.3,-.2))
        m.t.rotation_euler=(.10+.08*w,0,-.10*(1-w)); m.head.o.rotation_euler=(-.02+.20*w,-.10*(1-w),.12*(1-w)); m.head.look(.0,-.02+.14*w); m.head.face(.9*(1-w)+.75*w,.9*(1-w),(.40+.35*abs(math.sin(t*10)))*(1-w)+(.12+.25*abs(math.sin(t*9)))*w); m.head.blink(.02+.16*w+.8*bump_(t,T1+.12,.09)+.7*bump_(t,D*.86,.08),.9*(1-w)); L.data.energy=lerp(85,40,w); L2.data.energy=lerp(16,85,w)
        A=pi*(1-ease(q)); n=12; P=[(.236*(i/n)*math.cos(A)+.0,y,.034+.236*(i/n)*math.sin(A)+.028*math.sin(pi*i/n)*(1 if A<pi/2 else 1)) for y in(-.15,.15) for i in range(n+1)]; P=[(-x,y,z) for x,y,z in P]; setmesh(pg.data,P,[(i,i+1,n+2+i,n+1+i) for i in range(n)]); pg.hide_render=q<=0 or q>=1
        e=ease(t/D); cam.location=mixv((.06,-2.05,1.50),(.0,-2.50,1.78),e); aim(cam,mixv((.02,.2,1.47),(0,.1,1.28),e)); cam.data.lens=28
    return up
# 2 iki taraf birden: solda yatakta padişah (arkadan), sağda okuyan esvapçıbaşı, arada paravan
def s2(sc,cam,D):
    root=empty('r'); yatakodasi(root,sc); o,F=paravan(root,(.12,.95,0),pi/2-.30,(.55,1.05,.55),2.05,(0,0,1.3),1.4); yatak(root,-.95,-.72,1.20); b,m=padisah(root,(-.70,-.42,-.22),pi-.12); c,n=okuyucu(root,(.88,.55,-.12),-.35); wd=mat('ceviz','#4a2412',.42,var=.4,vs=3,bump=.25,bs=14,coat=.4)
    cyl((1.30,.10,0),.05,.78,wd,root,n=16); cyl((1.30,.10,.78),.24,.035,wd,root,n=36); cyl((1.30,.10,0),.17,.03,wd,root,n=24); an=lamba(root,(1.30,.10,.815),22,1.15); kt,_=acik_kitap(n.t,(0,-.40,.30),.82,'#1f4a4a'); kt.rotation_euler=(.75,0,0)
    lamp(75,root,(1.6,-2.0,2.4),1.0,'#ffb970',to=(.8,.5,1.2)); lamp(30,root,(-1.9,-2.8,2.9),1.2,'#86a2ff',to=(-.6,-.3,1.1)); lamp(26,root,(-.2,1.9,2.6),.9,'#ffb060',to=(-.7,-.4,1.2))
    pc=__import__('tk').pencere(root,-.85,2.45,1.95,.85,1.25,'#26406e',.9); sph((-1.07,2.41,2.09),(.095,.01,.095),glow('ayp','#f4f2dc',2.2),root,seg=28)
    def up(t):
        an(t); F(1+.08*MN.noise(V((t*5,0,1)))); [n.arm(sx,(sx*.17,-.40,.245),(-sx*.25,-.9,.35),(sx*.75,-.1,.35),.55,(sx*.9,.1,-.5)) for sx in(-1,1)]; u=.5+.5*math.sin(t*2.6); z=fr(t,D*.35,D*.75); p=fr(t,D*.66,D*.86)
        m.t.rotation_euler=(-.03*u,0,0); m.t.scale=(1,1,1+.014*u); m.head.o.rotation_euler=(.06+.30*z+.03*u*z,.16*z,-.18*(1-z)); [rahat(m,q) for q in(-1,1)]; b.location.z=.64-.03*z
        n.head.o.rotation_euler=(.24*(1-p)-.02,.12*p,.08*math.sin(t*2)*(1-p)-.62*p); n.head.look(-.20*p,.18*(1-p)); n.head.face(.5+.5*p,0,(.10+.38*abs(math.sin(t*9.5)))*(1-p)); n.head.blink(.22-.10*p+.8*bump_(t,D*.62,.08),.3*p); n.t.rotation_euler=(.08,0,-.10*p); c.location.x=.88-.04*p
        e=ease(t/D); cam.location=mixv((-.05,-4.55,2.25),(.05,-4.15,2.12),e); aim(cam,mixv((.02,.2,1.14),(.03,.2,1.20),e)); cam.data.lens=24
    return up
# ---- Holmes figürü: avcı şapkası, pelerin, pipo, büyüteç
def sakla(m,pre): [setattr(o,'hide_render',True) for o in m.head.o.children if o.type=='MESH' and o.name.split('.')[0] in pre]
def feskaldir(m): [setattr(o,'hide_render',True) for e in m.head.o.children if e.name.startswith('fes') for o in e.children_recursive]
def holmes(par,loc,rot=0):
    b,m=bey(par,loc,rot,'#5e5240','#241812','#dfae8e'); feskaldir(m); sakla(m,('mus','beard')); H=m.head.o; hm=m.M['hair']; sph((0,.030,.050),(.121,.110,.105),hm,H,seg=28); saclar(m)
    k=mat('ekose','#7a6440',.9,var=.45,vs=26,bump=.5,bs=70,sheen=.4); e=empty('avs',H,(0,.012,.078)); e.rotation_euler.x=-.10; mesh('av',*lathe([(.128,0),(.130,.03),(.120,.075),(.092,.115),(.05,.138),(.001,.145)],48),k,e)
    for s in(-1,1): q=sculpt([((0,s*.150,.004),(.088,.075,.012)),((0,s*.10,.016),(.105,.05,.014))],k,e,.006,4,'sp'); mesh('klk',*tube([(s*.118,0,.02),(s*.105,0,.10),(s*.045,0,.152)],[.040,.045,.022],14,12,flat=.30),k,e)
    fy=mat('fyn','#3b2a1a',.7); [mesh('fy',*tube([(0,0,.150),(s*.045,-.005,.178),(s*.062,-.005,.158),(0,0,.150)],[.004,.013,.012,.004],8,14,flat=.4),fy,e) for s in(-1,1)]; sph((0,-.002,.153),.011,fy,e,seg=10)
    p=mat('pelerin','#6d5c42',.9,var=.35,vs=22,bump=.4,bs=70,sheen=.4); mesh('pl',*lathe([(.085,.635),(.13,.605),(.235,.54),(.300,.42),(.325,.30),(.335,.20),(.325,.20),(.31,.32)],56,lambda a,z:(1+.020*math.sin(8*a),.86+.025*math.sin(8*a)),cap=False),p,m.t); mesh('yk',*lathe([(.092,.655),(.135,.635),(.150,.600),(.120,.600)],40,lambda a,z:(1,.9)),p,m.t)
    pp=mat('pipo','#3a1a0c',.3,coat=.7); mesh('pi',*tube([(.018,-.128,-.080),(.040,-.175,-.098),(.058,-.205,-.105)],[.0065,.0075,.011],10,14),pp,H); mesh('pk',*lathe([(.001,-.030),(.018,-.026),(.026,.0),(.025,.030),(.019,.030),(.019,.012),(.001,.010)],24),pp,H).location=(.060,-.215,-.090); sph((.060,-.215,-.068),(.017,.017,.006),glow('kz','#ff6a1a',3),H,seg=12); return b,m
def buyutec(par):   # cam merkezi orijinde (yüzü -Y), sap -Z; içinde büyümüş göz
    e=empty('byt',par); br=mat('brass','#b8862f',.3,.9); torus((0,0,0),.088,.011,br,e,(pi/2,0,0),56,12); cyl((0,0,-.105),.011,.022,br,e,n=14); mesh('sp',*lathe([(.012,-.105),(.019,-.13),(.016,-.18),(.021,-.25),(.001,-.262)],22),mat('sapm','#5a1f14',.4,coat=.5),e); g=empty('gz',e); sph((0,.016,0),(.082,.012,.082),mat('gozak','#f3eee4',.12,coat=.6),g,seg=40); i=empty('ir',g,(0,.002,0)); sph((0,0,0),(.040,.008,.040),mat('iris','#4b2a12',.15,coat=.8),i,seg=32); sph((0,-.006,0),(.021,.005,.021),mat('pup','#050404',.08,coat=1),i,seg=24); sph((-.014,-.011,.016),(.008,.003,.008),glow('spec','#ffffff',2.5),i,seg=12)
    sk=m_skin=mats()['skin']; L=[]
    for s in(-1,1): q=mesh('kpk',[(0,0,0)]*3,[(0,1,2)],sk,e); L.append((q,s))
    def goz(ac,dx=0):   # ac: açıklık 0..1
        i.location=(dx,.002,-.004)
        for q,s in L: 
            n=24; y=.080*ac; P=[]
            for j in range(n+1): a=pi*j/n; x=.083*math.cos(a); P+=[(x,-.002,s*.083*math.sin(a)),(x,-.002,s*min(.083*math.sin(a),y*math.sin(a)**.8))]
            setmesh(q.data,P,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(n)],False)
    return e,g,goz
# 3 açık kitaptan Holmes yükselir, büyüteçle bakar
def s3(sc,cam,D):
    dark(sc,(.012,.014,.026)); root=empty('r'); ev(root,2.6,'#22303e'); desk(root); kt,H=acik_kitap(root,(0,-.36,.90),1.75,'#1f4a4a'); f=empty('fig',root,(0,-.34,.98)); S=.60; f.scale=(S,)*3; b,m=holmes(f,(0,0,0)); by,g,goz=buyutec(m.t); an=lamba(root,(-.72,.02,.90),12,1.2); [box((.74+dx,.02,.925+.055*i),(.34-.02*i,.25,.05),mat('ck%d'%i,c,.5,var=.2,vs=6,coat=.3),root,(0,0,rz),bev=.004) for i,(c,dx,rz) in enumerate((('#5a1420',0,.2),('#2c3560',.01,-.1),('#7a4a1a',-.01,.25),('#1f4a2a',.0,.05)))]
    isk=light('POINT',(0,-.40,1.06),7,'#ffcf7a',.10,root); lamp(48,root,(-1.2,-2.2,2.5),.9,'#ffd2a0',to=(0,-.3,1.5)); lamp(34,root,(1.5,-.2,2.4),.6,'#86a8ff',to=(0,-.3,1.5)); K=Kar(root,60,(-.36,.36),(-.60,-.10),(.98,2.3),.0065,m=glow('toz','#ffd070',5)); sm=smoke(root,(.044,-.51,1.925))
    def up(t):
        an(t); u=fr(t,.02,.55); r=fr(t,D*.36,D*.56); z=lerp(-1.25,0,1-(1-u)**2); b.location=(0,0,.86+z*1.1); k=.02*math.sin(t*6)*(1-u)
        for o,x,y,q,v,p in K.P: h=(q+v*.9*t)%1.32; o.location=(x*(1+.3*h)+.05*math.sin(t*2+p),y,.98+h)
        W=V((-.26,-.30,.30)).lerp(V((-.10,-.40,.565)),r); m.arm(-1,W,mixv((.3,-.8,.4),(.25,-.55,.8),r),mixv((-.8,0,.5),(-1,-.3,.2),r),1.25,(-1,.1,-.5)); by.location=W+V((.05,-.10,.19)).lerp(V((.052,-.055,.240)),r); by.rotation_euler=(-.05,.25*(1-r),0); g.scale=(1,1,1); goz((.30+.70*r)*(1-.9*bump_(t,D*.78,.09)),.022*math.sin(t*2.4)); m.arm(1,(.24,-.20,.10),(-.3,-.8,.1),(.8,0,.4),.7,(.9,.2,-.4))
        [setattr(o,'hide_render',r<.55) for o in(g.children_recursive+[q for q in by.children if q.name.startswith('kpk')]) if o.type=='MESH']
        m.t.rotation_euler=(.04+.05*r,0,.10*(1-r)); m.head.o.rotation_euler=(.04,.05*r,.28*(1-r)*math.cos(t*1.5)); m.head.look(.20*(1-r),0); m.head.face(.5+.5*r,.3*(1-r),.03); m.head.blink(.20+.8*bump_(t,D*.30,.08),.2*r); isk.data.energy=7+9*(1-u)+2*math.sin(t*5); sm(t,.85)
        e=ease(t/D); cam.location=mixv((.30,-2.45,2.0),(-.05,-2.20,1.86),e); aim(cam,mixv((0,-.34,1.44),(0,-.34,1.52),e)); cam.data.lens=28
    return up
# ---- Conan Doyle: melon şapka, pos bıyık, palto (temsilî)
def melon(par):   # taban merkezi (0,0,0)
    e=empty('mln',par); k=mat('melon','#17151a',.75,var=.12,vs=6,bump=.25,bs=90,sheen=.6); mesh('ml',*lathe([(.120,0),(.128,.02),(.127,.06),(.108,.105),(.066,.134),(.001,.143)],52),k,e); mesh('sp',*lathe([(.110,.0),(.165,-.004),(.190,.010),(.196,.022),(.188,.022),(.160,.008),(.110,.012)],56,lambda a,z:(.92,1.10)),k,e); torus((0,0,.022),.1275,.0085,mat('srt','#050506',.4,coat=.3),e,n=48,k=8); return e
def yazar(par,loc,rot=0):
    b,m=bey(par,loc,rot,'#4a4038','#3a2416','#dfae8e'); feskaldir(m); H=m.head.o; hm=m.M['hair']; sph((0,.029,.060),(.121,.122,.112),hm,H,seg=28); saclar(m)
    for i in range(15):   # yandan ayrılmış, taranmış saç telleri
        f=i/14; v=lerp(-1.02,1.15,f); c_=math.cos(v); y_=.034+.121*math.sin(v)
        for s_,A in((-1,(1.18,1.55,2.0,2.45,2.85,3.1)),(1,(1.10,.85,.55,.28,.05))): mesh('tel',*tube([(.125*c_*math.cos(q)+s_*0,y_-.010*math.sin(3*q+i),.060+.115*c_*math.sin(q)+.004*math.sin(i*2.1)) for q in A],[.004]+[.0125]*(len(A)-2)+[.004],8,12,flat=.7),hm,H)
    for s in(-1,1): mesh('mus2',*tube([(0,-.150,-.050),(s*.026,-.150,-.060),(s*.052,-.134,-.074),(s*.078,-.112,-.084),(s*.094,-.098,-.074)],[.012,.020,.018,.011,.002],14,20),hm,H)
    sakla(m,('mus',)); y=mat('yaka','#2c2622',.85,var=.2,vs=9,bump=.3,bs=70,sheen=.3); [mesh('yk',*tube([(s*.075,-.080,.625),(s*.118,-.135,.50),(s*.085,-.182,.36),(s*.028,-.185,.25)],[.024,.040,.036,.006],12,20,flat=.35),y,m.t) for s in(-1,1)]; h=melon(m.t); h.scale=(1.22,)*3
    def sapka(k,W=None):   # k 0 başta, 1 elde (W: bilek)
        p0=V((0,.004,.765+1.22*.082)); h.location=p0 if not W else p0.lerp(V(W)+V((.085,-.075,.11)),k); h.rotation_euler=(-.05+.35*k,.55*k,0)
    sapka(0); return b,m,sapka
def bavul(par,loc,rot=0,s=1):
    e=empty('bvl',par,loc); e.rotation_euler.z=rot; e.scale=(s,)*3; d=mat('deri','#7a4524',.5,var=.3,vs=6,bump=.3,bs=40,coat=.2); k=mat('kayis','#3a1f10',.5,bump=.2,bs=50); br=mat('brass','#b8862f',.3,.9); box((0,0,.20),(.60,.20,.40),d,e,bev=.025); [box((x,0,.20),(.045,.212,.412),k,e,bev=.01) for x in(-.17,.17)]; [box((x,-.112,.30),(.05,.012,.045),br,e,bev=.004) for x in(-.17,.17)]; mesh('sp',*tube([(-.08,0,.405),(-.06,0,.455),(.06,0,.455),(.08,0,.405)],.013,10,16),k,e); return e
def marti(par,s=1):
    e=empty('mrt',par); e.scale=(s,)*3; w=mat('mrtb','#f1efe8',.8,haze=True); g=mat('mrtg','#9aa3ab',.8,haze=True); sph((0,0,0),(.09,.26,.085),w,e,seg=16); sph((0,-.25,.05),(.055,.07,.055),w,e,seg=12); mesh('gg',*lathe([(.02,0),(.001,.09)],8),mat('mrta','#e0a030',.6),e).matrix_basis=Matrix.Translation((0,-.31,.045))@Matrix.Rotation(pi/2,4,'X'); K=[]
    for sx in(-1,1): a=empty('kn',e,(sx*.06,0,.03)); mesh('k1',[(0,-.13,0),(0,.12,0),(sx*.42,.05,.02),(sx*.42,-.14,.02)],[(0,1,2,3)],g,a,smooth=False); c=empty('ku',a,(sx*.42,-.045,.02)); mesh('k2',[(0,-.095,0),(0,.095,0),(sx*.46,.16,0),(sx*.50,.12,0)],[(0,1,2,3)],g,c,smooth=False); K.append((a,c,sx))
    def at(t,ph=0): f=math.sin(t*7+ph); [(setattr(a.rotation_euler,'y',-sx*(.18+.45*f)),setattr(c.rotation_euler,'y',sx*(.35-.30*math.cos(t*7+ph)))) for a,c,sx in K]
    return e,at
# 4 rıhtım: yazar bavuluyla iner, şapkasını çıkarıp selam verir
def s4(sc,cam,D):
    sunset(sc,1.0,3.0,1.9); root=empty('r'); farshore(root,150,6); w=Water(root,(-15,15),(1.6,33),150,.5); pier(root,1.6,.0,(-14,14)); [kayik(root,(x,y,-1.02+1.0),a,i,7) for i,(x,y,a) in enumerate(((-4.6,11,.9),(6.2,17,-.7)))]; [cyl((x,1.05,.0),.13,.42,mat('demirp','#3a3836',.45,.8,var=.3,vs=20,bump=.3,bs=60),root,r2=.10,n=20) for x in(-1.25,1.35)]; b,m,sp=yazar(root,(0,0,0)); bv=bavul(root,(0,0,0),pi/2,.92); G=[marti(root,s) for s in(1.0,.8,.7)]
    lamp(150,root,(-2.3,-4.2,3.2),1.6,'#ffe0bf',to=(0,0,1.3)); lamp(60,root,(2.6,-3.4,2.2),1.2,'#ffc690',to=(0,0,1.3)); T1=D*.50
    def up(t):
        w.at(t); wl=1-fr(t,T1-.25,T1); st=min(t,T1-.12); y=lerp(1.0,.0,st/(T1-.12)); ph=st*7.2; b.location=(.02*math.sin(ph),y,.86+.032*abs(math.sin(ph))*wl); b.rotation_euler=(.05*wl,.04*math.sin(ph)*wl,.05*math.sin(ph)*wl)
        r=fr(t,T1-.02,T1+.42); W0=V((-.30,-.10-.12*math.sin(ph)*wl,.0)); W=W0.lerp(V((-.36,-.20,.86)),r); m.arm(-1,W,mixv((.05,-.3,-1),(.35,-.45,.7),r),mixv((-1,0,.1),(-.8,-.5,.3),r),lerp(.5,.9,r),(-1,.1,-.2)); hk=fr(t,T1+.16,T1+.50); sp(0) if hk<=0 else sp(hk,W)
        m.arm(1,(.34,-.04+.05*math.sin(ph)*wl,-.05),(0,-.1,-1),(1,0,0),1.25,(1,.2,-.1)); M=b.matrix_basis; p=M@V((.35,-.05,-.17)); bv.location=(p.x,p.y,p.z-.44); bv.rotation_euler=(.05*math.sin(ph)*wl,0,pi/2)
        m.head.o.rotation_euler=(-.03+.10*r,.06*r,-.35*math.sin(t*2.0)*wl+.05*r); m.head.look(-.15*math.sin(t*2.0)*wl,.02); m.head.face(.5+.5*r,-.2,.06+.14*r); m.head.blink(.12+.8*bump_(t,T1-.12,.09),.2)
        for i,(g,a) in enumerate(G): q=t*.16+i*.33; a(t,i*2); g.location=((-3.2+6.0*q,4.2-1.2*i,3.35+.25*math.sin(q*5+i)) if i<2 else (3.0-5*q,5.5,2.95)); g.rotation_euler=(0,0,(pi/2+.2) if i<2 else -pi/2)
        e=ease(t/D); cam.location=mixv((.42,-3.35,1.40),(.10,-3.10,1.55),e); aim(cam,mixv((0,.5,1.32),(0,0,1.42),e)); cam.data.lens=26
    return up
# ---- Mecidiye nişanı: 7 ışınlı gümüş yıldız, aralarda ay-yıldız, kırmızı mine göbek
def nisan(par,k=.10):   # yüzü -Y
    e=empty('nsn',par); e.scale=(k,)*3; g=mat('gumus','#e4e6ea',.22,.95,bump=.12,bs=40); a=mat('altin','#e8b04a',.24,.95,bump=.08,bs=60); r=mat('mine','#b3121c',.10,coat=1)
    for i in range(7):
        A=pi/2+2*pi*i/7
        for j in range(-3,4): d=A+j*.085; L=1.0-.085*abs(j); p=empty('is',e); p.rotation_euler.y=-(d-pi/2); mesh('ii',[(-.045,0,.30),(.045,0,.30),(0,-.055,.30),(-.020,0,L),(.020,0,L),(0,-.020,L)],[(0,2,5,3),(2,1,4,5),(3,5,4),(0,1,2)],g,p,smooth=False)
        B=A+pi/7; c=V((.70*math.cos(B),-.02,.70*math.sin(B))); P=[c+V((.085*math.cos(q),0,.085*math.sin(q))) for q in[B-pi/2-2.3+4.6*u/16-pi/2*0 for u in range(17)]]; mesh('ay',*tube([c+V((.075*math.cos(B+pi+q),0,.075*math.sin(B+pi+q))) for q in[-2.1+4.2*u/14 for u in range(15)]],[.006+.022*math.sin(pi*u/14) for u in range(15)],8),g,e); s_=c+V((.055*math.cos(B),-.012,.055*math.sin(B))); [mesh('yz',[(0,0,.045),(-.014,0,0),(.014,0,0),(0,-.012,0)],[(0,1,3),(0,3,2)],g,e,smooth=False).__setattr__('matrix_basis',Matrix.Translation(s_)@Matrix.Rotation(-2*pi*u/5,4,'Y')) for u in range(5)]
    q=Matrix.Rotation(pi/2,4,'X'); mesh('gb',*lathe([(.36,0),(.38,.04),(.34,.09),(.30,.10),(.30,.08),(.001,.08)],56),a,e).matrix_basis=q; mesh('mn',*lathe([(.335,.085),(.30,.105),(.245,.105),(.235,.09)],56),r,e).matrix_basis=q; mesh('ic',*lathe([(.23,.08),(.22,.12),(.14,.150),(.001,.160)],44),a,e).matrix_basis=q
    for i in range(16): u=2*pi*i/16; sph((.285*math.cos(u),-.108,.285*math.sin(u)),(.012,.006,.012),a,e,seg=8)
    ink=mat('oyma','#7a4a12',.5,.6); [mesh('tg',*tube([(x*1.0,-.158,z) for x,z in P],.009,6,16),ink,e) for P in([(-.10,-.05),(-.02,-.09),(.09,-.05),(.10,.0),(.02,.0)],[(-.05,-.03),(-.055,.06),(-.045,.12)],[(0,-.03),(-.005,.07),(.005,.13)],[(.05,-.03),(.045,.06),(.055,.12)],[(-.11,.01),(-.13,-.04),(-.08,-.07)])]; return e
def koltuk(root,loc,s=1):   # boş yaldızlı koltuk
    o=empty('klt',root,loc); o.scale=(s,)*3; g=ALT(); k=mat('kadk','#7d1626',.75,var=.15,vs=4,bump=.3,bs=50,sheen=.7); box((0,0,.46),(.66,.60,.14),k,o,bev=.05); box((0,0,.375),(.72,.66,.06),g,o,bev=.02); box((0,.27,.98),(.60,.10,.86),k,o,bev=.05); mesh('kc',*tube([(-.35,.29,.42),(-.36,.29,1.05),(-.27,.29,1.42),(-.10,.29,1.50),(0,.29,1.60),(.10,.29,1.50),(.27,.29,1.42),(.36,.29,1.05),(.35,.29,.42)],[.035,.035,.038,.036,.050,.036,.038,.035,.035],12,60),g,o); sph((0,.27,1.63),(.07,.03,.06),g,o,seg=20)
    for sx in(-1,1): mesh('kk',*tube([(sx*.35,.26,.78),(sx*.37,.05,.80),(sx*.37,-.24,.77),(sx*.37,-.31,.70)],[.032,.036,.042,.028],12,20),g,o); cyl((sx*.36,-.25,.42),.026,.34,g,o,n=14); [mesh('ay',*tube([(sx*.32,y,.36),(sx*.35,y*1.05,.20),(sx*.32,y*1.1,.0)],[.036,.028,.030],12,14),g,o) for y in(-.27,.27)]
    r=random.Random(3); [sph(((x+(.06 if j%2 else 0)),.214,.70+.13*j),.012,g,o,seg=8) for j in range(6) for x in(-.18,-.06,.06,.18)]; return o
# 5 boş koltuk; mabeyinci nişan kutusunu açar, yazar şaşırır
def s5(sc,cam,D):
    root=empty('r'); dark(sc,(.035,.032,.04)); ev(root,1.9,'#6a2a30'); a=ALT(); box((0,1.86,3.35),(8,.12,.12),a,root); box((0,.7,.05),(1.7,1.6,.10),mat('ceviz','#4a2412',.42,var=.4,vs=3,bump=.25,bs=14,coat=.4),root,bev=.02); box((0,-.4,.004),(1.6,4.4,.02),mat('halik','#7a1a22',.95,var=.35,vs=3,bump=.4,bs=30),root); koltuk(root,(0,1.05,.10),1.12)
    b,m=bey(root,(-.47,-.42,0),.62,'#1c1d26','#8b8076','#c98f68'); saclar(m); c,n,sp=yazar(root,(.47,-.42,0),-.62); [mesh('omz',*lathe([(.001,.03),(.07,.022),(.085,0)],24),a,m.t).__setattr__('location',(s*.20,0,.555)) for s in(-1,1)]; [mesh('ks',*tube([(-.02+q*.03,-.170,.19+.0),(.10+q*.02,-.178,.36),(.17,-.10,.55)],.007,8,18),a,m.t) for q in(0,1)]
    kt=empty('kt',m.t); v=mat('kadl','#1c2c5a',.8,var=.15,vs=6,sheen=.7); ds=mat('kutud','#4a1420',.4,coat=.5); box((0,0,0),(.27,.20,.05),ds,kt,bev=.008); box((0,0,.022),(.245,.175,.02),v,kt); kp=empty('kp',kt,(0,.10,.028)); box((0,-.10,.016),(.27,.20,.032),ds,kp,bev=.008); box((0,-.10,-.001),(.24,.17,.006),mat('satn','#e8dcc4',.4,sheen=.5),kp); ns=nisan(root,.115); ns.rotation_mode='XYZ'; G=Glint(root,7,4,.13); L=light('POINT',(0,-.75,1.35),.1,'#ffe0a0',.08,root)
    lamp(105,root,(-1.5,-3.0,2.9),1.4,'#ffe2c0',to=(0,-.2,1.3)); lamp(45,root,(1.8,-2.6,2.1),.9,'#ffcf9c',to=(.2,-.3,1.3)); CH=lamp(26,root,(0,-.1,3.0),.5,'#ffd9a0',to=(0,1.1,.8)); T1=D*.50
    def up(t):
        q=fr(t,T1,T1+.35); w=fr(t,T1+.12,T1+.55); u=t/D; [m.arm(sx,(sx*.150,-.345,.235),(-sx*.45,-.85,.0),(sx*.6,.1,.7),.30,(sx*.9,.1,-.5)) for sx in(-1,1)]; kt.location=(0,-.44,.262); kp.rotation_euler.x=-1.95*q; m.t.rotation_euler=(.05+.05*q,0,0); m.head.o.rotation_euler=(.06+.10*q,0,.18*(1-q)); m.head.look(.12*(1-q),.10*q); m.head.face(.1+.3*q,0,.06+.12*abs(math.sin(t*9))*(t<T1)); m.head.blink(.30+.7*bump_(t,D*.30,.08),0)
        W=V((-.15,-.30,.17)); n.arm(-1,W,(.5,-.8,-.2),(-.3,-.3,1),1.0,(-.9,.2,-.4)); sp(1); H_=[o for o in n.t.children if o.name.startswith('mln')][0]; H_.location=(.02,-.40,.13); H_.rotation_euler=(.95,0,0); h=fr(t,T1+.35,T1+.8); n.arm(1,V((.17,-.30,.14)).lerp(V((.13,-.245,.42)),h),mixv((-.5,-.8,-.1),(-1,.05,.18),h),mixv((.3,-.2,1),(0,-1,.1),h),lerp(.9,.12,h),(.9,.2,-.5))
        s=fr(t,.10,.45)*(1-fr(t,T1-.05,T1+.25)); n.head.o.rotation_euler=(-.02+.14*(1-s)*q,.0,-.36*s+.10*(1-s)); n.head.look(-.30*s,.10*q); n.head.face(.2+.9*q+.4*s,.0,.08+.35*q*(1-.5*h)); n.head.blink(.12+.8*bump_(t,T1+.05,.09),.6*q); n.t.rotation_euler=(.03,0,-.10*s)
        P0=b.matrix_basis@(m.t.matrix_basis@V((0,-.44,.30))); P1=V((0,-.98,1.56)); ns.location=P0.lerp(P1,w)+V((0,0,.012*math.sin(t*3)*w)); sc_=lerp(.085,.19,w); ns.scale=(sc_*min(1,q*3+.001),)*3; ns.rotation_euler=(-1.4*(1-w),0,.55*(1-w)+.28*math.sin(t*2.2)*w); L.data.energy=.1+9*w; L.location=(0,-1.25,1.62); CH.data.energy=lerp(60,18,q)
        G.at(t,[V((x,-1.03,1.56+z)) for x,z in((.12,.10),(-.13,.06),(.03,-.14),(-.06,.16),(.15,-.06))],cam,w); e=ease(t/D); cam.location=mixv((0,-3.62,1.72),(0,-3.30,1.60),e); aim(cam,mixv((0,.0,1.28),(0,-.2,1.36),e)); cam.data.lens=27
    return up
# 6 son soru: padişah paravanın kenarından; gölgede yazar elini uzatır, sonra yine bıçak (ilk sahneye döner)
def s6(sc,cam,D):
    root=empty('r'); yatakodasi(root,sc); o,F=paravan(root,(0,1.05,0),0,c=(.10,0,1.45)); g,k,e_=g_okuyan(o); y,s,kl=g_yazar(o); b,m=padisah(root,(-.50,-.05,-.02),pi-.22)
    lamp(30,root,(-1.7,-2.6,2.9),1.3,'#7f9dff',to=(-.3,0,1.2)); R=[light('AREA',(sx*.30,.90,1.5),30,'#ff9a45',.8,root) for sx in(-1,1)]; [aim(l,(-.2,-.8,1.2)) for l in R]; T1=D*.46; T2=D*.83
    def up(t):
        fl=1+.10*MN.noise(V((t*5,0,1)))+.05*MN.noise(V((t*13,2,1))); dim=1-.55*max(bump_(t,T1-.10,.22),bump_(t,T2,.20)); F(fl*dim); [setattr(l.data,'energy',30*fl*dim) for l in R]
        A=t<T1-.10 or t>=T2; [setattr(q,'hide_render',not A) for q in g.children_recursive if q.type=='MESH']; [setattr(q,'hide_render',A) for q in y.children_recursive if q.type=='MESH']; z=1.42; st=fr(t,T2+.02,T2+.20)
        g.location=(-.07,-.034,1.24+.01*math.sin(t*3)); g.scale=(z,1,z); k.rotation_euler.y=(.75+.05*math.sin(t*5)) if t<T1 else lerp(.7,-.35,st); e_.rotation_euler.y=(2.3 if t<T1 else lerp(.4,-.15,st))+.03*math.sin(t*17)*st
        u=fr(t,T1-.05,T1+.35); hi=fr(t,T1+.45,T1+.75)*(1-fr(t,T2-.75,T2-.45)); y.location=(-.45+.40*u,-.034,1.24); y.scale=(z,1,z); kl.rotation_euler.y=.75-.75*fr(t,T1+.1,T1+.5)+.05*math.sin(t*8)*u; s.location=(.03*hi,0,.285+.10*hi); s.rotation_euler.y=.30*hi
        ln=.5+.5*math.sin(t*1.8); r=fr(t,T1,T1+.35); f=fr(t,T2,T2+.12); b.location=(-.50+.03*r,-.05+.03*r-.06*f,.84); b.rotation_euler=(.03+.05*r-.08*f,0,pi-.22+.10*r); m.head.o.rotation_euler=(-.06-.08*f,.12*math.sin(t*1.5)*(1-r)+.10*r,.12*r); rahat(m,-1); h=fr(t,T1+.55,T1+1.0)*(1-fr(t,T2-.10,T2+.10)); m.arm(1,V((.30,-.10,-.02)).lerp(V((.27,-.40,.32)),h),mixv((.1,-.25,-1),(.05,-1,.15),h),mixv((1,0,.1),(.6,0,.8),h),lerp(.45,.12,h),(.9,.4,-.1))
        e=ease(t/D); cam.location=mixv((.20,-3.25,1.70),(.02,-2.85,1.72),e); aim(cam,mixv((.0,.5,1.30),(.0,.5,1.34),e)); cam.data.lens=27
    return up
ALL={f's{i}':globals()[f's{i}'] for i in range(7)}; ALL={k:gizli_isik(f) for k,f in ALL.items()}; _k['ALL']=ALL
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
