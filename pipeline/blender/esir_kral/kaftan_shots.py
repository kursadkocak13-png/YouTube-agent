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
