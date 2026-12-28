# actor.py — Lâgari Hasan, roketi, kanatları; padişah (arkadan) ve kalabalık
from lib3 import *
def mats():
    return dict(skin=mat('skin','#c98f68',.5,var=.08,vs=9,sub=.12),kaf=mat('kaf','#14606b',.75,var=.18,vs=5,bump=.25,bs=60,sheen=.4),trim=mat('trim','#d9a441',.38,.75,bump=.3,bs=90),
     sash=mat('sash','#b5371f',.7,var=.2,vs=14,bump=.3,bs=40,sheen=.3),salvar=mat('salvar','#e0cfa8',.8,var=.12,vs=7,bump=.25,bs=50),boot=mat('boot','#6b2f17',.45,var=.25,vs=8,coat=.2),
     turb=mat('turb','#efe6d2',.8,var=.06,vs=10,bump=.35,bs=55,sheen=.3),cap=mat('capm','#9c2018',.7,bump=.2,bs=60),hair=mat('hair','#20130c',.55,var=.4,vs=30,bump=.7,bs=70),
     eye=mat('eye','#f3eee4',.12,coat=.6),iris=mat('iris','#4b2a12',.15,coat=.8),pup=mat('pup','#050404',.08,coat=1),lip=mat('lip','#a65a48',.5),spec=glow('spec','#ffffff',2.5))
class Head:
    """Kafa yerel uzayı: yüz -Y'ye bakar, merkez (0,0,0)"""
    def __init__(s,par,loc=(0,0,0),k=1.0):
        M=mats(); s.o=empty('head',par,loc); s.o.scale=(k,)*3; h=s.o
        sk=sculpt([((0,.012,.03),(.108,.125,.125)),((0,-.02,-.055),(.084,.092,.085)),((0,-.065,-.108),(.04,.036,.032)),((-.056,-.054,-.032),(.038,.036,.034)),((.056,-.054,-.032),(.038,.036,.034)),
            ((0,-.108,.036),(.075,.024,.018)),((0,-.128,-.004),(.0165,.026,.042),(-.32,0,0)),((0,-.147,-.03),(.0215,.021,.018)),((-.02,-.132,-.034),(.0135,.0155,.012)),((.02,-.132,-.034),(.0135,.0155,.012)),
            ((-.111,.012,-.005),(.014,.026,.036),(0,0,.25)),((.111,.012,-.005),(.014,.026,.036),(0,0,-.25)),((0,.03,-.15),(.06,.062,.1))],M['skin'],h,.0042,7,'skull'); bake(sk)
        s.eyes=[];s.lids=[];s.brow=[]
        for sx in(-1,1):
            e=empty('eye',h,(sx*.041,-.0915,.006)); sph((0,0,0),.0265,M['eye'],e); 
            sph((0,-.0205,0),(.0125,.0072,.0125),M['iris'],e,seg=20); sph((0,-.0252,0),(.0066,.0035,.0066),M['pup'],e,seg=16); sph((-.0045,-.0272,.005),(.0024,.0014,.0024),M['spec'],e,seg=10); s.eyes.append(e)
            for up in(1,-1):   # göz kapağı: çeyrek küre kabuk
                R=[[V((.0295*math.cos(a),-.0295*math.sin(a)*math.cos(b),.0295*math.sin(a)*math.sin(b))) for a in [pi*i/16 for i in range(17)]] for b in [pi/2*j/8 for j in range(9)]]
                vs,fs=rings(R,cap=False,closed=False); l=mesh('lid',vs,fs,M['skin'],h); l.location=(sx*.041,-.0915,.006); so=l.modifiers.new('s','SOLIDIFY'); so.thickness=.0035; s.lids.append((l,up))
            b=mesh('brow',*tube([(-.031,.006,-.006),(-.012,-.006,.004),(.012,-.006,.006),(.033,.012,-.002)],[.003,.0088,.0085,.0025],10,14,flat=1.0),M['hair'],h); b.location=(sx*.043,-.119,.046); b.scale.x=sx; s.brow.append(b)
        # bıyık, sakal, ağız
        for sx in(-1,1): mesh('mus',*tube([(0,-.1455,-.0545),(sx*.022,-.143,-.06),(sx*.044,-.126,-.067),(sx*.062,-.112,-.058)],[.0085,.0125,.0085,.0018],12,16),M['hair'],h)
        s.mouth=sph((0,-.121,-.079),(.019,.008,.0055),mat('mouthin','#3a100c',.5),h,'mouth'); sph((0,-.1185,-.0875),(.0185,.0095,.006),M['lip'],h)
        bd=sculpt([((0,-.028,-.115),(.074,.078,.05)),((0,-.075,-.128),(.043,.04,.043)),((-.077,-.018,-.062),(.022,.034,.058)),((.077,-.018,-.062),(.022,.034,.058)),((-.057,-.05,-.1),(.034,.04,.038)),((.057,-.05,-.1),(.034,.04,.038)),((0,-.072,-.165),(.024,.024,.03))],M['hair'],h,.0045,5,'beard')
        t=bpy.data.textures.new('bt','CLOUDS'); t.noise_scale=.012; d=bd.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=.007; d.mid_level=.5; bake(bd)
        # kavuk + sarık (sarma şeritler)
        mesh('cap',*lathe([(.11,.0),(.112,.05),(.1,.11),(.085,.133),(.06,.152),(.03,.162),(.001,.165)],60,lambda a,z:1+.02*math.cos(12*a)),M['cap'],h).location=(0,.014,.078)
        rnd=random.Random(4)
        for i in range(13):
            f=i/12; q=min(1,.15+.28*i); R=.116+.016*math.sin(pi*f); torus((0,.012,.0915+.076*f),R,.0215,M['turb'],h,(q*rnd.uniform(-.24,.24),q*rnd.uniform(-.24,.24),rnd.uniform(0,6)),88,16)
        s.look(0,0); s.blink(.3)
    def look(s,yaw,pitch):
        for e in s.eyes: e.rotation_euler=(pitch,0,yaw)
    def blink(s,c,wide=0):  # c: 0 açık 1 kapalı
        for l,up in s.lids: l.rotation_euler.x=(0.95*(1-c)-.12+.25*wide)*-1 if up>0 else pi*0+ (pi/2+ (0.62*(1-c)))
    def face(s,raise_=0,frown=0,open_=0):
        for b,sx in zip(s.brow,(-1,1)): b.location.z=.045+.009*raise_-.005*frown; b.rotation_euler=(0,sx*(.3*frown-.12*raise_),0)
        s.mouth.scale=(.019-.004*open_,.008,.0045+.014*open_)
def hand(par,W,d,up,side,curl=.2,m=None,k=1.15):
    """W bilek, d parmak yönü, up elin sırtı"""
    cu=curl if isinstance(curl,(tuple,list)) else (curl,)*5; d=V(d).normalized(); up=V(up); up=(up-d*up.dot(d)).normalized(); x=d.cross(up)*side; m=m or mats()['skin']; A=[]
    def P(a,b,c): return V(W)+(d*a+x*b+up*c)*k
    vs=[];fs=[]
    def add(vf):
        b=len(vs); vs.extend(vf[0]); fs.extend(tuple(i+b for i in f) for f in vf[1])
    add(tube([P(-.02,0,0),P(.02,0,.002),P(.055,0,.003),P(.088,0,0)],[.024,.031,.037,.032],14,8,flat=.55,up=up))
    for i in range(4):
        b=(-.0255+.017*i); l=[.066,.076,.072,.056][i]; pts=[]; a=0; p=P(.08,b,0); pts=[p]
        for j,s in enumerate((.42,.32,.26)): a+=cu[i]*(1.15+.25*j); p=p+(d*math.cos(a)-up*math.sin(a))*l*s*k; pts.append(p)
        add(tube(pts,[.0098,.0092,.0085,.006],10,9))
    a=cu[4]; p=P(.022,-.03,-.004); add(tube([p,p+(d*.03-x*.022-up*.01)*k,p+(d*.055-x*(.026-.03*a)-up*(.012+.025*a))*k],[.0125,.011,.007],10,8))
    return vs,fs
class Man:
    """Lâgari. Kök: kalça. Yüz -Y. Uzuvlar her karede yeniden örülür."""
    def __init__(s,par,head_k=1.22):
        M=s.M=mats(); s.o=empty('man',par); s.t=empty('torso',s.o); s.head=Head(s.t,(0,-.012,.765),head_k)
        def fold(a,z): return (1.0+.012*math.sin(9*a+z*8),.76+.012*math.sin(7*a-z*10))
        mesh('body',*lathe([(.205,-.07),(.21,0),(.196,.08),(.186,.16),(.2,.28),(.222,.4),(.222,.47),(.196,.535),(.13,.58),(.075,.61),(.066,.66)],44,fold),M['kaf'],s.t)
        mesh('collar',*lathe([(.088,.575),(.102,.585),(.098,.625),(.082,.635)],32,lambda a,z:(1,.9)),M['trim'],s.t)
        for i in range(4): torus((0,0,.095+.026*i),.193-.002*i,.0185,M['sash'],s.t,(random.Random(i).uniform(-.05,.05),0,0),48,10).scale=(1,.78,1)
        mesh('knot',*tube([(.09,-.155,.14),(.12,-.185,.05),(.105,-.19,-.05),(.125,-.175,-.13)],[.022,.028,.032,.036],10,12,flat=.4),M['sash'],s.t)
        for k in range(6): sph((0,-.158-.012*math.sin(k/5*pi),.2+.062*k),.0135,M['trim'],s.t,seg=14)
        for sx in(-1,1): mesh('pl',*tube([(sx*.019,-.151,.19),(sx*.019,-.168,.33),(sx*.019,-.172,.45),(sx*.028,-.12,.57)],.0055,8,16),M['trim'],s.t)
        s.dyn={}
        s.sho=(.205,0,.50); s.hip=(.105,0,.0)
    def _d(s,key,vf,m,par):
        if key not in s.dyn: s.dyn[key]=mesh(key,*vf,m,par)
        else: setmesh(s.dyn[key].data,*vf)
    def arm(s,side,W,d,up,curl=.9,pole=None):
        """W: bilek (torso uzayı)"""
        a=V((side*s.sho[0],s.sho[1],s.sho[2])); W=V(W); e=ik(a,W,.29,.27,pole or (side*.8,.3,-.2)); k='R' if side<0 else 'L'
        c=W+(e-W).normalized()*.035
        s._d('slv'+k,tube([a-V((side*.07,0,-.015)),a,a.lerp(e,.5),e,e.lerp(c,.5),c],[.082,.085,.072,.064,.062,.068],32,34,fold=.03),s.M['kaf'],s.t)
        s._d('cuf'+k,tube([c+(e-c).normalized()*.03,c+(W-c)*.1,c+(W-c)*.25],[.0705,.0735,.0725],32),s.M['trim'],s.t)
        s._d('hnd'+k,hand(None,W,d,up,side,curl),s.M['skin'],s.t)
    def leg(s,side,A,pole,toe=(0,-1,-.2),skirt=True):
        """A: ayak bileği (man uzayı)"""
        h=V((side*s.hip[0],s.hip[1],s.hip[2])); A=V(A); n=ik(h,A,.43,.43,pole); k='R' if side<0 else 'L'
        s._d('sal'+k,tube([h,h.lerp(n,.5),n,n.lerp(A,.4),n.lerp(A,.78)],[.11,.118,.1,.088,.06],30,26,fold=.03),s.M['salvar'],s.o)
        if skirt: s._d('skt'+k,tube([h+V((side*-.03,0,.04)),h.lerp(n,.3)+V((0,0,.02)),h.lerp(n,.62)+V((0,0,.012)),h.lerp(n,.93)],[.137,.146,.146,.153],40,24,fold=.04),s.M['kaf'],s.o)
        if skirt: s._d('sed'+k,tube([h.lerp(n,.91),h.lerp(n,.945)],[.1575,.1585],40,3,fold=.04),s.M['trim'],s.o)
        t=V(toe).normalized(); s._d('bt'+k,tube([n.lerp(A,.66),n.lerp(A,.88),A+V((0,0,0)),A+t*.07+V((0,0,-.028)),A+t*.15+V((0,0,-.034)),A+t*.2+V((0,0,-.012))],[.094,.074,.062,.054,.044,.012],24,26),s.M['boot'],s.o)
def feather(L,w,m,par):
    vs=[];n=9
    for i in range(n+1):
        t=i/n; h=w*math.sin(pi*min(1,(t*.86+.14)))**.55*(1 if t<.8 else 1-((t-.8)/.2)**2*.7)
        for u in(-1,0,1): vs.append((u*h*.5,.012*abs(u)*-1+ .03*L*t*t,-t*L))
    fs=[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(n) for j in(0,1)]
    return vs,fs
class Wings:
    """kartal kanatları (torso arkası). open 0..1"""
    def __init__(s,par,loc=(0,.17,.44)):
        s.o=empty('wings',par,loc); s.F=[]; br=mat('fea1','#4a2c17',.6,var=.35,vs=4,bump=.4,bs=30); go=mat('fea2','#9a6a34',.6,var=.3,vs=4,bump=.4,bs=30); cr=mat('fea3','#d8c49a',.6,var=.2,vs=4,bump=.3,bs=30); wd=mat('wood2','#7a4d27',.55,var=.3,vs=6)
        s.wd=wd; s.bone={}
        for sx in(-1,1):
            for row,(n,L,w,mt) in enumerate(((13,.95,.15,br),(12,.6,.135,go),(11,.34,.12,cr))):
                for i in range(n):
                    f=i/(n-1); o=mesh('f',*feather(L*(1+.42*f**1.5-(.18 if f<.2 else 0)),w,mt,None),mt,s.o); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.006; s.F.append((o,sx,row,f))
        s.set(0)
    def set(s,op,flap=0,sweep=0):
        for sx in(-1,1):
            sp=lambda f,sx=sx:V((sx*lerp(.06+.13*f,.1+1.55*f,op),lerp(.03+.05*f,.05+.12*math.sin(f*pi)+sweep*f,op),lerp(.12+.1*math.sin(f*pi),.1+.26*math.sin(f*pi*.62)+flap*f*f*.9,op)))
            P=[sp(i/12) for i in range(13)]; vf=tube(P,interp([.024,.02,.012],12),10)
            if sx in s.bone: setmesh(s.bone[sx].data,*vf)
            else: s.bone[sx]=mesh('bone',*vf,s.wd,s.o)
            for o,q,row,f in s.F:
                if q!=sx: continue
                p=sp(f); a=lerp(.05+.1*f,.12+1.12*f**1.6,op); o.location=p+V((0,.014*row-.012,.005*row)); o.rotation_euler=(lerp(.1,.12,op)+.02*row,-sx*a,0)
class Rocket:
    """Yedi kollu fişek. Kök: eyerin oturma noktası; gövde aşağı iner."""
    H=1.75
    def __init__(s,par):
        s.o=empty('rocket',par); o=s.o; w=mat('stave','#7d4b24',.6,var=.4,vs=5,bump=.5,bs=26); ir=mat('iron','#4a4743',.42,.85,var=.3,vs=9,bump=.25); red=mat('rred','#a3281b',.55,var=.18,vs=7,bump=.15); go=mat('trim','#d9a441',.38,.75,bump=.3,bs=90)
        cr=mat('rcream','#e2d2a6',.65,var=.12,vs=8); rope=mat('rope','#a88654',.85,bump=.8,bs=120); lea=mat('lea','#5a2a14',.45,var=.25,vs=9,bump=.3,coat=.15); dk=mat('soot','#17110d',.8)
        H=s.H; mesh('barrel',*lathe([(.2,-H),(.27,-H+.03),(.3,-H+.3),(.315,-H*.5),(.3,-.35),(.27,-.17),(.21,-.1)],48,lambda a,z:1-.018*(abs(math.sin(8*a))<.16)),w,o)
        for z,r in((-H+.12,.292),(-H+.5,.316),(-H*.5,.322),(-.6,.318),(-.28,.302)): mesh('hoop',*lathe([(r-.012,z-.03),(r+.006,z-.028),(r+.006,z+.028),(r-.012,z+.03)],48),ir,o); [sph((math.cos(a)*(r+.006),math.sin(a)*(r+.006),z),.009,ir,o,seg=10) for a in [2*pi*i/16 for i in range(16)]]
        s.noz=[]
        for i in range(7):
            a=2*pi*i/7-pi/2+pi/7; x,y=math.cos(a)*.435,math.sin(a)*.435; c=empty('tube',o,(x,y,-H-.12)); L=1.42
            mesh('tb',*lathe([(.075,0),(.108,.03),(.108,L),(.1,L+.01)],28),red,c); mesh('tc',*lathe([(.128,L),(.122,L+.02),(.07,L+.17),(.008,L+.33)],28),go,c)
            for z,mt,h in((.1,go,.07),(.42,cr,.16),(.5,go,.03),(.8,cr,.16),(.88,go,.03),(L-.09,go,.05)): mesh('bd',*lathe([(.1,z-h/2),(.1125,z-h/2+.004),(.1125,z+h/2-.004),(.1,z+h/2)],28),mt,c)
            mesh('nz',*lathe([(.05,.0),(.062,0),(.09,-.09),(.082,-.09),(.05,-.01)],24),dk,c); s.noz.append((x,y,-H-.21))
            for z in(-1.35,-.72): b=box((math.cos(a)*.33,math.sin(a)*.33,z),(.1,.05,.045),ir,o,(0,0,a))
        for z in(-1.31,-1.27,-.68,-.64): torus((0,0,z),.548,.0145,rope,o,fn=lambda a:.006*math.sin(20*a))
        # eyer + tutamaklar
        mesh('sad',*lathe([(.01,-.12),(.25,-.12),(.265,-.07),(.23,-.02),(.12,-.035),(.001,-.04)],40,lambda a,z:(1+.1*math.cos(2*a),1.1)),lea,o)
        mesh('pom',*tube([(0,-.2,-.06),(0,-.245,.03),(0,-.27,.12)],[.04,.03,.036],14,10),lea,o); sph((0,-.272,.13),.042,go,o)
        mesh('bar',*tube([(-.2,-.285,.095),(0,-.262,.085),(.2,-.285,.095)],.0165,12,16),w,o); [sph((x,-.286,.096),.024,go,o,seg=14) for x in(-.2,.2)]
        mesh('back',*tube([(-.17,.24,-.06),(-.12,.265,.06),(0,.275,.085),(.12,.265,.06),(.17,.24,-.06)],.026,12,20),lea,o)
        s.fuse=[V((.02,-.05,-H-.03)),V((.05,-.2,-H-.16)),V((.16,-.42,-H-.27)),V((.36,-.62,-H-.33)),V((.62,-.78,-H-.36))]
        s.rope=rope; s.fo=mesh('fuse',*tube(s.fuse,.013,10,40),rope,o)
    def burn(s,f):  # f: yanan oran (dış uçtan)
        P=spline(s.fuse,80); k=max(2,int(80*(1-f))); setmesh(s.fo.data,*tube(P[:k+1],.013,10)); return P[k]
class Sultan:
    """Yalnız arkadan görünür: kürklü kırmızı kaftan, büyük beyaz kavuk, sorguç"""
    def __init__(s,par,loc=(0,0,0),rot=0):
        o=s.o=empty('sultan',par,loc); o.rotation_euler.z=rot; k=mat('skaf','#8e1420',.55,var=.2,vs=4,bump=.3,bs=50,sheen=.5); g=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); f=mat('fur','#2b1a10',.9,var=.5,vs=25,bump=1,bs=60); t=mat('turb','#efe6d2',.8)
        mesh('sk',*lathe([(.5,0),(.47,.05),(.4,.5),(.33,.9),(.3,1.1),(.31,1.3),(.295,1.42),(.2,1.5),(.09,1.56)],72,lambda a,z:(1+(.055*max(0,1-z/1.1))*math.sin(13*a),.78+(.05*max(0,1-z/1.1))*math.sin(13*a))),k,o)
        # altın çatma motifler (çintemani: üçlü benek)
        rn=random.Random(2)
        for i in range(7):
            for j in range(10):
                z=.16+.18*i; r=float(np.interp(z,[0,.5,.9,1.1,1.42],[.5,.4,.33,.3,.295]))+.004; a=2*pi*(j+.5*(i%2))/10
                for q in range(3):
                    aa=a+.11*math.cos(q*2.094+.5)*.33/r; zz=z+.036*math.sin(q*2.094+.5); w=1+(.055*max(0,1-zz/1.1))*math.sin(13*aa); w2=.78+(.05*max(0,1-zz/1.1))*math.sin(13*aa)
                    sph((math.cos(aa)*r*w,math.sin(aa)*r*w2,zz),(.021,.021,.021),g,o,seg=10)
        mesh('fr',*tube([(-.17,-.2,1.36),(-.25,.02,1.45),(-.15,.2,1.44),(0,.235,1.42),(.15,.2,1.44),(.25,.02,1.45),(.17,-.2,1.36)],[.05,.075,.085,.09,.085,.075,.05],14,40),f,o)
        for sx in(-1,1): mesh('sl',*tube([(sx*.22,0,1.4),(sx*.34,.02,1.2),(sx*.38,-.03,.95),(sx*.33,-.14,.8)],[.11,.12,.125,.15],18,20,fold=.04),k,o); mesh('sf',*tube([(sx*.335,-.13,.81),(sx*.325,-.16,.775)],[.155,.155],18,2),f,o)
        sph((0,-.01,1.7),(.1,.115,.13),mats()['skin'],o); mesh('kv',*lathe([(.1,1.76),(.13,1.8),(.12,2.0),(.1,2.14),(.05,2.2),(.001,2.21)],36),mat('capm','#9c2018',.7),o)
        rn=random.Random(8)
        for i in range(15): fz=i/14; torus((0,0,1.765+.25*fz),.15+.05*math.sin(pi*(fz*.85+.15)),.033,t,o,(rn.uniform(-.2,.2),rn.uniform(-.2,.2),rn.uniform(0,6)),56,12)
        mesh('sg',*tube([(.09,-.2,2.0),(.1,-.22,2.2),(.13,-.2,2.38),(.19,-.15,2.5)],[.008,.03,.034,.004],10,20,flat=.3),mat('plume','#f4efe2',.8,bump=.6,bs=80),o); sph((.09,-.215,1.98),(.035,.02,.045),mat('ruby','#b00016',.1,coat=1),o)
def person(par,loc,rot,col,tcol,s=1,seed=0):
    r=random.Random(seed); o=empty('p',par,loc); o.rotation_euler.z=rot; o.scale=(s,)*3; k=mat('pk'+col,col,.8,var=.2,vs=4,bump=.2,bs=40)
    mesh('b',*lathe([(.33,0),(.28,.5),(.23,.95),(.24,1.25),(.22,1.38),(.09,1.48)],28,lambda a,z:(1+.05*max(0,1-z)*math.sin(9*a),.78+.05*max(0,1-z)*math.sin(9*a))),k,o)
    for sx in(-1,1): mesh('a',*tube([(sx*.18,0,1.33),(sx*.28,-.02,1.1),(sx*.24,-.17,.95)],[.08,.075,.07],10,10),k,o)
    sph((0,-.01,1.6),(.1,.115,.13),mats()['skin'],o,seg=16); tm=mat('pt'+tcol,tcol,.8)
    for i in range(5): torus((0,0,1.65+.035*i),.115+.018*math.sin(pi*i/4),.034,tm,o,(r.uniform(-.15,.15),r.uniform(-.15,.15),0),24,8)
    sph((0,0,1.78),(.08,.08,.085),mat('capm','#9c2018',.7),o,seg=14); return o
