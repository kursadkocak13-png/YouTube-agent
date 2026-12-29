# shots.py — "Esir kral" sahneleri (özgün 3B; kişiler temsilî)
from tk import *; from kshots import __dict__ as _k; from at import *; from actor import hand
from env import wall
RENK=[('#7a2a5a','#d9a441','#f1ead8'),('#27506b','#c0392b','#f4eedf'),('#2f6b3f','#e6c25a','#f1ead8'),('#8a3b1e','#27365f','#f4eedf'),('#5a4a8a','#d9a441','#f1ead8'),('#1f6b6b','#8e1a1c','#f4eedf')]
def saray(par,i,loc=(0,0,0),rot=0,ten='#c98f68',sac='#2a1d14'):
    k,s,t=RENK[i%6]; recol(kaf=k,sash=s,hair=sac,skin=ten,boot='#5a1c14',salvar='#d8c69c',turb=t,capm='#9c2018'); return stander(par,loc,rot,True)
def salon(root,y=1.75,z1=3.6):
    dark(sc_[0],(.03,.028,.035)); tiles(root,-3,3,y,0,z1); box((0,y-4,-.03),(8,14,.06),mat('hali','#6a1c22',.95,var=.35,vs=3,bump=.4,bs=30),root); al=mat('trimk','#d9a441',.34,.85,bump=.2,bs=60); box((0,y-.03,z1+.05),(8,.12,.14),al,root)
sc_=[None]
# ---- el hareketi: (bilek [yan,ön,yuk], parmak yönü, el sırtı, parmak bükümleri)
I_=(.02,1.25,1.3,1.3,1.0); V_=(.02,.04,1.3,1.3,1.0); A_=(.05,.05,.05,.05,.1); Y_=(1.3,1.35,1.3,1.2,1.0); O_=(.75,.7,.6,.5,.8); L_=(.02,1.25,1.3,1.3,.0)
P_=[((.16,-.34,.50),(-.2,-.2,1),(0,1,.1),A_),((.07,-.36,.40),(-1,-.15,.35),(0,-.8,.6),I_),((.22,-.33,.56),(-.1,-.3,1),(.2,1,.1),V_),((.10,-.30,.32),(-.8,-.5,.1),(0,-.2,1),O_),((.18,-.37,.44),(-.35,-.8,.5),(.2,.4,1),L_),((.12,-.33,.60),(-.45,.05,1),(.1,-1,.1),Y_)]
def poz(a,b,k):
    L=lambda u,v:tuple(lerp(x,y,k) for x,y in zip(u,v)); return tuple(L(a[i],b[i]) for i in range(4))
def koy(m,sx,p):
    W,d,u,c=p; m.arm(sx,(sx*W[0],W[1],W[2]),(sx*d[0],d[1],d[2]),(sx*u[0],u[1],u[2]),c,(sx*.9,.15,-.6))
BAG=((.055,-.265,.205),(-1,-.12,.05),(.1,-1,.2),(.45,.45,.45,.45,.4))   # eller önde bağlı
SUS=((.088,-.300,.578),(-.42,.42,1),(.35,-1,.15),I_)   # parmak dudakta
KALP=((.13,-.245,.42),(-1,.05,.18),(0,-1,.1),(.12,.12,.12,.12,.2))
YAN=((.30,-.10,-.02),(.1,-.25,-1),(1,0,.1),(.45,)*5)
def bagla(m): koy(m,1,BAG); koy(m,-1,(tuple([BAG[0][0],BAG[0][1]+.035,BAG[0][2]-.035]),*BAG[1:]))

_kf=__import__('importlib.util',fromlist=['x'])
def _kaftan():
    sp=_kf.spec_from_file_location('kaftan_shots','kaftan_shots.py'); m=_kf.module_from_spec(sp); eski=dict(_k); sp.loader.exec_module(m); _k.clear(); _k.update(eski); return m
KS=_kaftan(); yol,ordu,tug,adimla,asker=KS.yol,KS.ordu,KS.tug,KS.adimla,KS.asker
KIND=dict(kral=('#6a1a26','#d9a441','#3a2415','#e2b090'),elci=('#33463c','#7a5230','#6a4526','#d9a684'),ulak=('#3a332c','#6a4a2a','#241a12','#d2a07c'),muhafiz=('#4a4038','#3a2a20','#2a1d14','#cf9d7a'))
def sus(m,kind):
    """16. yy başı Avrupa kıyafeti: sarık gider; bere + tüy (kral), alçak geniş şapka (elçi, ulak), miğfer (muhafız)"""
    H=m.head.o; M=m.M; hm=M['hair']; r=random.Random(5)
    for o in list(H.children):
        if o.type=='MESH' and (o.name.startswith('cap') or (o.name.startswith('t') and o.data.materials and o.data.materials[0]==M['turb'])): o.hide_render=True
    sph((0,.030,.055),(.122,.110,.100),hm,H,seg=28)
    if kind!='muhafiz':
        sph((0,.052,-.030),(.110,.108,.150),hm,H,seg=28)
        for i in range(44): a=r.uniform(-.25,pi+.25); q=.116+.016*r.random(); z=.06-.235*r.random()**.8; sph((math.cos(a)*q,.022+.092*math.sin(a),z),(.032,.032,.040),hm,H,seg=10)
    al=mat('trimk','#d9a441',.34,.85,bump=.2,bs=60); tm=mat('tuy','#e8e2d4',.85,bump=.7,bs=70)
    if kind=='kral':
        k=mat('kadife','#15131a',.9,var=.15,vs=5,bump=.3,bs=60,sheen=.7); e=empty('bere',H,(0,.018,.088)); e.rotation_euler=(-.10,.20,0); mesh('br',*lathe([(.118,0),(.170,.006),(.208,.030),(.205,.052),(.165,.078),(.09,.092),(.001,.095)],56,lambda a,z:(1+.02*math.sin(7*a),1+.02*math.sin(7*a))),k,e); torus((0,0,.012),.122,.011,al,e,n=48,k=10); [sph((.150*math.cos(a),.150*math.sin(a)-.0,.076),(.014,.014,.008),al,e,seg=10) for a in (-2.3,-1.57,-.85)]
        mesh('ty',*tube([(.10,-.13,.075),(.19,-.05,.11),(.235,.09,.115),(.20,.23,.085),(.13,.30,.03)],[.010,.036,.044,.036,.004],20,24,flat=.4),tm,e)
        f=mat('kurkk','#7a5638',.9,var=.5,vs=25,bump=1,bs=60); mesh('kk',*tube([(-.055,-.185,.22),(-.110,-.175,.38),(-.165,-.085,.555),(-.13,.075,.615),(0,.125,.625),(.13,.075,.615),(.165,-.085,.555),(.110,-.175,.38),(.055,-.185,.22)],[.030,.042,.055,.058,.058,.058,.055,.042,.030],14,44),f,m.t); mesh('zn',*tube([(-.105,-.200,.47),(-.06,-.222,.385),(0,-.226,.35),(.06,-.222,.385),(.105,-.200,.47)],.009,8,24),al,m.t); sph((0,-.232,.335),(.026,.012,.030),al,m.t,seg=18)
    elif kind=='muhafiz':
        c=mat('celik','#b9b7b2',.25,.9); e=empty('mg',H,(0,.012,.052)); mesh('mg',*lathe([(.185,-.004),(.135,.012),(.132,.02),(.128,.07),(.100,.135),(.04,.175),(.001,.182)],48,lambda a,z:(1,1.18 if z<.01 else 1.0)),c,e); mesh('ib',*tube([(0,-.12,.09),(0,-.06,.18),(0,.03,.205),(0,.12,.13)],[.004,.02,.02,.004],8,18,flat=.35),c,e)
    else:
        k=mat('sapk'+kind,'#1d1a1c' if kind=='ulak' else '#3b2a1c',.85,var=.15,vs=5,bump=.3,bs=60,sheen=.4); mesh('sp',*lathe([(.120,0),(.121,.03),(.108,.095),(.07,.115),(.001,.12)],40),k,H).location=(0,.02,.085); br=mesh('kn',*lathe([(.105,0),(.17,-.004),(.215,.010),(.225,.016),(.215,.018),(.17,.006),(.105,.012)],56),k,H); br.location=(0,.02,.092); br.rotation_euler=(-.10,-.08,0); torus((0,.02,.108),.123,.010,mat('serit'+kind,'#7a1d1a' if kind=='elci' else '#4a3a2a',.7),H,n=48,k=10)
        if kind=='elci': mesh('ty',*tube([(-.12,.0,.12),(-.17,.09,.19),(-.15,.20,.21),(-.10,.29,.15)],[.008,.030,.032,.004],16,20,flat=.4),mat('tuyk','#a8321f',.85,bump=.7,bs=70),H)
        y=mat('keten','#e9e2d2',.8,bump=.4,bs=90); mesh('yk',*lathe([(.085,.640),(.12,.625),(.150,.598),(.146,.594),(.11,.612),(.08,.628)],40,lambda a,z:(1,.86)),y,m.t)
def _renk(kind): k,s,h,t=KIND[kind]; recol(kaf=k,sash=s,hair=h,skin=t,boot='#1c1512',salvar='#4a3a30',turb=h,capm=h)
def frenk(par,kind,loc=(0,0,0),rot=0): _renk(kind); b,m=stander(par,loc,rot,True); sus(m,kind); return b,m
def otur(h,kind=None,i=0):   # ata binen
    if kind: _renk(kind)
    else: k,s,t=RENK[i%6]; recol(kaf=k,sash=s,hair='#2a1d14',skin='#c98f68',boot='#5a1c14',salvar='#d8c69c',turb=t,capm='#9c2018')
    b=empty('bin',h.b,(0,.03,1.50)); m=Man(b,1.20); [m.leg(sx,(sx*.36,-.10,-.66),(sx*2.4,-2.2,.3),(sx*.12,-1,-.15)) for sx in(-1,1)]; kind and sus(m,kind); return b,m
def dizg(m,up=0,L=(-1,1)): [m.arm(sx,(sx*.075,-.36,.17+up),(-sx*.15,-1,-.12),(sx*.5,0,1),1.35,(sx*.8,.25,-.25)) for sx in L]
def mektup(par,s=1):
    e=empty('mk',par); e.scale=(s,)*3; p=mat('mkp','#ead9ae',.8,var=.08,vs=9); box((0,0,0),(.170,.012,.112),p,e,bev=.003); [box((sx*.043,-.0068,.020),(.098,.002,.004),mat('mkc','#b39a68',.9),e,(0,sx*.62,0)) for sx in(-1,1)]; sm=mat('muhurk','#b3121c',.28,coat=.7); mesh('mh',*lathe([(.026,0),(.027,.005),(.020,.009),(.017,.007),(.001,.007)],36,lambda a,z:(1+.05*math.sin(5*a),1+.05*math.sin(7*a))),sm,e).matrix_basis=Matrix.Translation((0,-.006,-.004))@Matrix.Rotation(pi/2,4,'X'); return e
def sis(col,H):   # bütün malzemelere uzaklık sisi
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        nt=m.node_tree; N=nt.nodes; L=nt.links; o=next((n for n in N if n.type=='OUTPUT_MATERIAL'),None)
        if not o or not o.inputs[0].links: continue
        s0=o.inputs[0].links[0].from_socket; cd=N.new('ShaderNodeCameraData'); d=N.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[1].default_value=H; L.new(cd.outputs['View Distance'],d.inputs[0]); p=N.new('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=2; L.new(d.outputs[0],p.inputs[0]); n=N.new('ShaderNodeMath'); n.operation='MULTIPLY'; n.inputs[1].default_value=-1; L.new(p.outputs[0],n.inputs[0]); ex=N.new('ShaderNodeMath'); ex.operation='EXPONENT'; L.new(n.outputs[0],ex.inputs[0]); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); ms=N.new('ShaderNodeMixShader'); L.new(ex.outputs[0],ms.inputs[0]); L.new(em.outputs[0],ms.inputs[1]); L.new(s0,ms.inputs[2]); L.new(ms.outputs[0],o.inputs[0])
def tas(): return mat('tasd','#7a6e60',.9,var=.45,vs=2.6,bump=.8,bs=10)
def tasduvar(root,x0,x1,y,z0,z1,t=.3,seed=1,dy=-1):   # kabartmalı taş örgü
    m=[mat('tb%d'%i,c,.92,var=.35,vs=5,bump=.7,bs=14) for i,c in enumerate(('#7c7062','#6b6156','#887a68'))]; box(((x0+x1)/2,y,(z0+z1)/2),(x1-x0,t,z1-z0),mat('harc','#3d3730',.95,bump=.5,bs=20),root); r=random.Random(seed); z=z0; j=0
    while z<z1-.02:
        h=min(.27,z1-z); x=x0-(.22 if j%2 else 0)
        while x<x1-.01:
            w=r.uniform(.40,.58); a,b=max(x0,x),min(x1,x+w); 
            if b-a>.05: box(((a+b)/2,y+dy*(t/2+.012*r.random()),z+h/2),(b-a-.018,.05,h-.018),r.choice(m),root,bev=.012)
            x+=w
        z+=h; j+=1
def demir(): return mat('demirp','#3a3836',.45,.8,var=.3,vs=20,bump=.3,bs=60)
# 0 kanca: hücrede kral mühürlü mektubu ulağa verir; nöbetçi geçerken ikisi de donar
def s0(sc,cam,D):
    dark(sc,(.012,.016,.032)); root=empty('r'); tasduvar(root,-3,-.62,1.7,0,3.2,seed=1); tasduvar(root,.62,3,1.7,0,3.2,seed=2); tasduvar(root,-.62,.62,1.7,2.35,3.2,seed=3); tasduvar(root,-3,3,3.6,0,3.2,seed=4); box((0,0,-.03),(8,9,.06),mat('taszem','#4a4238',.9,var=.4,vs=3,bump=.7,bs=9),root); d=demir(); [cyl((x,1.62,0),.022,2.36,d,root,n=12) for x in(-.5,-.3,-.1,.1,.3,.5)]; [box((0,1.62,z),(1.2,.05,.05),d,root) for z in(.55,1.15,1.95)]
    b,m=frenk(root,'kral',(-.40,0,0),.62); c,n=frenk(root,'ulak',(.44,.02,0),-.66); g,q=frenk(root,'muhafiz',(-2,2.6,0),pi/2); cyl((0,.62,0),.24,.80,mat('fici','#5a3a20',.7,var=.4,vs=6,bump=.4,bs=20),root,n=26); an=candle(root,(0,.62,.80),16); mk=mektup(root,1.15); ft=light('POINT',(0,2.4,1.9),0,'#ff9a45',.15,root); mzr=cyl((0,0,0),.016,2.3,mat('wood2','#7a4d27',.55),root,n=8); mu=mesh('uc',*lathe([(.012,0),(.040,.07),(.001,.30)],8),mat('celik','#b9b7b2',.25,.9),mzr); mu.location=(0,0,2.28)
    lamp(105,root,(-1.2,-2.5,2.9),1.3,'#ffdcb4',to=(0,0,1.35)); lamp(60,root,(1.9,-1.4,3.0),1.0,'#7fa4ff',to=(.2,0,1.3)); A=D*.10; B=D*.235; C=D*.40; E=D*.44; F=D*.80
    def up(t):
        an(t); a1=fr(t,-.15,A+.1); tk_=fr(t,B-.18,B); hd=fr(t,B+.08,C); dn=fr(t,E,E+.25)*(1-fr(t,F,F+.3)); P0=V((-.23,-.27,1.30)); P1=V((.015,-.36,1.42)); P2=V((.24,-.235,1.27)); p=P0.lerp(P1,a1).lerp(P2,hd)+V((0,0,.05*math.sin(pi*hd))); mk.location=p; mk.rotation_euler=(.12*math.sin(t*8)*(1-hd),.35*(1-a1)-.12*hd-.10*a1,-.10+.35*(1-a1)-.55*hd)
        arm2(b,m,1,p.lerp(V((-.16,-.30,1.16)),fr(t,B+.05,B+.4))+V((-.125,.03,-.045)),(.9,-.1,.35),(-.2,.1,1),.35,(.6,.2,-.6)); x=fr(t,E,E+.25); koy(m,-1,poz(YAN,SUS,x*(1-fr(t,F,F+.3))))
        k2=V((.30,-.24,1.18)).lerp(P1+V((.120,.03,-.045)),fr(t,A,B)).lerp(P2+V((.105,-.02,-.03)),hd); arm2(c,n,-1,k2,(-.9,-.1,.35),(.2,.1,1),.35,(-.6,.2,-.6)); arm2(c,n,1,V((.62,-.05,.82)).lerp(V((.40,-.27,1.36)),fr(t,C-.15,C+.15)),mixv((.1,-.3,-1),(-1,-.1,-.1),fr(t,C-.15,C+.15)),mixv((1,0,.1),(.1,-1,.3),fr(t,C-.15,C+.15)),.3,(.9,.2,-.5))
        # baş/yüz: önce mektuba, sonra kapıya
        sn=.10*math.sin(t*6)*(1-dn); m.head.o.rotation_euler=(.10*(1-dn),0,.20*(1-dn)+1.02*dn*.55+sn*.3); m.head.look(.16+.10*dn,.12*(1-dn)); m.head.face(.4+.7*dn,.2*(1-dn),.14*(1-dn)*(.5+.5*math.sin(t*15))); m.head.blink(.12+.8*bump_(t,D*.30,.07),.75*dn)
        n.head.o.rotation_euler=(.08*(1-dn),0,-.18*(1-dn)-.60*dn); n.head.look(-.14-.08*dn,.12*(1-dn)); n.head.face(.3+.8*dn,.1,.04+.10*dn); n.head.blink(.12+.8*bump_(t,D*.36,.07),.8*dn)
        X=lerp(-2.0,2.1,(t-D*.34)/(D*.52)); w=t*1.7; g.location=(X,2.62,.86+.02*abs(math.sin(2*pi*w))); g.rotation_euler.z=pi/2; q.arm(-1,(-.24,-.30,.30),(-.2,-1,.1),(-1,0,.1),1.2,(-.8,.2,-.5)); q.arm(1,(.28,.06*math.sin(2*pi*w),-.02),(0,-.2,-1),(1,0,0),.4); q.head.o.rotation_euler=(0,0,-.55*math.sin(min(1,max(0,(X+1)/2))*pi)); q.head.look(-.2,0); q.head.face(-.2,.6,0); mzr.location=(X+.30,2.38,.05); ft.location=(X+.35,2.35,1.75); ft.data.energy=55*(1+.2*MN.noise(V((t*7,0,1))))*fr(t,D*.30,D*.42)*(1-fr(t,D*.84,D*.92))
        u=t/D; e=1-(1-u)**2.6; cam.location=mixv((.10,-3.25,1.92),(.0,-2.22,1.57),e); aim(cam,mixv((0,.2,1.28),(0,.2,1.45),e)); cam.data.lens=26
    return up
# 1 heyet sisli ormanda kaybolur; bir at binicisiz döner
def s1(sc,cam,D):
    col=(.105,.140,.185); dark(sc,col); root=empty('r'); yol(root,((.3,2.0,.4),(-.8,5.5,.6)),seed=4,x=(-7,7),y=(-6,22)); r=random.Random(6)
    for i in range(46): sx=(-1,1)[i%2]; x=sx*r.uniform(1.75,6.5); y=-1.6+.5*i+r.uniform(-.3,.3); h=r.uniform(6,9); cyl((x,y,-.2),r.uniform(.11,.20),h,bark(),root,r2=.07,n=10); cypress(root,(x,y,r.uniform(1.5,2.6)),h*.95,i)
    A=[]
    for i,(x,y,cl) in enumerate(((-.50,-.6,'#5a3018'),(.48,.9,'#3a2a20'))): h=Horse(root,(x,y,0),pi,col=cl,cloth='#27406a'); A.append((h,*otur(h,('elci','ulak')[i]),y,i))
    z=Horse(root,(.05,14,0),0,col='#8a5a34',cloth='#7d1622',sock=True); lamp(420,root,(-3.0,-5.5,5.5),2.2,'#a9c2ff',to=(0,1.5,1.2)); lamp(130,root,(2.8,-4.0,3.2),1.5,'#ffd9a8',to=(0,1,1.4)); sis(col,9.6); HK=[o for o in root.children_recursive if o.name.startswith('uz')]
    def up(t):
        for h,b,m,y,i in A: h.o.location.y=y+4.4*t+.5*t*t; h.walk(t,1.75,.40,i*.37,ear=.2); dizg(m,.012*math.sin(t*14+i)); b.rotation_euler.x=.10+.04*math.sin(t*11+i); m.head.o.rotation_euler=(.05,0,.5*math.sin(t*3+i*2)); h.o.hide_render=False
        T=D*.40; s=max(0,t-T); z.o.location=(.02+.10*math.sin(s*2),9.4-4.6*s-.35*s*s,0); z.walk(t,1.75,.40,.2,nod=.10*math.sin(t*8),yaw=.28*math.sin(t*5),ear=.8); [setattr(o,'hide_render',t<T) for o in z.o.children_recursive]
        e=ease(t/D); cam.location=mixv((.16,-4.4,1.85),(.10,-3.55,1.60),e); aim(cam,mixv((0,3,1.45),(.02,2.6,1.30),e)); cam.data.lens=26
    return up
# 2 ikinci elçi İstanbul'a varır
def s2(sc,cam,D):
    sunset(sc,1.05,3.2,1.9); root=empty('r'); garden(root,False); wall(root,-46,46,40,5.0,2,(-18,-6.0,6.0,18)); mosque(root,(-10,78,-1),.85,4); mosque(root,(20,120,-2),1.0,2); [cypress(root,(x,46,0),h,i) for i,(x,h) in enumerate(((-15,10),(-12,12),(5,11),(9,9),(15,12)))]; h=Horse(root,(.30,0,0),pi-.30,col='#6a4022',cloth='#27406a'); b,m=otur(h,'elci'); mk=mektup(root,1.25); lamp(190,root,(-2.4,-4.6,4.0),1.8,'#fff0dc',to=(.2,0,1.9)); 
    def up(t):
        h.o.location.y=-.45+.62*t; h.walk(t,.85,.20,ear=.1); dizg(m,0,(1,)); q=fr(t,D*.12,D*.36); W=V((-.20,-.12,.18)).lerp(V((-.36,.02,1.00)),q); w=.05*math.sin(t*7)*q; m.arm(-1,W+V((w,0,0)),mixv((0,-1,-.1),(-.12,-.05,1),q),(0,1,.2) if q>.5 else (-.5,0,1),(.9,.9,.9,.9,.5),(-.9,.2,-.1)); m.head.o.rotation_euler=(-.05,0,1.05*fr(t,D*.25,D*.6)); m.head.look(.25,0); m.head.face(.6,0,.35*q); m.head.blink(.2+.7*bump_(t,D*.7,.08))
        bpy.context.view_layer.update(); p=m.t.matrix_world@(W+V((w-.015,-.01,.135))); mk.location=p; mk.rotation_euler=(.05,.10*math.sin(t*7),-.18); e=ease(t/D); cam.location=mixv((-.60,-4.3,2.05),(-.30,-3.45,2.15),e); aim(cam,mixv((.45,4,2.20),(.95,4,2.45),e)); cam.data.lens=25
    return up
# 3 kral parmaklığın ardında
def s3(sc,cam,D):
    dark(sc,(.012,.018,.04)); root=empty('r'); y=-.30; W_=.47; tasduvar(root,-2,-W_,y,0,3.2,.26,1); tasduvar(root,W_,2,y,0,3.2,.26,2); tasduvar(root,-W_,W_,y,0,1.12,.26,3); tasduvar(root,-W_,W_,y,2.02,3.2,.26,4); d=demir(); X=(-.33,-.165,.165,.33); [cyl((x,y,1.08),.0165,.98,d,root,n=14) for x in X]; [box((0,y+.012,z),(.98,.030,.030),d,root) for z in(1.24,1.92)]; box((0,y-.17,1.10),(1.12,.30,.07),tas(),root,bev=.015)
    b,m=frenk(root,'kral',(0,.08,0),0); tasduvar(root,-3,3,2.6,0,3.2,seed=7); an=candle(root,(.62,1.3,1.35),12); lamp(62,root,(-1.1,-2.5,2.5),.9,'#9db8ff',to=(0,0,1.55)); lamp(46,root,(1.2,-2.1,1.9),.7,'#ffc78e',to=(0,0,1.55)); lamp(24,root,(-.8,1.4,2.4),.6,'#ffb469',to=(0,0,1.5))
    def up(t):
        an(t); s=.010*math.sin(t*9)*fr(t,.5,1); q=fr(t,-.1,.35)
        for sx in(-1,1): arm2(b,m,sx,V((sx*.375+s,y+.055,1.36)).lerp(V((sx*.30,-.02,1.15)),1-q),(-sx*.80,-.62,.18),(sx*.45,-.75,.35),(1.05,1.05,1.05,1.05,.75),(sx*.9,.3,-.8))
        b.location=(s*.6,.08-.05*q,.86); m.head.o.rotation_euler=(-.05+.05*math.sin(t*2.2),.06*math.sin(t*2.6),.24*math.sin(t*1.9-.4)); m.head.look(.14*math.sin(t*1.9),-.08); m.head.face(1.0,.0,.16+.24*max(0,math.sin(t*12))*(t<D*.8)); m.head.blink(.10+.8*bump_(t,D*.62,.09),.35); e=ease(t/D); cam.location=mixv((.30,-2.15,1.62),(.10,-1.62,1.63),e); aim(cam,mixv((0,0,1.56),(0,0,1.60),e)); cam.data.lens=28
    return up
# 4 Kanuni (arkadan) söyler, kâtip yazar
def s4(sc,cam,D):
    sc_[0]=sc; root=empty('r'); salon(root); desk(root); su=Sultan(root,(-.44,-1.02,0),pi-.30); duzelt(su); b,m=saray(root,2,(.20,.42,0),-.12,ten='#d6a27c',sac='#4a2f1c'); c=saray(root,1,(1.0,1.0,0),-.45,ten='#b57c56'); an=candle(root,(.66,-.10,.90),8); hokka(root,(.52,-.32,.90)); F,S_=paper(root,(.16,-.27),0,.44,.36,5); q=empty('kq',root); mesh('kq',*tube([(0,0,0),(.03,.02,.10),(.075,.055,.22),(.10,.075,.27)],[.003,.008,.009,.008],10,14),mat('kamis','#a87436',.4,var=.3,vs=30),q); lamp(125,root,(-1.2,-2.9,3.1),1.4,'#ffe2c0',to=(.1,.2,1.3)); lamp(55,root,(1.8,-1.6,2.3),.9,'#ffcf9c',to=(.3,.4,1.3)); N=len(S_)
    def up(t):
        an(t); u=(.30+.55*t/D); ln=min(N-1,int(u*N)); f=(u*N)%1; p=F(.17-.34*f,.108-.054*ln,0); tip=V((p.x+.004*math.sin(t*34),p.y+.004*math.cos(t*29),.912)); q.location=tip; q.rotation_euler=(0,.08*math.sin(t*17),0)
        for i,g in enumerate(S_): [setattr(o,'hide_render',(i>ln) or (i==ln and x<.17-.34*f)) for o,x in g]
        arm2(b,m,-1,tip+V((-.03,.13,.075)),(.10,-.85,-.50),(-.25,-.25,1),(.75,.75,.8,.85,.6),(-.9,.2,-.4)); arm2(b,m,1,V((.42,-.12,.945)),(-.5,-1,-.12),(0,0,1),.12,(.9,.2,-.3)); k=fr(t,D*.05,D*.3)*(1-fr(t,D*.5,D*.75)); m.t.rotation_euler=(.18,0,0); m.head.o.rotation_euler=(.22-.24*k,0,-.40*k); m.head.look(-.2*k,.18*(1-k)); m.head.face(.4+.5*k,.1,.02); m.head.blink(.2*(1-k)+.8*bump_(t,D*.45,.08),.2*k); bagla(c[1]); c[1].head.o.rotation_euler=(.06,0,-.2); c[1].head.look(-.2,.0); c[1].head.blink(.15+.8*bump_(t,D*.7,.08)); su.o.rotation_euler=(0,0,pi-.30+.07*math.sin(t*2.4)); e=ease(t/D); cam.location=mixv((.30,-3.45,1.98),(.24,-3.05,1.88),e); aim(cam,mixv((-.06,.3,1.30),(-.03,.3,1.30),e)); cam.data.lens=27
    return up
def kilic(par):   # eğri kılıç; kabza orijinde, namlu +Z
    e=empty('kl',par); st=mat('namlu','#cfd2d4',.12,1.0); g=mat('trimk','#d9a441',.34,.85,bump=.2,bs=60); mesh('nm',*tube([(0,0,.05),(0,.004,.25),(0,.035,.48),(0,.10,.68),(0,.165,.80)],[.021,.021,.023,.026,.002],12,30,flat=.16,up=(1,0,0)),st,e); box((0,0,.045),(.024,.16,.022),g,e,bev=.008); [sph((0,sx*.082,.045),.014,g,e,seg=12) for sx in(-1,1)]; mesh('kb',*tube([(0,0,-.075),(0,.004,-.02),(0,0,.04)],[.020,.017,.017],12,10),mat('kabza','#2a1712',.4,coat=.4),e); mesh('kt',*tube([(0,0,-.07),(0,-.018,-.10),(0,-.045,-.105)],[.021,.022,.012],10,8),g,e); return e
# 5 gece gündüz: eyerli at, kuşanılmış kılıç
def s5(sc,cam,D):
    dark(sc,(.02,.03,.08)); root=empty('r'); HAZE.update(col=(.30,.26,.24),H=900.0); garden(root); bg=sc.world.node_tree.nodes['Background']; h=Horse(root,(.62,.55,0),-.62,col='#6b3a1c',cloth='#7d1622',sock=True); b,m=saray(root,1,(-.40,-.15,0),.22); kl=kilic(root); g=mat('trimk','#d9a441',.34,.85,bump=.2,bs=60); kn=empty('kin',m.t,(.19,-.13,.10)); mesh('kn',*tube([(0,0,0),(.05,.10,-.22),(.075,.24,-.46),(.08,.36,-.62)],[.030,.030,.030,.022],12,24,flat=.45),mat('kinm','#3a0f12',.45,coat=.4,bump=.3,bs=50),kn); [mesh('kh',*tube([P,P+Q],.034,12,4,flat=.55),g,kn) for P,Q in((V((0,0,0)),V((.012,.022,-.05))),(V((.055,.13,-.27)),V((.006,.02,-.04))),(V((.078,.32,-.56)),V((.004,.04,-.06))))]
    sn=light('SUN',(0,0,0),0,'#ffd9a0',.03); sn.rotation_euler=(.85,0,-.65); mn=light('SUN',(0,0,0),1.6,'#86a6ff',.05); mn.rotation_euler=(.8,0,.7); L1=lamp(120,root,(-1.9,-3.6,3.0),1.5,'#ffe2c0',to=(0,0,1.3)); L2=lamp(70,root,(2.2,-3.2,2.4),1.0,'#ffcf9c',to=(.4,.2,1.3)); K0=V((.02,.03,.08)); K1=V((.40,.56,.74)); T1=D*.53
    def up(t):
        dg=ease((t-.22)/1.0); bg.inputs[0].default_value=(*K0.lerp(K1,dg),1); sn.data.energy=3.2*dg; mn.data.energy=1.6*(1-dg); L1.data.energy=55+65*dg; L2.data.energy=30+40*dg; h.walk(.1,.2,.03,nod=.10*math.sin(t*3.0)+.04,yaw=.10*math.sin(t*1.7),ear=.4*max(0,math.sin(t*4))); h.tl.rotation_euler=(.05,0,.30*math.sin(t*3.4))
        k=fr(t,T1,T1+.42); H0=V((.19,-.13,.10))+V((-.01,-.03,.03)); H1=V((-.30,-.34,.60)); W=H0.lerp(H1,k)+V((0,-.14,0))*math.sin(pi*k); gr=fr(t,T1-.35,T1-.1); hw=YAN[0]; hx=V((-YAN[0][0],YAN[0][1],YAN[0][2])).lerp(W,gr); d=V((.22,.42,-.88)).normalized().lerp(V((.10,.10,1)),k)+V((-.9,-.5,0))*math.sin(pi*k)*.8; d.normalize()
        m.arm(-1,hx+V((-.045,-.02,-.02))*gr,mixv((-.1,-.25,-1),(.95,-.15,.12),gr) if k<.02 else mixv((.95,-.15,.12),(.80,-.55,.10),k),mixv((-1,0,.1),(-.1,-1,.1),gr),(1.2,1.2,1.2,1.2,.9) if gr>.6 else .45,(-.9,.2,-.5)); m.arm(1,V((.30,-.24,.30)) if gr>.5 else V((.34,-.20,.36)),(.2,-.8,.4),(.5,.2,1),.3,(.9,.3,-.4)); bpy.context.view_layer.update(); kl.rotation_mode='QUATERNION'; MW=m.t.matrix_world; kl.location=MW@W; kl.rotation_quaternion=MW.to_quaternion()@d.to_track_quat('Z','Y')
        m.head.o.rotation_euler=(.03-.06*k,0,.42*(1-gr)+.02-.18*k); m.head.look(.22*(1-gr)-.1*k,-.06*k); m.head.face(.4*(1-k)-.1,.75*k,.0); m.head.blink(.12+.8*bump_(t,D*.30,.08),.15*k); e=ease(t/D); cam.location=mixv((.30,-4.15,1.66),(-.12,-3.60,1.58),e); aim(cam,mixv((.16,.2,1.30),(-.10,.1,1.42),e)); cam.data.lens=27
    return up
# 6 ordu yürür
def s6(sc,cam,D):
    sunset(sc,1.05,3.2,1.6); root=empty('r'); yol(root,((.9,-2.6,.5),(-1.1,1.0,.6)),seed=5,y=(-8,22)); g=empty('g',root); A=[]
    for i,(x,y,cl) in enumerate(((-.78,.0,'#2e211a'),(.78,.45,'#8a5a34'))): h=Horse(g,(x,y,0),0,col=cl,cloth=('#7d1622','#0f3d4a')[i],sock=i==1); A.append((h,*otur(h,None,(0,2)[i]),i))
    L=ordu(g,2.6,44,0,3,(.35,3.9)); [tug(g,(x,y,0)) for x,y in((-1.75,1.3),(1.75,1.6),(0,1.9))]; bz=[]
    for j,(x,y,c) in enumerate(((-2.5,2.6,'#b3202a'),(2.5,3.0,'#1f6b4a'),(.75,4.2,'#d9a441'))): cyl((x,y,0),.022,3.6,mat('wood2','#7a4d27',.55),g,n=8); n=14; o=mesh('byr',[(x+.02+.07*i,y,2.45+1.0*k) for k in(0,1) for i in range(n)],[(i,i+1,n+i+1,n+i) for i in range(n-1)],mat('byr%d'%j,c,.8,var=.15,sheen=.4),g); bz.append((o,x,y,j,n))
    lamp(230,root,(-2.4,-6.5,3.6),2,'#fff0dc',to=(0,0,1.8))
    def up(t):
        g.location.y=.6-.95*t; adimla(L,t,1.5)
        for h,b,m,i in A: h.walk(t,1.15,.27,i*.4); dizg(m,.01*math.sin(t*12+i)); m.head.o.rotation_euler=(.02,0,.12*math.sin(t*2+i*2)); m.head.look(0,.02); m.head.face(-.1,.6,0); m.head.blink(.15+.8*bump_((t+i*.7)%2,1.1,.08))
        for o,x,y,j,n in bz: [setattr(v,'co',(x+.02+.07*(q%n)*.97,y+.09*(q%n)/n*2*math.sin((q%n)*.55-t*9+j),2.45+1.0*(q//n)-.10*((q%n)/n)**2+.03*math.sin((q%n)*.5-t*8+j))) for q,v in enumerate(o.data.vertices)]; o.data.update()
        e=ease(t/D); cam.location=mixv((.35,-5.7,1.15),(-.10,-6.5,1.70),e); aim(cam,mixv((0,.6,1.85),(0,0,1.95),e)); cam.data.lens=25
    return up
# 7 kral çoktan serbest: güneşte atını sürer
def s7(sc,cam,D):
    HAZE.update(col=(.42,.52,.62),H=900.0); dark(sc,(.42,.60,.86)); root=empty('r'); garden(root,False); r=random.Random(8); bl=mat('bulut','#f2f4f6',1,emit='#dfe8f2',es=.5)
    for i in range(12): x=r.uniform(-60,60); z=r.uniform(26,60); [sph((x+q*4+r.uniform(-1,1),120,z+r.uniform(-1,1)),(r.uniform(4,6.5),3,r.uniform(1.8,3)),bl,root,seg=14) for q in range(4)]
    sn=light('SUN',(0,0,0),3.6,'#fff0d4',.03); sn.rotation_euler=(.85,0,-.6); fl=light('SUN',(0,0,0),1.2,'#cfe0ff',.8); fl.rotation_euler=(1.1,0,.7); h=Horse(root,(0,0,0),.10,col='#c9c0b2',mane='#8a8278',cloth='#27406a'); b,m=otur(h,'kral')
    def up(t):
        u=t/D; h.o.location=(-.25+.35*u,7.6-6.9*ease(u*.92)/ease(.92),.05*abs(math.sin(t*9.4))); h.walk(t,1.65,.38,ear=.1,nod=.06*math.sin(t*10)); dizg(m,.012*math.sin(t*14),(1,)); q=fr(t,D*.12,D*.26); w=math.sin(t*9); m.arm(-1,V((-.16,-.30,.16)).lerp(V((-.40+.07*w,-.06,1.02)),q),mixv((0,-1,-.1),(-.15+.3*w,-.1,1),q),mixv((-.5,0,1),(0,1,.1),q),lerp(1.2,.06,q),(-.9,.2,-.2)); b.rotation_euler.x=.05+.05*math.sin(t*10); m.head.o.rotation_euler=(-.08+.03*math.sin(t*10),0,-.10+.12*math.sin(t*2.2)); m.head.look(-.05,-.03); m.head.face(.9,0,.45+.35*math.sin(t*7)); m.head.blink(.18+.6*bump_(t,D*.55,.10)); p=h.o.location; e=ease(u); cam.location=mixv((1.05,-4.0,1.45),(1.42,-2.75,2.35),e); aim(cam,mixv((p.x,3.0,1.75),V((p.x+.02,p.y,2.10)),e)); cam.data.lens=lerp(27,28,e)
    return up
# 8 son soru: mühürlü mektup ve satranç; kaftanlı el atı sürer, karşı şah devrilir
def tasi(par,p,h,r,m,bas='top'):
    e=empty('sx',par,p); mesh('sx',*lathe([(r,0),(r*1.02,h*.06),(r*.78,h*.12),(r*.50,h*.22),(r*.38,h*.50),(r*.52,h*.62),(r*.60,h*.68),(r*.34,h*.72)]+([(r*.50,h*.82),(r*.36,h*.95),(.0005,h)] if bas=='top' else [(r*.62,h*.92),(r*.66,h*.97),(r*.30,h*.965),(.0005,h*1.04)]),32),m,e); return e
def attasi(par,p,h,r,m):
    e=empty('sx',par,p); mesh('sx',*lathe([(r,0),(r*1.02,h*.06),(r*.80,h*.13),(r*.62,h*.22),(r*.5,h*.27),(.0005,h*.28)],32),m,e); bake(sculpt([((0,.006,h*.36),(r*.55,r*.62,h*.17)),((0,.002,h*.55),(r*.44,r*.60,h*.18)),((0,-.004,h*.74),(r*.38,r*.56,h*.15)),((0,-r*.55,h*.76),(r*.30,r*.50,h*.095),(.45,0,0)),((0,-r*.95,h*.68),(r*.25,r*.32,h*.075),(.6,0,0)),((-r*.20,r*.12,h*.92),(r*.10,r*.13,h*.085)),((r*.20,r*.12,h*.92),(r*.10,r*.13,h*.085)),((0,r*.52,h*.62),(r*.13,r*.20,h*.25))],m,e,.0035,3,'at_')); return e
def s8(sc,cam,D):
    dark(sc,(.02,.022,.035)); root=empty('r'); d=empty('d',root); desk(d); tiles(root,-2.4,2.4,1.75,.3,3.3); K=.088; C0=V((.10,-.42,.915)); ko=mat('tahtak','#2e160c',.35,var=.25,vs=9,coat=.5); ac=mat('tahtaa','#d8b277',.35,var=.2,vs=9,coat=.5); box((C0.x,C0.y,.908),(K*8.7,K*8.7,.030),mat('desk2','#6a3a1c',.4,var=.4,vs=5,coat=.4),root,bev=.006); [box((C0.x+(i-3.5)*K,C0.y+(j-3.5)*K,.9245),(K,K,.006),(ko,ac)[(i+j)%2],root) for i in range(8) for j in range(8)]; S=lambda i,j:V((C0.x+(i-3.5)*K,C0.y+(j-3.5)*K,.9275)); fd=mat('fildisi','#efe4cc',.25,coat=.6,sub=.1); kz=mat('kizilt','#8e1622',.22,coat=.7)
    [tasi(root,S(i,6 if i not in(3,4) else 5),.095,.028,fd) for i in(0,1,3,5,6,7)]; tasi(root,S(5,7),.135,.032,fd); tasi(root,S(1,7),.12,.032,fd); [tasi(root,S(i,1),.095,.028,kz) for i in(0,2,5,6)]; tasi(root,S(3,2),.095,.028,kz); tasi(root,S(1,0),.12,.032,kz); tasi(root,S(5,0),.150,.034,kz,'sah'); sah=tasi(root,S(4,7),.160,.036,fd,'sah'); at_=attasi(root,(0,0,0),.150,.038,kz); mk=mektup(root,1.5); mk.location=(-.42,-.36,.925); mk.rotation_euler=(-pi/2,0,.32); an=candle(root,(-.42,.02,.90),15); an2=candle(root,(.80,.02,.90),9); k=empty('kal',root); kc=mat('skaf','#8e1420',.55,var=.2,vs=4,bump=.3,bs=50,sheen=.5); mats(); EL(k,kc); lamp(48,root,(1.6,-1.7,3.1),1.0,'#ffc48c',to=(0,-.2,1)); lamp(26,root,(-1.6,-1.6,2.6),.9,'#a9c0ff',to=(-.2,-.3,1)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=4.0; A=S(6,2); B=S(5,5); T1=D*.14; T2=D*.44; T3=D*.52
    def up(t):
        an(t); an2(t+3); q=fr(t,T1,T2); p=A.lerp(B,q)+V((0,0,.13))*math.sin(pi*q)**.8; at_.location=p; at_.rotation_euler=(.10*math.sin(pi*q),0,.25+pi); r_=fr(t,T2+.12,T2+.75); k.location=p.lerp(p+V((.16,-.20,.16)),r_)+V((.0,-.006,.150)); k.rotation_euler=(.04*math.sin(t*3),0,.0)
        x=max(0,t-T3); f=min(1,(x/.42)**2); wb=.10*math.sin(max(0,x-.42)*22)*math.exp(-max(0,x-.42)*7)*(x>.42); th=(pi/2-.10)*f-abs(wb); sah.rotation_euler=(-th*.55,-th,0) if 0 else (0,-th,0); sah.location=S(4,7)+V((-.036*math.sin(min(th,pi/2))*.2,0,.034*math.sin(th))); e=ease(t/D); cam.location=mixv((-.04,-2.02,2.05),(.02,-1.66,1.78),e); aim(cam,mixv((.0,-.34,.93),(.0,-.30,.95),e)); cam.data.lens=lerp(24,24.5,e); cam.data.dof.focus_distance=(cam.location-V((.10,-.25,1.0))).length
    return up
ALL={f's{i}':globals()[f's{i}'] for i in range(9)}; ALL={k:gizli_isik(f) for k,f in ALL.items()}; _k['ALL']=ALL
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
