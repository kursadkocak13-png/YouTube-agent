# shots.py — "Armağan" (1826-27): Mehmet Ali Paşa'nın zürafası. 9 çekim. Yüzler: yalnız zürafa ve uzaktaki tayfa.
import sys,json,time,os; from kit import *; from lib3 import _M; import look
Eu=__import__('mathutils').Euler
def kam(cam,P,to,lens=35,net=None,f=2.0,t=0,sid=0,g=1.0,roll=0):
    s=lambda a,b,c:math.sin(2*pi*(a*t+c+sid*.31))*.62+math.sin(2*pi*(b*t+c*2.3+sid*.17))*.38
    cam.location=V(P)+V((.020*s(.17,.31,.1),.012*s(.13,.27,.4),.014*s(.21,.37,.7)))*g; aim(cam,V(to)+V((.010*s(.19,.33,.2),0,.010*s(.15,.29,.5)))*g,roll); d=cam.data; d.lens=lens; d.dof.use_dof=True; d.dof.focus_distance=(V(net or to)-cam.location).length; d.dof.aperture_fstop=f; d.dof.aperture_blades=7
def alan(p,to,e,col,sx,sy=None,sac=180):
    l=light('AREA',p,e,col,sx); l.data.shape='RECTANGLE'; l.data.size=sx; l.data.size_y=sy or sx; l.data.spread=math.radians(sac); aim(l,to); l.visible_camera=False; return l
def gunes(d,e,col,a=.02): s=light('SUN',(0,0,0),e,col,a); s.rotation_mode='QUATERNION'; s.rotation_quaternion=(-V(d)).to_track_quat('-Z','Y'); return s
def kirp(t,*k): # göz kırpma zarfı
    return max([0]+[max(0,1-abs(t-x)/.13)**.7 for x in k])
def huzme(par,loc,r0,r1,h,col='#a9c8ff',k=.10):   # ışık demeti: yarı saydam koni
    m=bpy.data.materials.new('huzme'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(col),1); tr=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sp.inputs[0]); a=N.new('ShaderNodeMapRange'); a.inputs[1].default_value=-h; a.inputs[2].default_value=0; a.inputs[3].default_value=0; a.inputs[4].default_value=k; L.new(sp.outputs[2],a.inputs[0])
    iv=N.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; L.new(lw.outputs['Facing'],iv.inputs[1]); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=1.6; L.new(iv.outputs[0],pw.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(a.outputs[0],mu.inputs[0]); L.new(pw.outputs[0],mu.inputs[1]); L.new(mu.outputs[0],e.inputs[1]); L.new(tr.outputs[0],ad.inputs[0]); L.new(e.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'
    q=mesh('huzme',*lathe([(r1,-h),(r0,0)],40,cap=False),m,par); q.location=loc; q.visible_shadow=False; q.visible_glossy=False; q.visible_diffuse=False; return q
def delikli(par,x,y,d,z,m,kal=.07,tahta=.19,seed=1,ham=None):   # delikli tahta döşeme; d=(x0,x1,y0,y1)
    r=random.Random(seed); xx=x[0]
    while xx<x[1]-.01:
        w=min(tahta,x[1]-xx); c=xx+w/2; P=[y] if not(d[0]<c<d[1]) else [(y[0],d[2]+r.uniform(-.05,.03)),(d[3]+r.uniform(-.03,.05),y[1])]
        for a,b in P:
            o=box((c,(a+b)/2,z-kal/2+r.uniform(-.004,.004)),(w-.010,b-a,kal),m,par,bev=.006)
            if len(P)==2 and ham: e=b if b<(d[2]+d[3])/2 else a; box((c,e,z-kal/2+.001),(w-.014,.012,kal-.004),ham,par)
        xx+=w
def adim(m,b,ph,ileri=1,kol=1,sag=True):   # etekli kişinin yürüyüşü: kol + beden salınımı
    s=math.sin(2*pi*ph); b.location.z=b['z0']+.018*math.cos(4*pi*ph); m.t.rotation_euler=(.05,.03*s,.06*s); m.arm(1,(.30,-.16*s,.02+.02*abs(s)),(0,-.3-.3*s,-1),(1,0,0),.5)
    if sag: m.arm(-1,(-.30,.16*s,.02+.02*abs(s)),(0,-.3+.3*s,-1),(-1,0,0),.5)
    for sx in(-1,1): m.leg(sx,(sx*.12,-.24*s*sx,-.80+.05*max(0,math.cos(2*pi*ph)*sx)),(sx*.3,-2,0),(sx*.15,-1,-.1),skirt=False); 
# ---------------------------------------------------------------- 0 kanca: fırtına, güverte deliğinden zürafa başı çıkar
def s0(sc,cam,D):
    R=empty('root'); gok(sc,'qwantani_dusk_2_puresky',.10,1.2,(.40,.62,1.0),sahne=.13); gv=pbr('guverte','weathered_brown_planks',1.9,.62,.010,.5,islak=.7,sat=.8); ham=mat('hamtahta','#d9a86a',.8,var=.2,vs=12,bump=.3,bs=60); kp=pbr('kupeste','old_planks_02',1.3,.42,.010,.55,islak=.5)
    box((0,-.65,-3.2),(2.4,2.4,3.2),glow('ambarkara','#050302',.4),R); [box(p,q,glow('ambarkara','#050302',.4),R) for p,q in(((0,1.0,-1.75),(3,.1,3.3)),((-1.4,-.6,-1.75),(.1,3.2,3.3)),((1.4,-.6,-1.75),(.1,3.2,3.3)))]; H=(-.44,.44,-1.13,-.17); delikli(R,(-3.2,3.2),(-7,5.2),H,0,gv,ham=ham)
    for a,b,sx,sy in((-.50,-.65,.10,.96),(.50,-.65,.10,.96),(0,-1.18,1.12,.11),(0,-.12,1.12,.11)): box((a,b,.05),(sx,sy,.12),ham,R,bev=.01)
    r=random.Random(4)
    for i in range(9): q=box((r.choice((-1,1))*r.uniform(.72,1.25),r.uniform(-1.7,-.5),.02+.012*i%.03),(.17,r.uniform(.3,.62),.045),gv if i%2 else ham,R,(0,r.uniform(-.06,.06),r.uniform(-1.2,1.2)),.006)
    for sx in(-1,1): box((sx*3.12,-1,.42),(.14,12.4,.84),kp,R); box((sx*3.12,-1,.90),(.30,12.4,.09),kp,R,bev=.02)
    box((0,5.1,.42),(6.4,.14,.84),kp,R); box((0,5.1,.90),(6.4,.3,.09),kp,R,bev=.02)
    m=pbr('direk','old_planks_02',2.2,.40,.004,.6); cyl((1.15,3.1,-.1),.20,9,m,R,r2=.16); [torus((1.15,3.1,z),.205,.022,mat('halatm','#8a6a42',.9,var=.3,vs=20,bump=.9,bs=120),R) for z in(1.1,1.14,1.18,2.3,2.34)]
    for k in range(5): halat(R,(3.1,2.2+k*.5,.9),(1.2,3.1,7),.018,0)
    for k in range(4): halat(R,(-3.1,2.4+k*.6,.9),(1.1,3.1,7),.018,.01)
    [halat(R,(3.1-(.38*q),2.2,.9+1.22*q),(3.1-.38*q,4.2,.9+1.22*q),.010,.01) for q in(.3,.6,.9,1.2,1.5)]
    e=model('wine_barrel_01',R,(-1.9,1.9,0)); e=model('wine_barrel_01',R,(-2.35,2.7,0),1,1); bm=box((.35,1.2,2.62),(2.9,.13,.13),m,R,(0,.02,.25),.02); halat(R,(1.15,3.1,3.6),(.3,.9,2.68),.015,.03)
    fk=empty('fk',R,(-.58,-.55,2.30)); halat(R,(-.58,-.55,2.30),(-.70,.98,2.62),.012,.0); F,an=fener(fk,(0,0,-.02),1.25,95)
    b,mn=kisi(R,(-.50,2.3,0),.12,kaf='#23405a',turb='#8a2a1e',sash='#c9b48a',sac='bere'); 
    z=Zurafa(R,govde=False,kil=150000); dz=Deniz(None,(-90,90),(3.5,190),(130,170),-3.4,1.25,'#0a2230',1.1); ya=Yagmur((-3.4,3.4),(-3.3,7),(-.2,5.5),1100,.40,guc=.55)
    alan((-3.5,5.5,5.5),(0,-.4,1.2),330,'#7fa8ff',2.4); alan((2.6,-4.5,4.2),(0,-.5,1.1),34,'#86a8e8',3.0); alan((3.5,3.0,3.5),(0,-.5,1.2),70,'#6f98f0',1.6)
    def up(t):
        u=ease((t+.55)/1.75); bak=-.7*ease((t-.7)/.5)+1.2*ease((t-1.7)/.5)-.5*ease((t-2.8)/.5); z.at(t,(0,.02,lerp(-3.62,-2.38,u)),.10+.10*bak,None,(.10-.16*u,.05*math.sin(t*1.7)),(.12-.20*u+.03*math.sin(t*2),.12+.26*bak-.12,.05*math.sin(t*1.9)),(.30*bak,-.02),kapak=max(.55*(1-u),kirp(t,.95,2.62)),kulak=(.35*kirp(t,.8,1.9)-.1,.35*kirp(t,1.25,2.9)-.1),ruz=.5)
        an(t); F.parent.rotation_euler=(.10*math.sin(t*1.9),.16*math.sin(t*1.6+.4),0); ya.at(t); dz.at(t+3); dz.o.rotation_euler=(.030*math.sin(t*.9),.055*math.sin(t*.8+.5),0)
        k=ease((t-.1)/.6); b.rotation_euler.z=.12; mn.t.rotation_euler=(.10-.26*k,0,0); mn.head.o.rotation_euler=(.12-.25*k,0,.1); mn.head.face(1,0,.9*k); mn.head.look(.2,.05); mn.arm(1,mixv((.24,-.30,.18),(.36,-.30,.62),k),(0,-.4,1),(0,1,0),.15); mn.arm(-1,mixv((-.24,-.30,.18),(-.36,-.30,.58),k),(0,-.4,1),(0,1,0),.15)
        kam(cam,(-.75+.10*t,-4.75+.16*t,1.22),(.03,-.5,.98),35,(0,-1.0,1.35),2.4,t,0,1.3,.018*math.sin(t*1.1))
    return up
# ---------------------------------------------------------------- 1 ambar: gövde aşağıda, boyun delikten yukarı
def s1(sc,cam,D):
    R=empty('root'); gok(sc,duz='#0a1420',guc=.5); kp=pbr('ambar','old_planks_02',1.6,.55,.012,.7); gv=pbr('tavan','weathered_brown_planks',1.9,.5,.010,.75); ham=mat('hamtahta','#d9a86a',.8,var=.2,vs=12,bump=.3,bs=60); Z=2.62
    delikli(R,(-2.3,2.3),(-4.2,3.0),(-.44,.44,-.86,.12),Z+.07,gv,ham=ham); box((0,-.6,-.05),(5,8,.1),kp,R)
    for y in(-3.4,-2.2,-1.05,.32,1.5,2.7): box((0,y,Z-.10),(4.6,.17,.20),kp,R,bev=.02)
    for sx in(-1,1):
        vs=[(sx*(2.05-.35*max(0,(1-z/1.1))**2),y,z) for y in(-4.4,3) for z in[Z*i/12 for i in range(13)]]; mesh('borda',vs,[(i,i+1,14+i,13+i) for i in range(12)],kp,R)
        for y in np.arange(-3.6,3,.72): mesh('kab',*tube([(sx*(2.0-.35*max(0,(1-z/1.1))**2),y,z) for z in[Z*i/8 for i in range(9)]],.075,4),kp,R,smooth=False)
    box((0,2.95,1.3),(4.4,.1,2.7),kp,R)
    saman(R,(-1.9,1.9),(-3.2,2.6),0,15000,yigin=(1.0,1.2,.9,.45)); model('wine_barrel_01',R,(-1.45,1.75,0)); model('wine_barrel_01',R,(-1.55,.85,0),1,2); model('wooden_crate_02',R,(1.35,2.0,0),1.1,.3); model('wooden_bucket_01',R,(-.85,-1.55,0),1.2,.5)
    fk=empty('fk',R,(.70,-1.05,Z-.22)); F,an=fener(fk,(0,0,-.02),1.25,95); halat(R,(.70,-1.05,Z-.0),(.70,-1.05,Z-.24),.010,0)
    b,mn=kisi(R,(-.50,-1.45,0),2.55,kaf='#7a5a34',turb='#e9e0cc',sash='#9a3a24',skin='#6b4128'); z=Zurafa(R,kil=190000); hz=huzme(R,(0,-.37,Z+.05),.42,.80,Z,k=.13); ya=Yagmur((-.40,.40),(-.8,.08),(0,Z+.3),46,.20,yat=(0,0),guc=1.1,kal=.0026)
    l=alan((0,-.37,Z+1.5),(0,-.37,0),95,'#9dc0ff',.8,.9,50); alan((0,-4.6,1.4),(0,0,1.3),13,'#7f9fe0',2.5)
    def up(t):
        u=ease(t/D); z.at(t,(0,.28,0),.0,None,(0,0),(0,0,0),kapak=0,ruz=.3); an(t); fk.rotation_euler=(.08*math.sin(t*1.7),.15*math.sin(t*1.5),0); ya.at(t); hz.scale=(1,1,1)
        sw=.03*math.sin(t*1.3); mn.t.rotation_euler=(-.06,sw,0); mn.head.o.rotation_euler=(-.50*ease(t/1.2),0,0); k=ease((t-.5)/1.0); mn.arm(-1,mixv((-.26,-.20,.05),(-.10,-.50,.66),k),mixv((0,-.3,-1),(.1,-.6,.8),k),(0,1,.3),.15); mn.arm(1,(.27,-.08,.03),(0,-.3,-1),(1,0,0),.4)
        kam(cam,(.55-.35*u,-4.9+.25*u,lerp(.75,1.35,u)),(0,-.2,lerp(1.05,1.62,u)),32,(0,-.3,1.7),2.8,t,1,1.2,.022*math.sin(t*1.1))
    return up
# ---------------------------------------------------------------- 2 İskenderiye rıhtımı, gün batımı: Paşa (arkadan) ve zürafa
def palmiye(par,loc,h=6,seed=0):
    r=random.Random(seed); o=empty('palm',par,loc); g=mat('palmg','#7a5a38',.95,var=.4,vs=9,bump=1,bs=22); P=[(0,0,0),(.12,0,h*.4),(.05,.1,h*.75),(.25,.1,h)]; mesh('gv',*tube(P,[.20,.15,.13,.12],14,40,fold=.08),g,o); y=mat('palmy','#46552a',.7,var=.4,vs=3); Q=[];C=[]
    for i in range(20):
        a=2*pi*i/20+r.random()*.3; L=r.uniform(1.7,2.3); d0=r.uniform(-.15,.9); pt=[V((.25+math.cos(a)*L*f,.1+math.sin(a)*L*f,h+L*(d0*f-1.05*f*f))) for f in[j/12 for j in range(13)]]; mesh('dal',*tube(pt,[.022,.012,.003],6),y,o)
        for j in range(1,60):
            f=j/60; p=pt[0].lerp(pt[0],0); k=min(int(f*12),11); p=pt[k].lerp(pt[k+1],f*12-k); T=(pt[k+1]-pt[k]).normalized(); sd=T.cross(V((0,0,1))).normalized()
            for s_ in(-1,1): q=p+(sd*s_*.7+T*.55-V((0,0,.35)))*.42*math.sin(pi*min(1,f*.85+.12)); Q.append([p,p.lerp(q,.5)+V((0,0,.03)),q])
    teller('yap',np.array([[tuple(v) for v in q] for q in Q]),.011,np.array(lin('#4a5a2a')),y,o,.2); return o
def s2(sc,cam,D):
    R=empty('root'); gok(sc,'evening_road_01_puresky',.62,.97-.10,(1.0,.74,.50),sahne=.55); tas=pbr('rihtim','white_sandstone_blocks_02',2.6,.75,.02,.75,tint='#f0cf9a'); box((0,-1,-.5),(40,9.2,1),tas,R); box((0,3.62,.09),(40,.42,.22),tas,R,bev=.03); dz=Deniz(None,(-140,140),(3.4,420),(110,160),-1.3,.28,'#15434e',.4)
    [cyl((x,3.62,.15),.13,.55,mat('baba','#3a3632',.6,.4,bump=.3),R,r2=.16) for x in(-2.0,2.4)]; palmiye(R,(-2.9,7.5,-1.2),7.2,1); palmiye(R,(4.6,10,-1.2),7.8,2); box((-5,9,-1.0),(7,5,1),tas,R); box((6.5,11,-1.0),(7,5,1),tas,R)
    model('wine_barrel_01',R,(1.55,2.6,0)); model('wooden_crate_02',R,(1.75,1.55,0),1.2,.4); model('wicker_basket_01',R,(1.2,2.2,0),1.4)
    b,mn=kisi(R,(-.62,-.55,0),pi-.30,kaf='#7a1822',turb='#f3ecdc',sash='#d9a441',hair='#e6e0d4',boot='#3a1a10'); fr=mat('kurk','#2b1a10',.95,var=.5,vs=25,bump=1,bs=60); mesh('fr',*tube([(-.16,-.17,.44),(-.23,.02,.53),(-.13,.16,.53),(0,.185,.51),(.13,.16,.53),(.23,.02,.53),(.16,-.17,.44)],[.04,.06,.07,.072,.07,.06,.04],14,40),fr,mn.t)
    b2,m2=kisi(R,(1.18,.35,0),1.75,kaf='#cdb98e',turb='#e9e0cc',sash='#3d5a4a',skin='#6b4128'); z=Zurafa(R,kil=180000); ip=mesh('ip',[(0,0,0)]*8,[],mat('halatm','#8a6a42',.9),R)
    gunes((-.10,1,.18),4.4,'#ff9a4a',.03); alan((-4,-4,4.5),(.2,1,2),90,'#8fb0ff',3); alan((3.5,-3.0,2.4),(.3,1,2.4),60,'#ffc890',1.6)
    def up(t):
        u=ease((t-.2)/2.2); z.at(t,(1.02,1.55,0),-1.02,None,(lerp(.10,.95,u),.04*math.sin(t)),(lerp(0,-.55,u)+.03*math.sin(t*2.2),-.10*u,0),(-.2*u,.15*u),kapak=max(.12*u,kirp(t,1.1,3.0)),kulak=(.3*kirp(t,.6,2.4),.3*kirp(t,1.6)))
        k=ease((t-1.5)/1.1); mn.t.rotation_euler=(.02,0,.04*math.sin(t*.8)); mn.head.o.rotation_euler=(-.35*(1-.4*u),0,.12); mn.arm(1,mixv((.27,-.05,.03),(.22,-.50,.46),k),mixv((0,-.3,-1),(.1,-1,.25),k),mixv((1,0,0),(0,0,-1),k),.12); mn.arm(-1,(-.26,-.02,.03),(0,-.3,-1),(-1,0,0),.4)
        m2.t.rotation_euler=(-.04,0,.05*math.sin(t*1.1)); m2.head.o.rotation_euler=(-.35,0,0); m2.arm(1,(.20,-.36,.34),(0,-.6,.7),(1,0,0),.9); m2.arm(-1,(-.18,-.34,.24),(0,-.6,.7),(-1,0,0),.9)
        h=V(z.s_nok(3.05)) if hasattr(z,'s_nok') else None; dz.at(t); kam(cam,(-.10+.20*ease(t/D),-7.0+.45*ease(t/D),1.45),(.12,.6,1.92),35,(-.2,.2,1.9),2.4,t,2)
    return up
# ---------------------------------------------------------------- 3 şafakta yol
def karis(m,m2,ad):   # iki PBR malzemeyi nokta ağırlığıyla karıştır
    nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; src=m2.node_tree; mp={}
    for n in src.nodes:
        if n.type=='OUTPUT_MATERIAL': continue
        c=N.new(n.bl_idname); mp[n.name]=c
        for p in n.bl_rna.properties:
            if not p.is_readonly and p.identifier not in('name','parent','location','label','select'):
                try: setattr(c,p.identifier,getattr(n,p.identifier))
                except Exception: pass
        for i,q in enumerate(n.inputs):
            try: c.inputs[i].default_value=q.default_value
            except Exception: pass
    for l in src.links:
        if l.to_node.type!='OUTPUT_MATERIAL': L.new(mp[l.from_node.name].outputs[list(l.from_node.outputs).index(l.from_socket)],mp[l.to_node.name].inputs[list(l.to_node.inputs).index(l.to_socket)])
    mx=N.new('ShaderNodeMixShader'); a=N.new('ShaderNodeAttribute'); a.attribute_name=ad; L.new(a.outputs['Fac'],mx.inputs[0]); L.new(b.outputs[0],mx.inputs[1]); L.new(mp['Principled BSDF'].outputs[0],mx.inputs[2]); L.new(mx.outputs[0],N['Material Output'].inputs[0])
def yolx(y): return .0+1.1*math.sin(y*.055)*min(1,max(0,(y-4)/18))+.018*max(0,y-20)**1.2
def s3(sc,cam,D):
    R=empty('root'); gok(sc,'industrial_sunset_02_puresky',.20,.94+.13,(1.0,.80,.62),sahne=.26); [sis(R,y,'#e8b07a',k,ust=u_) for y,k,u_ in((16,.10,5),(28,.16,7),(46,.24,10),(75,.38,15))]; n,q=210,230; X=np.linspace(-1,1,n); u=np.linspace(0,1,q)**2.1; Y=-9+230*u; vs=[]
    def yer(x,y): d=abs(x-yolx(y)); a=min(1,max(0,(d-1.5)/7)); return a*(1.6*MN.noise(V((x*.045+3,y*.040,0)))+.9*MN.noise(V((x*.012,y*.014+7,0)))*max(0,(y-20)/18)+.12*MN.noise(V((x*.5,y*.5,1)))+.25*min(1,d/12))+max(0,y-55)*.045*(1+.5*MN.noise(V((x*.02,1,0))))+.02*MN.noise(V((x*2,y*2,0)))-(.05 if .55<d<.95 else 0)
    for y in Y:
        w=5+.62*(y+9); [vs.append((x*w,y,yer(x*w,y))) for x in X]
    ot=pbr('cayir','forrest_ground_01',2.2,.55,.03,.9,tint='#c9c07a'); yl=pbr('yol','dirt_floor',2.0,.95,.03,.9,tint='#e8c79a'); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(q-1) for i in range(n-1)]; o=mesh('arazi',vs,F,ot,R); at_=o.data.attributes.new('yol','FLOAT','POINT'); at_.data.foreach_set('value',np.array([min(1,max(0,(1.62-abs(v[0]-yolx(v[1]))+.35*MN.noise(V((v[0]*1.7,v[1]*1.3,4))))/.5)) for v in vs],'f')); karis(ot,yl,'yol')
    r=np.random.default_rng(3); N_=52000; yy=-6+46*r.random(N_)**1.7; xx=r.uniform(-1,1,N_)*(4+.55*(yy+6)); d=np.abs(xx-np.array([yolx(y) for y in yy])); k=d>1.30+r.random(N_)*.5; xx,yy=xx[k],yy[k]; zz=np.array([yer(a,b) for a,b in zip(xx,yy)]); L=r.uniform(.10,.34,len(xx)); an_=r.uniform(0,6.28,len(xx)); yt=np.c_[np.cos(an_),np.sin(an_)]*L[:,None]*.45; P=np.zeros((len(xx),3,3)); P[:,0]=np.c_[xx,yy,zz-.02]; P[:,1]=np.c_[xx+yt[:,0]*.35,yy+yt[:,1]*.35,zz+L*.6]; P[:,2]=np.c_[xx+yt[:,0],yy+yt[:,1],zz+L]; c=np.array(lin('#8a8a3a'))*r.random((len(xx),1))+np.array(lin('#c9a85a'))*r.random((len(xx),1))*.6+.01; g=teller('cim',P,.0032,c,par=R,uc=.1)
    for i in range(46): y=10+110*(i/46)**1.4+random.Random(i).uniform(-2,2); sx=1 if i%2 else -1; x=yolx(y)+sx*(2.5+random.Random(i+9).uniform(0,.8)+(random.Random(i+5).random()<.4)*random.Random(i+3).uniform(4,26)); (servi if y<45 else cypress)(R,(x,y,yer(x,y)-.1),random.Random(i).uniform(4.2,7.5),i)
    b,mn=kisi(R,(0,0,0),pi,kaf='#7a5a34',turb='#e9e0cc',sash='#9a3a24',skin='#6b4128'); z=Zurafa(R,kil=150000); gunes((.16,1,.17),4.6,'#ffc07a',.03); alan((-4,-5,5),(0,3,2),620,'#9cbcff',4)
    def up(t):
        y=2.3+1.02*t; ph=t*.72+.1; x=yolx(y); z.at(t,(x,y,yer(x,y)),pi,None,(.04,.05*math.sin(t*1.4)),(.05,.18*math.sin(t*.9),0),yuru=ph,kulak=(.4*kirp(t,.7,2.2),.4*kirp(t,1.5,3.1)))
        by=y-.35; b.location=(x-1.05,by,.86+yer(x-1.05,by)); b['z0']=b.location.z; adim(mn,b,t*.95); kam(cam,(-.35,-4.2+.55*t,1.02),(.05,4.5,2.02),35,(x,y,2.2),3.2,t,3)
    return up
# ---------------------------------------------------------------- 4 yağmur ve sarı yağmurluk
def _sis_ust(N,L,mx,k,ust):   # sis yukarı doğru dağılır
    if not ust: return
    tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sp.inputs[0]); m=N.new('ShaderNodeMapRange'); m.interpolation_type='SMOOTHSTEP'; m.inputs[1].default_value=ust*.15; m.inputs[2].default_value=ust; m.inputs[3].default_value=k; m.inputs[4].default_value=0; L.new(sp.outputs[2],m.inputs[0]); L.new(m.outputs[0],mx.inputs[0])
def sis(par,y,col,k,w=200,h=140,ust=None): 
    m=bpy.data.materials.new('sis'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(col),1); tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=k; _sis_ust(N,L,mx,k,ust); L.new(tr.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; q=mesh('sis',[(-w,y,-3),(w,y,-3),(w,y,h),(-w,y,h)],[(0,1,2,3)],m,par,smooth=False); q.visible_shadow=q.visible_diffuse=q.visible_glossy=False; return q
def s4(sc,cam,D):
    R=empty('root'); gok(sc,'kloofendal_overcast_puresky',.30,1.06,(.62,.76,1.0),sahne=.42); cm=pbr('camur','brown_mud_dry',2.4,.50,.05,.55,islak=1.0,sat=.8); n,q=90,150; vs=[]
    f=lambda x,y:.10*MN.noise(V((x*.9,y*.55,2)))+.05*MN.noise(V((x*2.6,y*1.8,5)))+.5*max(0,(abs(x)-2.6)/3)-(.05 if .5<abs(x)<.85 else 0)
    for j in range(q):
        y=-10+60*(j/(q-1))**1.5; w=4+.42*(y+10); [vs.append((w*(-1+2*i/(n-1)),y,f(w*(-1+2*i/(n-1)),y))) for i in range(n)]
    mesh('yer',vs,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(q-1) for i in range(n-1)],cm,R); su=mesh('su',[(-9,-10,-.030),(9,-10,-.030),(9,40,-.030),(-9,40,-.030)],[(0,1,2,3)],mat('birikinti','#16202a',.04,bump=.12,bs=9),R,smooth=False)
    r=np.random.default_rng(3); N_=26000; yy=-9+34*r.random(N_); xx=r.choice((-1,1),N_)*r.uniform(1.9,8,N_); L=r.uniform(.10,.34,N_); zz=np.array([f(a,b) for a,b in zip(xx,yy)]); P=np.zeros((N_,3,3)); a=r.uniform(0,6.28,N_); P[:,0]=np.c_[xx,yy,zz-.02]; P[:,1]=np.c_[xx+np.cos(a)*L*.2,yy+np.sin(a)*L*.2,zz+L*.6]; P[:,2]=np.c_[xx+np.cos(a)*L*.6,yy+np.sin(a)*L*.6,zz+L*.8]; teller('cim',P,.0035,np.array(lin('#4d5a2c'))*r.uniform(.5,1.3,(N_,1)),par=R,uc=.1)
    for i in range(18): y=6+i*2.3; sx=1 if i%2 else -1; servi(R,(sx*(3.1+random.Random(i).uniform(0,.6)),y,0),random.Random(i).uniform(6,9),i)
    [sis(R,y,'#6b8299',k) for y,k in((5,.10),(9,.14),(14,.18),(21,.24),(30,.30))]
    z=Zurafa(R,kil=150000); z.at(0); z.yagmurluk(); b,mn=kisi(R,(0,0,0),0,kaf='#7a5a34',turb='#d9cfb8',sash='#7a3426',skin='#6b4128'); F,an=fener(R,(0,0,0),1.15,60); ya=Yagmur((-3.2,3.2),(-4.2,8),(-.1,5.6),1500,.36,guc=.60)
    alan((4.5,3.5,6.0),(0,-2,2.6),420,'#a9c6ff',3.0); alan((-4.0,-9.5,4.5),(0,-3,2.4),110,'#9db8e8',4.0)
    def up(t):
        y=1.1-1.02*t; ph=t*.72+.3; x=.32; z.at(t,(x,y,.02),.16,None,(.12,.05*math.sin(t*1.6)),(.10+.03*math.sin(t*2),-.22+.16*math.sin(t*1.1),.05*math.sin(t*1.7)),(-.25,.10),kapak=max(.26,kirp(t,.9,2.6)),yuru=ph,kulak=(-.5+.3*kirp(t,1.3),-.5+.3*kirp(t,2.0)),ruz=.8)
        b.location=(x-.98,y-.70,.87); b.rotation_euler.z=-.10; b['z0']=.87; adim(mn,b,t*.95,sag=False); mn.head.o.rotation_euler=(.16,0,.15); W=(-.33,-.36,.42+.012*math.sin(t*6)); mn.arm(-1,W,(0,-.6,-.2),(0,0,1),1.0); mn.head.blink(max(.30,kirp(t,1.6))); bpy.context.view_layer.update()
        F.location=mn.t.matrix_world@V((-.33,-.43,.40)); F.rotation_euler=(.12*math.sin(t*5.9),.08*math.sin(t*3),0); an(t); ya.dy=y; ya.at(t); kam(cam,(-.42+.05*t,y-7.0,1.72),(-.10,y-.7,2.36),35,(.2,y-1.2,2.8),2.6,t,4,1.1)
    return up
# ---------------------------------------------------------------- 5 Paris: kalabalığın üstünden
def kopya(o,par,loc,rot,s=1):
    e=empty('kp',par,loc); e.rotation_euler.z=rot; e.scale=(s,)*3
    def go(a,p):
        c=a.copy(); bpy.context.scene.collection.objects.link(c); c.parent=p; c.matrix_basis=a.matrix_basis.copy(); [go(k,c) for k in a.children]; return c
    k=go(o,e); k.location=(0,0,o.location.z); k.rotation_euler=(0,0,0); return e
def bina(par,x,y,w,h,yon,seed):
    r=random.Random(seed); e=empty('bina',par,(x,y,0)); e.rotation_euler.z=yon; sv=pbr('sivab%d'%(seed%3),'clay_plaster',3.2,(1.0,.88,.95)[seed%3],.01,.85,tint=('#e6cfa6','#d9bf98','#e9d9bd')[seed%3]); ta=pbr('taskat','white_sandstone_blocks_02',2.2,.75,.02,.8); ka=mat('arduvaz','#39424e',.5,var=.25,vs=3,bump=.4,bs=14); ah=[mat('kepenk%d'%i,c,.7,var=.2,vs=9,bump=.3) for i,c in enumerate(('#4d6457','#6a5038','#46566a'))][seed%3]; cm=[glow('pencere','#ffa64a',1.15),mat('camk','#1b2530',.08,coat=.6)]
    box((0,2,h/2),(w,4,h),sv,e); box((0,1.98,1.35),(w+.02,4.02,2.7),ta,e); box((0,1.9,2.78),(w+.1,4.3,.16),ta,e,bev=.03); box((0,1.9,h),(w+.15,4.5,.22),ta,e,bev=.04); mesh('cati',[(-w/2,-.05,h),(w/2,-.05,h),(w/2,.9,h+1.9),(-w/2,.9,h+1.9),(-w/2,4,h+2),(w/2,4,h+2)],[(0,1,2,3),(3,2,5,4)],ka,e,smooth=False); n=max(2,int(w/1.55))
    for k in range(n):
        X=-w/2+w*(k+.5)/n; box((X,-.02,1.2),(.95,.10,2.2),mat('kapik','#3a2415',.6,var=.3,vs=6),e); box((X,-.05,1.45),(.72,.10,1.1),cm[0 if r.random()<.7 else 1],e)
        for z in np.arange(3.9,h-.7,1.95): isikli=r.random()<.38; box((X,-.03,z),(.78,.10,1.35),cm[0 if isikli else 1],e); [box((X+q,-.085,z),(.04,.03,1.35),ta,e) for q in(-.39,0,.39)]; [box((X,-.085,z+q),(.80,.03,.04),ta,e) for q in(-.67,-.1,.25,.67)]; box((X,-.10,z-.74),(1.0,.24,.09),ta,e,bev=.01); [box((X+q*.62,-.07,z),(.38,.05,1.38),ah,e,(0,0,q*.12)) for q in(-1,1)]
        box((X,.35,h+.75),(.8,.7,1.1),ta,e); box((X,-.01,h+.75),(.55,.04,.8),cm[0 if r.random()<.5 else 1],e)
def s5(sc,cam,D):
    R=empty('root'); gok(sc,'qwantani_sunset_puresky',.34,.94+.55,(1.0,.86,.76),sahne=.42); box((0,14,-.05),(16,60,.1),pbr('arnavut','cobblestone_floor_04',2.4,.7,.03,.6,islak=.3),R); r=random.Random(6); y=-3.0; i=0
    while y<40:
        w=r.uniform(4.2,6.0); bina(R,-3.9,y+w/2,w,r.uniform(9.5,12.5),pi/2+0,i); bina(R,3.9,y+w/2,w,r.uniform(9.5,12.5),-pi/2,i+1); y+=w; i+=2
    [bina(R,x,42,5,11,0,i+x) for x in(-5,0,5)]
    T=[('silindir','#2a2f3a','#1a1a1a',.0),('bone','#7a3f4a','#d9b878',.0),('silindir','#4a3626','#1a1a1a',.0),('bone','#3f5a6a','#c9a06a',.0),('silindir','#35443a','#1a1a1a',.0),('bone','#b08a4a','#e3c890',.0)]; K=[]
    for j,(sc_,kf,tb,_) in enumerate(T):
        b,m=kisi(R,(0,-40-j*2,0),pi,kaf=kf,turb=tb,sash=('#c9443a','#4a6ab0','#d9a441')[j%3],hair=('#2a180f','#5a3a1c','#1c120c')[j%3],sac=sc_,skin='#d6a27c'); [setattr(o,'hide_render',True) for o in m.head.o.children if o.name.split('.')[0] in('mus','beard')]
        if j in(0,3,4): m.arm(1,(.30,-.10,.98),(.1,-.1,1),(0,-1,0),.12); m.arm(-1,(-.27,-.05,.03),(0,-.3,-1),(-1,0,0),.4)
        elif j==1: m.arm(-1,(-.28,-.12,.96),(-.1,-.1,1),(0,-1,0),.12); m.arm(1,(.26,-.05,.03),(0,-.3,-1),(1,0,0),.4)
        else: [m.arm(sx,(sx*.27,-.05,.03),(0,-.3,-1),(sx,0,0),.4) for sx in(-1,1)]
        K.append(b)
    H=[]; r=random.Random(12)
    for row,(yy,n,x0) in enumerate(((-1.55,4,1.25),(-.75,5,1.7),(.1,6,2.1),(1.0,6,2.3))):
        for i in range(n): x=-x0+2*x0*(i+.5)/n+r.uniform(-.09,.09); e=kopya(K[r.randrange(6)],R,(x,yy+r.uniform(-.12,.12),0),pi+(-x*.12)+r.uniform(-.12,.12),r.uniform(.90,1.02)); e['p']=r.random()*6; e['a']=r.uniform(.5,1.4); H.append(e)
    for i in range(34): sx=1 if i%2 else -1; yy=2+i*.52; x=sx*r.uniform(2.0,3.3); e=kopya(K[r.randrange(6)],R,(x,yy,0),(pi/2 if sx<0 else -pi/2)+r.uniform(-.4,.4)+pi*0,r.uniform(.9,1.02)); e['p']=r.random()*6; e['a']=r.uniform(.5,1.4); H.append(e)
    z=Zurafa(R,kil=150000); b,mn=kisi(R,(0,0,0),0,kaf='#7a5a34',turb='#e9e0cc',sash='#9a3a24',skin='#6b4128'); gunes((-.45,1,.50),3.0,'#ffb066',.03); alan((3,-4,5.5),(0,6,2.5),260,'#a9c0ff',3); alan((-2.8,4,6.0),(0,7,3),260,'#ffcf96',2)
    def up(t):
        y=7.3-1.02*t; z.at(t,(0,y,0),.0,None,(.02,.06*math.sin(t*1.3)),(.12,.30*math.sin(t*1.25+.3),.04*math.sin(t*1.6)),(.30*math.sin(t*1.25+.6),.10),kapak=kirp(t,.8,2.4),yuru=t*.72,kulak=(.5*kirp(t,.5,1.8),.5*kirp(t,1.2,2.7)))
        b.location=(-1.0,y-.3,.86); b['z0']=.86; adim(mn,b,t*.95)
        for e in H: s_=math.sin(t*(3.4*e['a'])+e['p']); e.location.z=.022*abs(s_); e.rotation_euler.y=.030*s_; e.rotation_euler.x=.02*math.sin(t*2.1+e['p'])
        kam(cam,(-.12+.06*t,-4.6+.16*t,lerp(1.86,2.16,ease(t/D))),(.0,5,2.62),35,(0,y-.8,3.4),2.2,t,5)
    return up
# ---------------------------------------------------------------- 6 kralın eli ve gül yaprakları
def yaprak(m,par,s=.026):
    vs=[(s*(1-.15*b*b)*a*math.sqrt(max(0,1-(b*.9)**2))*1.0,s*b*1.1,s*.35*(a*a+.6*b*b)) for b in[-1+2*j/7 for j in range(8)] for a in[-1+2*i/7 for i in range(8)]]; return mesh('gul',vs,[(j*8+i,j*8+i+1,(j+1)*8+i+1,(j+1)*8+i) for j in range(7) for i in range(7)],m,par)
def s6(sc,cam,D):
    R=empty('root'); gok(sc,'kloofendal_48d_partly_cloudy_puresky',.95,2.4,(1.0,.94,.86)); z=Zurafa(R,kil=230000); LOC=(1.55,1.10,0); YON=-1.28; B0=(1.30,0); BS=(-.62,0,0)
    z.at(0,LOC,YON,None,B0,BS); bpy.context.view_layer.update(); mz=z.o.matrix_world@z.B['head']@(H0+V((0,-.49,-.13))*KB); C=V(mz)+V((.04,-.02,.12))
    # çiçekli bahçe: yumuşak fon
    r=np.random.default_rng(4); yes=pbr('cali','forrest_ground_01',1.2,.7,.05,.9,tint='#8fb05a'); box((0,10,C.z-2.0),(40,30,.1),yes,R)
    for i in range(20): a=r.uniform(-4.2,4.2); yy=r.uniform(3.6,7); sph((a,yy,C.z-1.35+r.uniform(-.2,.5)),(r.uniform(.6,1.1),.7,r.uniform(.55,1.0)),mat('calim%d'%(i%3),('#3f5c26','#55702f','#2f4a22')[i%3],.9,var=.5,vs=5,bump=1,bs=9),R)
    N_=1500; p=np.c_[r.uniform(-4.2,4.2,N_),r.uniform(2.8,5.5,N_),C.z+r.uniform(-1.6,.0,N_)]; P=np.stack([p,p+[0,0,.03],p+[0,0,.06]],1); teller('cicek',P,.020,np.array([lin(c) for c in('#d9506a','#f2c0c8','#f7efe6')])[r.integers(0,3,N_)],par=R,uc=.7)
    # kralın eli: lacivert kadife kol, sırma, dantel
    k=mat('kralkol','#16264f',.75,var=.15,vs=8,bump=.2,bs=60,sheen=.7); s_=mat('sirma','#e0b04a',.28,.9,bump=.6,bs=70); dn=mat('dantel','#f7f1e4',.85,bump=.5,bs=90); el=empty('el',R); dv=V((1,.16,-.02)).normalized(); W=V((-.21,.0,-.035)); sk=mat('elderi','#dfae8a',.5,var=.08,vs=9,sub=.2)
    mesh('ek',*hand(None,W,dv,(0,.10,-1),1,(.22,.18,.18,.26,.25),k=1.42),sk,el); mesh('kl',*tube([W-dv*.075,W-dv*.35+V((0,0,-.05)),W-dv*.95+V((0,0,-.28))],[.082,.098,.13],36,26,fold=.03),k,el); [mesh('sr',*tube([W-dv*a+V((0,0,-.05*(a-.075)/.28)),W-dv*(a+.022)+V((0,0,-.05*(a-.053)/.28))],[.088+.03*a]*2,36,2),s_,el) for a in(.085,.135,.24)]
    [sph(tuple(W-dv*.19+V((0,.09*math.sin(q),.09*math.cos(q)-.02))),(.012,.012,.012),s_,el,seg=12) for q in[2*pi*i/12 for i in range(12)]]; mesh('dt',*tube([W-dv*.075,W-dv*.045,W-dv*.012],[.060,.072,.080],80,6,fold=0),dn,el)
    gm=mat('gulm','#c9203e',.55,var=.25,vs=30,sub=.25,sheen=.4); gm2=mat('gulm2','#e0506a',.55,var=.2,vs=30,sub=.25,sheen=.4); rr=random.Random(3); G=[]
    for i in range(20): g=yaprak(gm if i%3 else gm2,el,rr.uniform(.020,.028)); g.location=W+dv*(.125+rr.uniform(-.05,.05))+V((0,rr.uniform(-.040,.040),.022+.0032*i)); g.rotation_euler=(rr.uniform(-.6,.6),rr.uniform(-.6,.6),rr.uniform(0,6)); g['q']=rr.random(); g['h']=list(g.location); G.append(g)
    gunes((-.45,-.25,.75),3.2,'#ffdca8',.03); alan((C.x+1.6,2.2,C.z+1.6),tuple(C),70,'#ffd9a0',.8); alan((C.x-2,-3,C.z+.6),tuple(C),70,'#cfe0ff',2.4)
    agz=lambda:z.o.matrix_basis@z.B['head']@(H0+V((0,-.49,-.13))*KB)
    def up(t,t0=1):
        u=ease(t/1.0); q=max(0,t-.95); ne=-.95*u+.30*math.sin(2*pi*1.5*q)*min(1,q/.3); d=.5+.5*math.sin(2*pi*1.15*q-pi/2) if q>0 else 0; z.at(t,LOC,YON,None,(B0[0]-.16*(1-u)+.008*ne,0),(BS[0]+.05*(1-u)+.022*ne,0,.02*math.sin(t*1.8)),(.12,.30),kapak=max(.22,kirp(t,.55,2.3)),kulak=(.4*kirp(t,.8,2.0),.4*kirp(t,1.4)),dil=0)
        if t0 is None: return agz()
        el.location=agz()+O+V((-.05*(1-u)+.003*math.sin(t*1.7),0,-.06*(1-u)+.005*math.sin(2*pi*1.5*q)*min(1,q/.3)-.003))   # el ağzı izler: iç içe geçmez
        for g in G:
            a=(t-1.0-g['q']*2.6)/.34; g.scale=(1-ease(a),)*3; g.location=mixv(g['h'],tuple(W+dv*.22+V((0,0,.12))),ease(a))
        kam(cam,(C.x-.09+.05*t,C.y-2.55+.10*t,C.z+.34),(C.x-.03,C.y,C.z+.19),39,(C.x+.10,C.y-.10,C.z+.12),1.1,t,6,.6)
    O=C+V((.010*math.sin(1.65*1.7),.006*math.sin(1.65*2.1),.008*math.sin(1.65*1.3)))-up(1.65,None)
    return up
# ---------------------------------------------------------------- 7 gece, ay, pencere
def s7(sc,cam,D):
    R=empty('root'); gok(sc,'qwantani_dusk_2_puresky',.055,2.2,(.30,.50,1.0),sahne=.05); du=pbr('ahirduvar','white_sandstone_blocks_02',2.4,.50,.03,.85,tint='#d9d2c4'); ah=pbr('kiris','old_planks_02',1.5,.5,.012,.7); Y=2.9; wx,wz,ww=.62,3.05,.74   # kemerli pencere
    A=[(wx+ww*math.cos(a),wz+.75+ww*math.sin(a)) for a in[pi*i/20 for i in range(21)]]; ic=[(wx+ww,wz-.85)]+A+[(wx-ww,wz-.85)]
    for y0,y1 in((Y,Y+.38),):
        O=[(3.4,-.1),(3.4,5.6),(-3.4,5.6),(-3.4,-.1)]; n=len(ic); vs=[(x,y0,z) for x,z in ic]+[(x,y1,z) for x,z in ic]; fs=[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[(n-1,0,n,2*n-1)]; mesh('pr',vs,fs,du,R,smooth=False)
        for a,b in((-3.4,wx-ww),(wx+ww,3.4)): box(((a+b)/2,y0+.0+.19,2.75),(b-a,.38,5.7),du,R)
        box((wx,Y+.19,(wz-.85)/2),(2*ww,.38,wz-.85),du,R); top=wz+.75; m_=[(x,z) for x,z in A]; vs=[(x,Y,z) for x,z in m_]+[(x,Y,5.6) for x,z in m_]; mesh('ust',vs,[(i,i+1,len(m_)+i+1,len(m_)+i) for i in range(len(m_)-1)],du,R,smooth=False)
    box((wx,Y+.05,wz-.83),(1.7,.62,.10),ah,R,bev=.01); [box((x,Y+.18,wz+.3),(.035,.05,2.4),mat('ferforje','#2a221c',.5,.7),R) for x in(wx-.24,wx+.24)]; box((wx,Y+.18,wz+.55),(1.44,.05,.04),mat('ferforje','#2a221c',.5,.7),R)
    box((0,0,5.62),(7,8,.12),ah,R); box((-2.25,.5,2.5),(.2,8,6),du,R); box((2.6,.5,2.5),(.2,8,6),du,R); box((0,0,-.05),(8,10,.1),pbr('ahiryer','dirt_floor',2,.6,.02,.9),R); saman(R,(-2.1,2.4),(-3,2.8),0,17000,yigin=(-1.4,1.8,1.1,.6)); [box((0,y,5.0),(6,.2,.24),ah,R) for y in(-1.4,.6,2.4)]; model('wooden_bucket_01',R,(1.55,1.7,0),1.25,.4); model('wicker_basket_01',R,(-1.35,.35,0),1.5,.5)
    d=V((2.75,22,7.9)); sph(tuple(d),.95,glow('ayd','#fff3da',3.0),R,seg=40); hal=mesh('hale',*lathe([(3.6,0),(.01,0)],48,cap=False),None,R); hal.location=d+V((0,1.5,0)); hal.rotation_euler=(pi/2,0,0); mh=bpy.data.materials.new('halem'); mh.use_nodes=True; N=mh.node_tree.nodes; L=mh.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin('#bcd2ff'),1); tr=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); tc=N.new('ShaderNodeTexCoord'); ln=N.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; L.new(tc.outputs['Object'],ln.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=.9; mr.inputs[2].default_value=3.5; mr.inputs[3].default_value=.42; mr.inputs[4].default_value=0; L.new(ln.outputs['Value'],mr.inputs[0]); L.new(mr.outputs[0],e.inputs[1]); L.new(tr.outputs[0],ad.inputs[0]); L.new(e.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],o.inputs[0]); mh.cycles.emission_sampling='NONE'; hal.data.materials.append(mh)
    s=gunes((d-V((wx,Y,wz+.2))).normalized()+V((0,0,.12)),5.0,'#a9c6ff',.02); alan((wx,Y+.6,wz+.5),(-.2,-1,1.6),120,'#9cc0ff',1.3,1.8,120); halat(R,(-1.05,-.55,2.55),(-1.05,-1.4,4.95),.010,0); alan((-1.5,-4.2,3.4),(0,.6,2.4),45,'#7f9fe0',3); alan((2.2,2.2,4.2),(-.4,.4,2.8),90,'#9cc0ff',1.2); fk=empty('fk',R,(-1.05,-.55,2.55)); F,an=fener(fk,(0.12,0,0),1.2,85); z=Zurafa(R,kil=180000)
    def up(t):
        u=ease((t-1.2)/1.8); z.at(t,(-.62,.75,0),pi-.98,None,(.02+.10*u,.0),(-.10+.36*u,-.25*(1-u),0),(-.30,-.15+.35*u),kapak=max(.15+.30*u,kirp(t,.9,2.7)),kulak=(.15-.6*u+.3*kirp(t,.6),.15-.6*u+.3*kirp(t,1.5))); an(t); kam(cam,(-.30+.10*ease(t/D),-5.9+.5*ease(t/D),2.05),(.06,1,2.78),35,(.1,1.0,3.0),2.8,t,7)
    return up
# ---------------------------------------------------------------- 8 göz: içinde Afrika
def savan(par):   # yansıma panosu: gün batımı + akasya siluetleri
    m=bpy.data.materials.new('savan'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sp.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[2].default_value=2.6; L.new(sp.outputs[2],mr.inputs[0]); cr=N.new('ShaderNodeValToRGB'); q=cr.color_ramp.elements; q[0].position=0; q[0].color=(1,.20,.02,1); q[1].position=1; q[1].color=(.25,.10,.20,1); x=q.new(.35); x.color=(1,.42,.06,1); L.new(mr.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],e.inputs[0]); e.inputs[1].default_value=2.6; L.new(e.outputs[0],o.inputs[0]); return m
def s8(sc,cam,D):
    R=empty('root'); gok(sc,duz='#10182a',guc=.35); z=Zurafa(R,kil=330000); z.at(0,(0,0,0),0); eye=z.eyes[1][0]; cor=mat('kornea','#000000',.0); nt=cor.node_tree; N=nt.nodes; L=nt.links; o=N['Material Output']; tr=N.new('ShaderNodeBsdfTransparent'); gl=N.new('ShaderNodeBsdfAnisotropic') if 0 else N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.015; mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.34; L.new(tr.outputs[0],mx.inputs[1]); L.new(gl.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); K=sph((0,-.0045,0),.0632,cor,eye,seg=64); K.visible_shadow=False
    for c in list(eye.children_recursive):
        if c.data and c.data.materials and c.data.materials[0].name.startswith('zspec'): c.hide_render=True
    bpy.context.view_layer.update(); E=eye.matrix_world.translation.copy(); n=(eye.matrix_world.to_3x3()@V((0,-1,0))).normalized(); yan=V((0,0,1)).cross(n).normalized(); S=empty('sv',R); S.matrix_basis=Matrix.Translation(E+n*3.1+V((0,0,.25)))@(Matrix((yan,n,V((0,0,1)))).transposed()).to_4x4(); m=savan(S); w=4.2
    P=mesh('pano',[(-w,.6,-1.0),(w,.6,-1.0),(w,.6,3.6),(-w,.6,3.6)],[(0,1,2,3)],m,S,smooth=False); bl=mat('silu','#050302',1); si=[]; G=mesh('gz',*lathe([(.34,0),(.001,.0)],40,cap=False),glow('gnsm','#ffe2a0',9),S); G.location=(.35,.5,-.42); G.rotation_euler=(pi/2,0,0); box((0,.35,-2.0),(2*w,.05,2.62),bl,S)
    def akasya(x,h,k): 
        mesh('gv',*tube([(x,.4,-.8),(x+.04*k,.4,-.8+h*.5),(x-.03*k,.4,-.8+h*.8)],[.05*k,.035*k,.025*k],8),bl,S); [mesh('dl',*tube([(x+.03*k,.4,-.8+h*.5),(x+q*k,.4,-.8+h*.95)],[.028*k,.012*k],6),bl,S) for q in(-.5,-.25,.28,.55)]; [sph((x+q*k,.4,-.8+h*(1+zq)),(.42*k,.05,.10*k),bl,S,seg=16) for q,zq in((-.45,0),(.1,.10),(.55,.02))]
    akasya(-.85,1.25,1.1); akasya(1.35,.85,.7); zs=empty('kz',S,(-.1,.4,-.72)); 
    [mesh('kl',*tube([(x*.1,0,0),(x*.1,0,.30)],.016,6),bl,zs) for x in(-1.2,-.8,.7,1.1)]; sph((0,0,.36),(.17,.03,.09),bl,zs,seg=16); mesh('by',*tube([(.12,0,.38),(.24,0,.66),(.27,0,.76)],[.045,.03,.03],8),bl,zs); sph((.32,0,.77),(.07,.02,.035),bl,zs,seg=14)
    key=alan(tuple(E+n*1.1+V((-.7,-.2,.9))),tuple(E),15,'#ffbe80',.5); alan(tuple(E+V((1.3,.6,.7))),tuple(E),20,'#7fa8ff',.6); gz=mat('gozyasi','#e8f2ff',.02,coat=1); [setattr(c,'visible_camera',False) for c in S.children_recursive]
    def up(t):
        k=max(.10+.10*ease(t/D),kirp(t,.85)*1.0); z.at(t,(0,0,0),0,None,(0,0),(.02*math.sin(t*1.1),0,.012*math.sin(t*.9)),(.28+.02*math.sin(t*3),.02),kapak=k,kulak=(0,0)); zs.location.x=-.35+.13*t; bpy.context.view_layer.update(); e=eye.matrix_world.translation; u=ease(t/D); kam(cam,e+n*lerp(1.02,.72,u)+V((.10,-.12,.02)),e+V((-.012,0,-.006)),50,e+n*.05,4.0,t,8,.22)
    return up
ALL=dict(s0=s0,s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6,s7=s7,s8=s8); SPP0=dict(s1=10,s7=10)
def go(name,D,times,scale,spp,out,step=None):
    sc,cam=start(spp,scale); up=ALL[name](sc,cam,D); up(0); sc.view_settings.exposure=.45; look.malzeme(); look.rest_tamam(); im=sc.render.image_settings; im.file_format='PNG'; im.compression=15
    [setattr(m.cycles,'emission_sampling','NONE') for m in bpy.data.materials]; [setattr(o,'visible_camera',False) for o in sc.objects if o.type=='LIGHT']; sc.cycles.transparent_max_bounces=14
    for i,t in times:
        fn=f'{out}{i:04d}.png'
        if os.path.exists(fn): continue
        a=time.time(); up(t); tp=out+'tmp%d.png'%os.getpid(); sc.render.filepath=tp; bpy.ops.render.render(write_still=True); os.rename(tp,fn); print('T',name,i,round(time.time()-a,1),flush=True)
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
