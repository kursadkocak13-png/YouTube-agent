# tk.py — takvim, uçan yaprak, fesli kâtip (1917), oda, yorgan
from gshots import *; from gem import Glint; from lib3 import _M; from env import world,sea; from croc import recol,mosque
Qn=__import__('mathutils').Quaternion
def imgmat(fn):
    n='im_'+fn
    if n in _M: return _M[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.75; im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath(f'tex/{fn}.png'),check_existing=True); nt.links.new(im.outputs[0],b.inputs['Base Color']); m.cycles.emission_sampling='NONE'; _M[n]=m; return m
def yaprak(par,fn,w=.30,bend=0,twist=0):   # üst kenarı (0,0,0), yüzü -Y; bend: alt ucun öne kıvrılması
    n,k=6,10; h=w*1.375; vs=[];uv=[]
    for j in range(k+1):
        for i in range(n+1): u,v=i/n,j/k; vs.append(((u-.5)*w,-bend*w*v*v-twist*w*(u-.5)*v,-h*v*(1-.12*abs(bend)*v))); uv.append((u,1-v))
    o=mesh('ypr',vs,[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1) for j in range(k) for i in range(n)],imgmat(fn),par); L=o.data.uv_layers.new(name='UVMap')
    for l in o.data.loops: L.data[l.index].uv=uv[l.vertex_index]
    return o
class Takvim:
    """k ölçek; genişlik .40k, boy .66k; merkez loc; yüzü -Y"""
    def __init__(s,par,loc,k,sayfa,board='#6e1420',ayak=False):
        s.o=o=empty('tkv',par,loc); o.scale=(k,)*3; g=mat('trimk','#d9a441',.34,.85,bump=.2,bs=60); bm=mat('brd'+board,board,.5,var=.2,vs=6,coat=.4)
        box((0,.012,0),(.40,.024,.66),bm,o,bev=.012); [box((0,-.004,z),(.385,.01,.012),g,o) for z in(-.318,.318)]; [box((x,-.004,0),(.012,.01,.64),g,o) for x in(-.188,.188)]
        sph((0,-.004,.268),(.030,.010,.030),g,o,seg=20); [sph((sx*.055,-.004,.262),(.022,.008,.012),g,o,seg=14,rot=(0,sx*.4,0)) for sx in(-1,1)]; [sph((sx*.105,-.004,.256),(.017,.007,.009),g,o,seg=14,rot=(0,sx*.5,0)) for sx in(-1,1)]
        box((0,-.026,-.045),(.306,.05,.425),mat('blok','#e2d3ae',.9,var=.15,vs=2),o,bev=.003); box((0,-.052,.168),(.318,.014,.028),mat('metal','#a08a5a',.3,.9),o,bev=.003); [sph((x,-.060,.168),.007,g,o,seg=10) for x in(-.12,.12)]
        if ayak: box((0,.03,-.345),(.44,.16,.035),bm,o,bev=.008)
        s.p=[yaprak(o,f,.30,.02) for f in sayfa]; [setattr(q,'location',(0,-.0535,.165)) for q in s.p]; s.show(0)
    def show(s,i): [setattr(q,'hide_render',j!=i) for j,q in enumerate(s.p)]
class Ucan:
    """takvimden kopup uçan yaprak"""
    def __init__(s,par,fn,k,seed): r=random.Random(seed); s.o=yaprak(par,fn,.30*k,r.uniform(.25,.7),r.uniform(-.5,.5)); s.r=(r.uniform(-1,1),r.uniform(.6,1.3),r.uniform(-1,1)); s.sx=r.choice((-1,1))*r.uniform(.35,1.0)
    def at(s,p0,t,d=V((0,-1.5,.35)),g=.55,life=1.5):   # t: kopuştan beri
        s.o.hide_render=t<=0 or t>life
        if t<=0: return
        q=1-math.exp(-2.2*t); s.o.location=V(p0)+V((s.sx*.75*q+.05*math.sin(t*7+s.sx*9),d[1]*q,d[2]*q*1.6-g*t*t)); s.o.rotation_euler=(-1.5*q*s.r[1]-.5*t,s.r[0]*1.6*t,s.r[2]*1.9*t)
def fes(m,takke=False):   # sarık → fes, sakal gider, saç bandı gelir
    h=m.head.o; M=m.M
    for o in list(h.children):
        if o.type=='MESH' and (o.name.startswith('beard') or o.name.startswith('cap') or (o.name.startswith('t') and o.data.materials and o.data.materials[0]==M['turb'])): o.hide_render=True
    torus((0,.022,.060),.106,.020,M['hair'],h,(-.36,0,0),56,12); sph((0,.052,.022),(.113,.092,.098),M['hair'],h,seg=28)
    if takke: mesh('tk',*lathe([(.122,0),(.124,.03),(.112,.075),(.08,.112),(.04,.13),(.001,.134)],48),mat('takke','#efe9da',.9,var=.1,vs=9,bump=.7,bs=70),h).location=(0,.016,.066); return
    f=empty('fes',h,(0,.016,.070)); f.rotation_euler.x=-.07; mesh('fz',*lathe([(.120,0),(.119,.02),(.112,.08),(.104,.145),(.098,.158),(.001,.162)],56),mat('fesk','#8e1a1c',.85,var=.12,vs=9,bump=.35,bs=90,sheen=.6),f)
    k=mat('puskul','#15100e',.7,bump=.5,bs=90); mesh('ps',*tube([(0,0,.165),(.03,.03,.172),(.085,.055,.160),(.112,.06,.12),(.116,.06,.06)],[.004,.005,.005,.006,.010],8,20),k,f); mesh('pt',*tube([(.116,.06,.07),(.118,.06,.035),(.119,.06,-.02)],[.008,.016,.019],12,8),k,f)
def gizle(m): [setattr(o,'hide_render',True) for o in m.t.children_recursive if o.type=='MESH' and o.data.materials and o.data.materials[0]==m.M['sash']]
def _ren(**k): recol(turb='#efe6d2',capm='#9c2018',**k)
def gecelik(par,loc,rx=0,ry=0):   # entarili kâtip; kök kalça
    _ren(kaf='#d8d2c0',sash='#d8d2c0',hair='#1f130c',skin='#c98f68',boot='#c98f68'); old=_M.pop('trim',None); _M['trim']=mat('trimb','#f1ecdf',.85,bump=.3,bs=60); b=empty('st',par,loc); b.rotation_euler=(rx,ry,0); m=Man(b,1.22); _M.pop('trim'); (_M.__setitem__('trim',old) if old else None); fes(m,True); gizle(m)
    mesh('hem',*lathe([(.30,-.62),(.26,-.35),(.225,0),(.2,.1)],50,lambda a,z:(1+.03*math.sin(9*a),.8+.03*math.sin(9*a)),cap=False),m.M['kaf'],b).modifiers.new('s','SOLIDIFY').thickness=.012
    return b,m
def bey(par,loc,rot=0,renk='#23283a',sac='#1f130c',ten='#c98f68'):   # setreli, fesli memur
    _ren(kaf=renk,sash=renk,hair=sac,skin=ten,boot='#17110e',salvar='#4a4744'); old=_M.pop('trim',None); _M['trim']=mat('trimw','#efe9da',.8,bump=.2,bs=70); b=empty('st',par,(loc[0],loc[1],loc[2]+.86)); b.rotation_euler.z=rot; m=Man(b,1.22); _M.pop('trim'); (_M.__setitem__('trim',old) if old else None); fes(m); gizle(m)
    [m.leg(sx,(sx*.12,.02,-.80),(sx*.3,-2,0),(sx*.25,-1,-.1),skirt=False) for sx in(-1,1)]; [setattr(o,'hide_render',True) for o in b.children_recursive if o.name.startswith('sal')]; [mesh('pnt',*tube([(sx*.085,0,-.20),(sx*.095,-.01,-.45),(sx*.115,.0,-.68),(sx*.12,.01,-.80)],[.105,.092,.080,.078],24,20,fold=.015),m.M['salvar'],b) for sx in(-1,1)]; mesh('hem',*lathe([(.268,-.50),(.25,-.25),(.225,0),(.2,.1)],60,lambda a,z:(1+.02*math.sin(7*a),.8+.02*math.sin(7*a)),cap=False),m.M['kaf'],b).modifiers.new('s','SOLIDIFY').thickness=.012
    kr=mat('krv','#7a1a1e',.6,var=.2,vs=20,sheen=.3); [sph((sx*.030,-.090,.600),(.030,.013,.018),kr,m.t,seg=16,rot=(0,sx*.3,0)) for sx in(-1,1)]; sph((0,-.095,.600),(.011,.013,.013),kr,m.t,seg=12); return b,m
def arm2(b,m,side,p,d,up,curl=.3,pole=None):
    M=(b.matrix_basis@m.t.matrix_basis).inverted(); R=M.to_quaternion(); m.arm(side,M@V(p),R@V(d),R@V(up),curl,pole)
def rahat(m,sx,k=0): m.arm(sx,(sx*.30,-.10+k,-.02),(sx*.1,-.25,-1),(sx,0,.1),.45,(sx*.9,.4,-.1))
def ev(root,y=1.3,renk='#5b6f63',pen_x=None):   # duvar kâğıtlı oda; pen_x: kar yağan pencere
    w=mat('dk'+renk,renk,.9,var=.10,vs=2.5,bump=.15,bs=30); box((0,y+.1,1.8),(7,.2,3.8),w,root); d=mat('lambri','#4b2c18',.5,var=.35,vs=3,bump=.3,bs=14,coat=.25); box((0,y-.02,.42),(7,.08,.84),d,root); box((0,y-.05,.86),(7,.07,.05),d,root,bev=.01); a=mat('dkd'+renk,'#c7b27a',.7)
    for i in range(-8,9):
        for j in range(8): sph((i*.30+(.15 if j%2 else 0),y-.002,1.05+.30*j),(.022,.003,.036),a,root,seg=10); [sph((i*.30+(.15 if j%2 else 0)+sx*.030,y-.002,1.03+.30*j),(.018,.003,.010),a,root,seg=8,rot=(0,sx*.5,0)) for sx in(-1,1)]
    box((0,-1,-.03),(8,6,.06),mat('doseme','#5a3a22',.55,var=.35,vs=2.5,bump=.3,bs=12,coat=.2),root)
def pencere(root,x,y,z=1.75,w=.95,h=1.25,c='#26406e',e=.8):
    g=mat('pencam'+c,'#000000',.4,emit=c,es=e); box((x,y-.01,z),(w,.03,h),g,root); f=mat('dograma','#e4dcc6',.55,var=.1,vs=5); [box((x+s*w/2,y-.05,z),(.07,.10,h+.1),f,root,bev=.008) for s in(-1,0,1)]; [box((x,y-.056,z+s*h/2),(w+.11,.112,.074),f,root,bev=.008) for s in(-1,.25,1)]; box((x,y-.11,z-h/2-.05),(w+.22,.22,.05),f,root,bev=.01); return g
class Kar:
    def __init__(s,root,n,x,y,z,r=.012,seed=2,m=None):
        q=random.Random(seed); m=m or glow('kar','#e8f0ff',1.1); s.z=z; s.P=[]
        for i in range(n): o=sph((0,0,0),q.uniform(.6,1.3)*r,m,root,seg=8); o.visible_shadow=False; s.P.append((o,q.uniform(*x),q.uniform(*y),q.uniform(0,z[1]-z[0]),q.uniform(.45,.8),q.random()*6))
    def at(s,t):
        H=s.z[1]-s.z[0]
        for o,x,y,z,v,p in s.P: o.location=(x+.10*math.sin(t*1.3+p),y,s.z[0]+(z-v*t)%H)
def isilti(): return mat('isilti','#e8b04a',.35,.4,emit='#ffc45a',es=.9)
def gizli_isik(f):
    def g(sc,cam,D): u=f(sc,cam,D); [setattr(o,'visible_camera',False) for o in sc.objects if o.type=='LIGHT']; return u
    return g
def bagli_kutu(par,s=.20):   # kurdeleli hediye; taban merkezi (0,0,0)
    e=empty('kutu',par); k=mat('kutum','#2f6a70',.6,var=.15,vs=8); r=mat('kurdele','#c22f2a',.4,sheen=.4); box((0,0,s*.36),(s,s*.8,s*.72),k,e,bev=.004); box((0,0,s*.36),(s*.16,s*.82,s*.735),r,e); box((0,0,s*.36),(s*1.015,s*.14,s*.735),r,e); [mesh('fy',*tube([(0,0,s*.74),(sx*s*.22,-.01,s*.98),(sx*s*.40,-.01,s*.86),(sx*s*.18,-.01,s*.74),(0,0,s*.74)],[.006,.016,.018,.012,.006],8,24,flat=.35),r,e) for sx in(-1,1)]; sph((0,-.006,s*.75),.016,r,e,seg=12); return e
