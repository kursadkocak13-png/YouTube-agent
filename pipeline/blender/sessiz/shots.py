# shots.py — "Sessiz saray" sahneleri (özgün 3B; kişiler temsilî, el hareketleri gerçek işaret değildir)
from tk import *; from kshots import __dict__ as _k; from at import stander,duzelt; from actor import hand
RENK=[('#7a2a5a','#d9a441','#f1ead8'),('#27506b','#c0392b','#f4eedf'),('#2f6b3f','#e6c25a','#f1ead8'),('#8a3b1e','#27365f','#f4eedf'),('#5a4a8a','#d9a441','#f1ead8'),('#1f6b6b','#8e1a1c','#f4eedf')]
def saray(par,i,loc=(0,0,0),rot=0,ten='#c98f68',sac='#2a1d14'):
    k,s,t=RENK[i%6]; recol(kaf=k,sash=s,hair=sac,skin=ten,boot='#5a1c14',salvar='#d8c69c',turb=t,capm='#9c2018'); return stander(par,loc,rot,True)
def ingiliz(par,loc=(0,0,0),rot=0):
    """17. yüzyıl İngiliz elçisi: geniş kenarlı tüylü şapka, dantel yaka, uzun saç"""
    recol(kaf='#4a2f2a',sash='#8a6a3a',hair='#7a4a22',skin='#e0aa86',boot='#2a1a12',salvar='#5a3a30',turb='#7a4a22',capm='#7a4a22'); b,m=stander(par,loc,rot,True); H=m.head.o; M=m.M
    for o in list(H.children):
        if o.type=='MESH' and (o.name.startswith('cap') or (o.name.startswith('t') and o.data.materials and o.data.materials[0]==M['turb'])): o.hide_render=True
    r=random.Random(5); hm=M['hair']; sph((0,.030,.060),(.122,.110,.105),hm,H,seg=28)
    for i in range(46): a=r.uniform(-.25,pi+.25); q=.118+.02*r.random(); z=.06-.30*r.random()**.8; sph((math.cos(a)*q,.022+.092*math.sin(a),z),(.034,.034,.042),hm,H,seg=10)
    k=mat('sapka','#1d1a1c',.85,var=.15,vs=5,bump=.3,bs=60,sheen=.4); mesh('sp',*lathe([(.118,.0),(.120,.03),(.112,.15),(.098,.185),(.001,.19)],40),k,H).location=(0,.02,.085); br=mesh('kn',*lathe([(.105,.0),(.17,-.004),(.225,.012),(.235,.018),(.225,.020),(.17,.006),(.105,.012)],56,lambda a,z:(1,1.0)),k,H); br.location=(0,.02,.095); br.rotation_euler=(-.08,.10,0); torus((0,.02,.112),.121,.010,mat('trimk','#d9a441',.34,.85,bump=.2,bs=60),H,n=48,k=10)
    mesh('ty',*tube([(.10,-.04,.14),(.16,.02,.22),(.17,.12,.26),(.13,.24,.22),(.09,.30,.15)],[.010,.034,.042,.034,.004],20,24,flat=.4),mat('tuy','#d8d2c4',.85,bump=.7,bs=70),H)
    y=mat('dantel','#f4f0e6',.8,bump=.4,bs=90); mesh('yk',*lathe([(.085,.635),(.13,.620),(.205,.570),(.245,.515),(.238,.512),(.195,.562),(.12,.608),(.08,.622)],48,lambda a,z:(1+.02*math.sin(18*a)*(z<.58),.86+.02*math.sin(18*a)*(z<.58))),y,m.t); return b,m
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
def konus(m,t,seq,seq2,hz=2.6,ph=0,amp=1):
    """iki el, sırayla pozdan poza (çabuk geçiş, kısa duruş)"""
    x=t*hz+ph; i=int(math.floor(x)); k=ease(min(1,(x-i)/.55))
    for sx,S,o in((1,seq,0),(-1,seq2,1)):
        a,b=P_[S[(i+o)%len(S)]],P_[S[(i+o+1)%len(S)]]; p=poz(a,b,k); w=.012*math.sin(t*17+sx); p=((p[0][0]+w,p[0][1],p[0][2]+.012*math.sin(t*13+sx)),*p[1:]); koy(m,sx,p)
BAG=((.055,-.265,.205),(-1,-.12,.05),(.1,-1,.2),(.45,.45,.45,.45,.4))   # eller önde bağlı
SUS=((.088,-.300,.578),(-.42,.42,1),(.35,-1,.15),I_)   # parmak dudakta
KALP=((.13,-.245,.42),(-1,.05,.18),(0,-1,.1),(.12,.12,.12,.12,.2))
YAN=((.30,-.10,-.02),(.1,-.25,-1),(1,0,.1),(.45,)*5)
def bagla(m): koy(m,1,BAG); koy(m,-1,(tuple([BAG[0][0],BAG[0][1]+.035,BAG[0][2]-.035]),*BAG[1:]))
# 0 kanca: elçi girer, konuşmaya davranır; herkes aynı anda parmağını dudağına götürür
def s0(sc,cam,D):
    sc_[0]=sc; root=empty('r'); salon(root,4.6,4.2); rn=random.Random(3); L=[]
    for i in range(8): sx=(-1,1)[i%2]; y=1.12+.80*(i//2); L.append((saray(root,i+i//2,(sx*(.66+.05*(i//2)),y,0),-sx*.50,ten=('#c98f68','#b57c56','#d6a27c')[i%3],sac=('#2a1d14','#4a2f1c','#15100d')[i%3]),sx,i))
    b,m=ingiliz(root); al=mat('trimk','#d9a441',.34,.85); [box((sx*.50,1.5,.004),(.035,9,.012),al,root) for sx in(-1,1)]; lamp(150,root,(-1.2,-2.2,3.4),1.6,'#ffe2c0',to=(0,.9,1.2)); lamp(110,root,(1.0,2.2,3.6),1.5,'#ffcf9c',to=(0,3.2,1.2)); T1=D*.50; T2=D*.60
    def up(t):
        w=1-fr(t,T1-.25,T1+.05); y=3.1-1.55*min(t,T1)/T1; b.location.y=y; ph=t*1.9; b.location.z=.86+.018*abs(math.sin(2*pi*ph))*w; b.rotation_euler.z=.03*math.sin(2*pi*ph)*w
        q=fr(t,T1-.35,T1-.05); g=fr(t,T2+.12,T2+.4); m.head.o.rotation_euler=(-.02,0,(.38*math.sin(t*2.6))*(1-q)+.35*math.sin((t-T2)*5)*g); m.head.look(.2*math.sin(t*2.6+.6)*(1-g)+.25*math.sin((t-T2)*5)*g,0); m.head.face(.5+.6*g,.0,.10+.55*q*(1-g)*(.6+.4*math.sin(t*16))+.22*g); m.head.blink(.8*bump_(t,T2+.55,.08),.7*g)
        koy(m,1,poz(YAN,((.26,-.40,.50),(.1,-.5,1),(-.1,1,.3),(.12,.12,.12,.12,.1)),q*(1-.55*g))); koy(m,-1,YAN)
        for (bb,mm),sx,i in L:
            d=T2+.035*(i//2); k=fr(t,d,d+.24); koy(mm,1,poz(BAG,SUS,k)); koy(mm,-1,(tuple([BAG[0][0],BAG[0][1]+.035,BAG[0][2]-.035]),*BAG[1:])); mm.head.o.rotation_euler=(.03+.05*k,0,-sx*.30*(1-k)-sx*.05); mm.head.look(0,-.02); mm.head.face(-.1+.5*k,.35*(1-k)+.5*k,.0); mm.head.blink(.15+.8*bump_(t,.4+.37*i%1.3,.08),.2*k)
        e=ease(t/D); cam.location=mixv((0,-1.75,1.80),(0,-1.42,1.62),e); aim(cam,mixv((0,1.6,1.30),(0,1.2,1.42),e)); cam.data.lens=25
    return up
# 1 iki ağa hızla elleriyle konuşur
def s1(sc,cam,D):
    morning(sc,1.0,3.0,1.8); root=empty('r'); garden(root); a=saray(root,1,(-.42,0,0),.62); c=saray(root,3,(.42,.05,0),-.62,ten='#b57c56',sac='#15100d'); e1=saray(root,4,(-.85,1.5,0),.8,sac='#4a2f1c'); e2=saray(root,2,(.85,1.5,0),-.8); lamp(130,root,(-1.5,-2.6,2.9),1.4,'#ffe2c0',to=(0,0,1.3)); lamp(55,root,(1.8,-2.0,2.1),.9,'#ffcf9c',to=(.2,0,1.3))
    def up(t):
        konus(a[1],t,(0,1,2,4,3,5),(3,0,4,1),2.8,.2); konus(c[1],t,(2,4,1,0,5,3),(1,3,2,0),3.1,1.6); konus(e1[1],t,(4,0,3,2),(0,1,3),2.3,.5); konus(e2[1],t,(1,2,0,4),(2,3,0),2.5,2.1)
        for (bb,mm),y,p in((a,-.42,0),(c,.42,1.7),(e1,-.5,.9),(e2,.5,2.6)): mm.head.o.rotation_euler=(.03+.05*math.sin(t*5+p),.05*math.sin(t*3.7+p),(-1 if y>0 else 1)*.22+.06*math.sin(t*4.4+p)); mm.head.look((-1 if y>0 else 1)*.22,-.04); mm.head.face(.35+.65*math.sin(t*4.2+p),.25*max(0,math.sin(t*2.7+p)),.0); mm.head.blink(.1+.8*bump_((t+p)%1.7,.8,.08),.25)
        e=ease(t/D); cam.location=mixv((.10,-2.55,1.55),(-.06,-2.15,1.52),e); aim(cam,(0,0,1.36)); cam.data.lens=27
    return up
def tepsi(par):
    e=empty('tp',par); g=mat('trimk','#d9a441',.34,.85,bump=.2,bs=60); mesh('tp',*lathe([(.001,0),(.16,0),(.185,.014),(.192,.028),(.184,.028),(.176,.016),(.155,.008),(.001,.008)],56),g,e); f=empty('fn',e,(0,0,.010)); cn=mat('fincan','#e9e4d6',.15,coat=1); mesh('fc',*lathe([(.026,0),(.030,.004),(.045,.030),(.052,.062),(.047,.062),(.040,.030),(.001,.012)],36),cn,f); torus((0,0,.045),.0485,.0045,mat('cinim','#1c4a8c',.16,coat=.8),f,n=36,k=8); return e,f
# 2 padişahın (arkadan) önünde fincan kayar; herkes donar
def s2(sc,cam,D):
    sc_[0]=sc; root=empty('r'); salon(root); su=Sultan(root,(-.36,-.90,0),pi+.22); duzelt(su); a=saray(root,4,(-.98,.95,0),.35); c=saray(root,1,(1.02,.95,0),-.4,ten='#b57c56'); b,m=saray(root,2,(.26,.45,0),-.15,ten='#d6a27c',sac='#4a2f1c'); tp,f=tepsi(root); lamp(135,root,(-1.3,-2.6,3.1),1.4,'#ffe2c0',to=(0,.3,1.3)); lamp(55,root,(1.8,-1.6,2.2),.9,'#ffcf9c',to=(.2,.5,1.3)); T1=D*.36; T2=D*.72
    def up(t):
        x=max(0,t-T1); w=fr(t,T1,T1+.12)*(1-fr(t,T2-.25,T2)); tl=.30*w*math.cos(x*9); sl=.115*w*math.sin(min(x*5.2,1.45+.15*math.sin(x*9))); P=V((.23,.02,1.16+.012*math.sin(t*3))); tp.location=P; tp.rotation_euler=(.0,tl,-.15); f.location=(sl,0,.010); f.rotation_euler=(0,.35*w*math.sin(x*14),0)
        b.rotation_euler.z=-.15; [arm2(b,m,sx,P+V((sx*.215*math.cos(tl),.05,.0-sx*.215*math.sin(tl))),(-sx*.4,-1,.05),(sx*.6,0,.75),.40,(sx*.9,.2,-.6)) for sx in(-1,1)]
        m.t.rotation_euler=(.04*w,.06*w*math.sin(x*9),0); m.head.o.rotation_euler=(.14*(1-fr(t,T2,T2+.2)),0,0); m.head.look(.15*w*math.sin(x*9)-.28*fr(t,T2,T2+.2),.16*(1-fr(t,T2,T2+.2))); m.head.face(.2+.9*w,.2*(1-w),.02+.25*w); m.head.blink(.15*(1-w),.9*w)
        for (bb,mm),s_ in((a,1),(c,-1)): k=fr(t,T1+.12,T1+.35); bagla(mm); mm.head.o.rotation_euler=(.10*(1-k),0,s_*.38*k); mm.head.look(s_*.22*k,.05); mm.head.face(1.0*k,.2*(1-k),.0); mm.head.blink(.3*(1-k),.9*k)
        su.o.rotation_euler=(0,0,pi+.22-.12*fr(t,T1+.25,T1+.7)); e=ease(t/D); cam.location=mixv((.42,-2.95,1.88),(.34,-2.55,1.78),e); aim(cam,mixv((.02,.4,1.34),(.10,.4,1.36),e)); cam.data.lens=27
    return up
# 3 dilsiz öğretir, iç oğlanlar tekrar eder; biri şaşırır
def s3(sc,cam,D):
    sc_[0]=sc; root=empty('r'); salon(root); a=saray(root,0,(-.36,-.05,0),.50,ten='#b57c56',sac='#6a625a'); Q=[saray(root,1,(.36,.15,0),-.45,ten='#d6a27c',sac='#4a2f1c'),saray(root,5,(.62,1.05,0),-.35),saray(root,2,(-.03,1.10,0),-.1,ten='#d6a27c')]; lamp(130,root,(-1.5,-2.6,2.9),1.4,'#ffe2c0',to=(0,0,1.3)); lamp(55,root,(1.8,-2.0,2.1),.9,'#ffcf9c',to=(.2,0,1.3)); K=[(0,KALP,YAN),(D*.10,P_[2],P_[2]),(D*.40,P_[1],P_[3]),(D*.70,P_[4],P_[0])]
    def el(m,t,ters=False):
        i=max([j for j,k in enumerate(K) if t>=k[0]] or [0]); p=K[max(0,i-1)]; k=fr(t,K[i][0],K[i][0]+.24) if i else 1
        for sx,j in((1,1),(-1,2)): j2=3-j if ters and i==2 else j; koy(m,sx,poz(p[j],K[i][j2],k))
    def up(t):
        el(a[1],t); [el(q[1],t-.30-.07*i,i==1) for i,q in enumerate(Q)]; a[1].head.o.rotation_euler=(.02+.05*bump_(t,D*.22,.2),0,.28); a[1].head.look(.25,-.02); a[1].head.face(.5,.0,.0); a[1].head.blink(.12+.8*bump_(t,D*.62,.08),.1)
        for i,(bb,mm) in enumerate(Q): z=fr(t,D*.52,D*.60)*(1-fr(t,D*.72,D*.80)) if i==1 else 0; mm.head.o.rotation_euler=(.02+.18*z,0,-.30 if i<2 else -.1); mm.head.look(-.24,.2*z); mm.head.face(.6+.5*z,.0,.05+.25*z); mm.head.blink(.8*bump_(t,.5+.6*i,.08),.35+.4*z)
        e=ease(t/D); cam.location=mixv((.02,-2.65,1.58),(.08,-2.30,1.53),e); aim(cam,(.08,.1,1.37)); cam.data.lens=27
    return up
# 4 İngiliz yazar mum ışığında yazar; arkasında ağalar elleriyle konuşur
def s4(sc,cam,D):
    dark(sc,(.02,.022,.035)); root=empty('r'); room(root); box((0,-1,-.03),(8,10,.06),mat('hali','#6a1c22',.95,var=.35,vs=3,bump=.4,bs=30),root); desk(root); b,m=ingiliz(root,(-.05,.42,0),0); an=candle(root,(.50,-.12,.90),7); hokka(root,(.33,-.30,.90)); F,S_=paper(root,(-.06,-.27),0,.44,.36,6); a=saray(root,3,(-.78,1.15,0),.75,ten='#b57c56'); c=saray(root,5,(.72,1.15,0),-.75); kl=mat('tuy','#d8d2c4',.85,bump=.7,bs=70); q=empty('kq',root); mesh('kq',*tube([(0,0,0),(.03,.02,.10),(.075,.055,.22),(.13,.09,.33)],[.0025,.006,.026,.004],16,20,flat=.3),kl,q); lamp(75,root,(-1.4,-2.4,2.8),1.3,'#ffe2c0',to=(0,.3,1.3)); lamp(60,root,(1.2,.2,3.0),1.0,'#ffcf9c',to=(0,1.3,1.3)); T1=D*.10; T2=D*.40; N=len(S_)*6
    def up(t):
        an(t); lk=fr(t,T1,T1+.3)*(1-fr(t,T2,T2+.3)); wr=1-lk; u=(.35+.55*t/D)*.92; ln=min(5,int(u*6)); f=(u*6)%1; p=F(.17-.34*f if 0 else -.17+.34*f,.108-.043*ln*1.0,0); tip=V((p.x+.004*math.sin(t*34)*wr,p.y+.004*math.cos(t*29)*wr,.912+.05*lk)); q.location=tip; q.rotation_euler=(0,.08*math.sin(t*17)*wr,0)
        for i,g in enumerate(S_): [setattr(o,'hide_render',(i>ln) or (i==ln and -x>-.17+.34*f)) for o,x in g]
        arm2(b,m,1,tip+V((.085,.115,.075)),(-.62,-.62,-.55),(.25,-.25,1),(.75,.75,.8,.85,.6),(.9,.2,-.4)); arm2(b,m,-1,V((-.27,-.12,.945)),(.5,-1,-.12),(0,0,1),.12,(-.9,.2,-.3)); m.t.rotation_euler=(.20-.10*lk,0,-.10*lk); m.head.o.rotation_euler=(.24*wr-.02,0,-.72*lk+.0); m.head.look(-.30*lk,.20*wr); m.head.face(.35+.7*lk,.15*wr,.04+.16*lk); m.head.blink(.22*wr+.8*bump_(t,D*.62,.09),.4*lk)
        konus(a[1],t,(0,1,2,4,3,5),(3,0,4,1),2.6,.2); konus(c[1],t,(2,4,1,0,5,3),(1,3,2,0),2.9,1.6)
        for (bb,mm),s_ in((a,1),(c,-1)): mm.head.o.rotation_euler=(.03+.05*math.sin(t*5+s_),0,s_*.22); mm.head.look(s_*.2,0); mm.head.face(.3+.5*math.sin(t*4+s_),.1,0); mm.head.blink(.1,.2)
        e=ease(t/D); cam.location=mixv((.02,-2.25,1.72),(-.02,-1.90,1.62),e); aim(cam,mixv((0,.2,1.27),(0,.2,1.25),e)); cam.data.lens=27
    return up
# 5 altın el, boş defterin üstünde toza dönüşüp uçar
def s5(sc,cam,D):
    dark(sc,(.012,.013,.022)); root=empty('r'); desk(root); pg=mat('sayfab','#ead9ae',.85,var=.08,vs=4); kp=mat('cilt','#6a1c22',.6,var=.3,vs=5,bump=.4,bs=30); box((0,-.40,.913),(.98,.66,.024),kp,root,bev=.01)
    for sx in(-1,1):
        vs=[];n=16
        for j in range(2):
            for i in range(n+1): x=.462*i/n; vs.append((sx*x,-.40+(-.30+.60*j),.930+.045*math.sin(pi*min(1,x/.462)**.6)*(1-x/.462*.65)))
        mesh('sy',vs,[(i,i+1,n+2+i,n+1+i) for i in range(n)],pg,root).modifiers.new('s','SOLIDIFY').thickness=.010
    an=candle(root,(-.62,-.05,.90),6); hokka(root,(.60,-.30,.90)); W=V((.0,-.40,1.17)); al=mat('altinel','#d08a22',.30,.9,emit='#ff8a1a',es=.05,bump=.2,bs=40); T1=D*.42; K_=2.6; C0=(.03,.06,1.15,1.2,.15); vs,fs=hand(None,W,(0,.06,1),(0,1,0),1,C0,k=1.15); vs=[tuple(W+(V(v)-W)*(K_/1.15)) for v in vs]; h=mesh('eh',vs,fs,al,root); r=random.Random(7); ps=mat('tozel','#ffd97a',.4,.3,emit='#ffc04a',es=2.2)
    tr=[]; [tr.extend([(f[0],f[i],f[i+1]) for i in range(1,len(f)-1)]) for f in fs]; ar=[((V(vs[b])-V(vs[a])).cross(V(vs[c])-V(vs[a]))).length for a,b,c in tr]; cs=np.cumsum(ar)/sum(ar); PT=[]
    for i in range(620):
        a,b,c=tr[int(np.searchsorted(cs,r.random()))]; u,v=sorted((r.random(),r.random())); p=V(vs[a])*u+V(vs[b])*(v-u)+V(vs[c])*(1-v); PT.append((sph(p,(.0075,)*3,ps,root,seg=6),p,[r.random() for _ in range(5)]))
    L=light('POINT',(-.35,-1.0,1.55),4.0,'#ffc56a',.12,root); lamp(60,root,(-1.1,-2.2,2.6),1.2,'#ffe2c0',to=(0,-.3,1.2)); lamp(35,root,(1.4,.4,2.4),.8,'#6a8ad8',to=(0,-.3,1.2))
    def up(t):
        an(t); cut=.93+(1.80-.93)*(1-fr(t,T1,D*.86)); g=.5+.5*math.sin(t*4); wv=.10*math.sin(t*2.6)*(1-fr(t,T1-.2,T1)); k=fr(t,T1-.02,T1+.02)
        # el yukarıdan aşağı çözülür: gövde hattın altında kalanı
        nv=[(x,y,min(z,cut)) for x,y,z in vs]; setmesh(h.data,nv,fs); h.hide_render=cut<1.10; L.data.energy=4.0*(1-.85*fr(t,D*.5,D*.9))
        for o,p,q in PT:
            t0=T1+(D*.86-T1)*float(np.clip((1.80-p.z)/(1.80-.93),0,1))**.9; f=t-t0
            if f<0: o.location=(0,0,-9); continue
            u=min(1,f/(.9+.7*q[4])); o.location=p+V(((-.26+.40*q[0])*f+.06*math.sin(9*f+q[1]*6),-.12*q[2]*f,(.10+.42*q[3])*f+.03*math.sin(7*f+q[2]*6))); s=.0100*(1-u)**.8+1e-5; o.scale=(s,s,s)
        e=ease(t/D); cam.location=mixv((.04,-2.05,1.86),(-.02,-1.75,1.95),e); aim(cam,mixv((0,-.38,1.27),(0,-.38,1.17),e)); cam.data.lens=29
    return up
# 6 son soru: biri eli kalbinde (saygı), biri parmağı dudağında (sır)
def s6(sc,cam,D):
    sunset(sc,1.0,3.2,2.0); root=empty('r'); garden(root); a=saray(root,1,(-.42,0,0),.18); c=saray(root,3,(.42,0,0),-.18,ten='#b57c56',sac='#15100d'); lamp(130,root,(-1.5,-2.8,2.9),1.4,'#ffe2c0',to=(0,0,1.3)); lamp(55,root,(1.8,-2.2,2.1),.9,'#ffcf9c',to=(.2,0,1.3)); T1=D*.47
    def up(t):
        q=fr(t,.35,.7); r=fr(t,T1,T1+.3); m=a[1]; koy(m,1,poz(YAN,KALP,q)); koy(m,-1,YAN); m.t.rotation_euler=(.03+.16*bump_(t,1.25,.55),0,0); m.head.o.rotation_euler=(.10*bump_(t,1.25,.5),0,.12+.30*r); m.head.look(.05+.18*r,0); m.head.face(.4+.4*r,0,.02); m.head.blink(.12+.75*bump_(t,1.25,.35),.2*r)
        n=c[1]; koy(n,-1,poz(BAG,SUS,r)); koy(n,1,BAG); s_=math.sin((t-T1)*4.5)*r; n.head.o.rotation_euler=(.04+.03*r,0,-.12-.28*(1-r)*q+.16*s_); n.head.look(-.16*(1-r)*q+.24*s_,.02); n.head.face(.1+.5*r,.4*r,.0); n.head.blink(.15+.12*r+.8*bump_(t,T1-.3,.08),.0)
        e=ease(t/D); cam.location=mixv((0,-2.95,1.62),(0,-2.50,1.60),e); aim(cam,mixv((0,0,1.42),(0,0,1.45),e)); cam.data.lens=28
    return up
ALL={f's{i}':globals()[f's{i}'] for i in range(7)}; ALL={k:gizli_isik(f) for k,f in ALL.items()}; _k['ALL']=ALL
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
