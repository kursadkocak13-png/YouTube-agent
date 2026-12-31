# kit.py — film sahne kiti: PBR doku, gökyüzü, dalgalı deniz, yağmur, güverte, saman/ot, hazır CC0 modeller, insanlar
from zurafa import *; from lib3 import _M; import look, os
import at as AT, croc as CR
from actor import hand,Man,mats
from env import cypress
D_='/home/user/animasyon/doku/'
look.K.update(musamba=('rough_linen',.42,.9,.35,.0022,{}),mustrim=('brown_leather',.6,1,.5,.003,{}))
def pbr(name,tex,size=1.5,koyu=1.0,h=.012,rough=None,islak=0,tint=None,sat=1):   # kutu izdüşümlü renk + pürüz + kabartma
    if name in _M: return _M[name]
    m=mat(name,'#888888',.7); nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size,)*3; L.new(tc.outputs['Object'],mp.inputs[0])
    def im(f,c):
        i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(D_+f,check_existing=True); i.image.colorspace_settings.name=c; i.projection='BOX'; i.projection_blend=.2; L.new(mp.outputs[0],i.inputs[0]); return i
    a=im(tex+'_d.jpg','sRGB'); hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=koyu; L.new(a.outputs[0],hs.inputs['Color']); o=hs.outputs[0]
    if tint: mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*lin(tint),1); L.new(o,mx.inputs[6]); o=mx.outputs[2]
    L.new(o,b.inputs['Base Color']); p=im(tex+'_p.png','Non-Color'); sp=N.new('ShaderNodeSeparateColor'); L.new(p.outputs[0],sp.inputs[0]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=h; L.new(sp.outputs[2],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    mr=N.new('ShaderNodeMapRange'); r0=rough if rough is not None else .7; mr.inputs[3].default_value=max(.05,r0-.22-islak*.35); mr.inputs[4].default_value=min(1,r0+.22-islak*.30); L.new(sp.outputs[1],mr.inputs[0]); L.new(mr.outputs[0],b.inputs['Roughness']); return m
def gok(sc,hdr=None,guc=1.0,don=0,tint=(1,1,1),duz=None,sahne=None):   # sahne: kamera dışına verilen güç
    w=bpy.data.worlds.new('gok'); sc.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; bg=N['Background']
    if hdr:
        e=N.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(D_+hdr+'.hdr',check_existing=True); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value[2]=don; L.new(tc.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],e.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*tint,1); L.new(e.outputs[0],mx.inputs[6]); L.new(mx.outputs[2],bg.inputs[0])
    else: bg.inputs[0].default_value=(*(lin(duz) if isinstance(duz,str) else duz),1)
    if sahne is None: bg.inputs[1].default_value=guc
    else: lp=N.new('ShaderNodeLightPath'); m=N.new('ShaderNodeMapRange'); m.inputs[3].default_value=sahne; m.inputs[4].default_value=guc; L.new(lp.outputs['Is Camera Ray'],m.inputs[0]); L.new(m.outputs[0],bg.inputs[1])
class Deniz:
    def __init__(s,par=None,x=(-60,60),y=(-6,150),n=(150,190),z=0,amp=1.0,renk='#0a2733',kopuk=1.0,seed=2,yon=.4):
        r=np.random.default_rng(seed); s.W=[(2*pi/l,a*amp,yon+r.normal(0,.5),r.uniform(0,6.28)) for l,a in((38,.85),(24,.55),(15,.36),(9.5,.22),(6,.13),(3.7,.075),(2.3,.042),(1.45,.024))]; s.z=z
        u=np.linspace(0,1,n[1])**1.9; Y=y[0]+(y[1]-y[0])*u; X=np.linspace(-1,1,n[0]); s.g=np.stack([(X[None]*(np.abs(x[0])*(.10+.90*u[:,None]))).ravel(),np.repeat(Y,n[0])],1); k=n[0]
        F=[(j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i) for j in range(n[1]-1) for i in range(k-1)]
        m=mat('deniz',renk,.10); nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; b.inputs['IOR'].default_value=1.33; at=N.new('ShaderNodeAttribute'); at.attribute_name='kopuk'; tc=N.new('ShaderNodeTexCoord'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.6; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=.72; L.new(tc.outputs['Object'],no.inputs[0]); s.no=no
        ma=N.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; L.new(at.outputs['Fac'],ma.inputs[0]); ma.inputs[1].default_value=1.25*kopuk; mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.62; mr.inputs[2].default_value=.95; L.new(no.outputs[0],ma.inputs[2]); sb=N.new('ShaderNodeMath'); sb.operation='SUBTRACT'; sb.inputs[1].default_value=.10; L.new(ma.outputs[0],sb.inputs[0]); L.new(sb.outputs[0],mr.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*lin(renk),1); mx.inputs[7].default_value=(.55,.62,.64,1); L.new(mr.outputs[0],mx.inputs[0]); L.new(mx.outputs[2],b.inputs['Base Color']); r2=N.new('ShaderNodeMapRange'); r2.inputs[3].default_value=.09; r2.inputs[4].default_value=.75; L.new(mr.outputs[0],r2.inputs[0]); L.new(r2.outputs[0],b.inputs['Roughness'])
        n2=N.new('ShaderNodeTexNoise'); n2.noise_dimensions='4D'; n2.inputs['Scale'].default_value=2.4; n2.inputs['Detail'].default_value=6; L.new(tc.outputs['Object'],n2.inputs['Vector']); s.n2=n2; bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.16*min(1,amp+.25); L.new(n2.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
        s.o=mesh('deniz',np.c_[s.g,np.zeros(len(s.g))],F,m,par); s.o.data.attributes.new('kopuk','FLOAT','POINT'); s.at(0)
    def yuk(s,x,y,t):
        z=0
        for k,a,d,p in s.W: z=z+a*np.sin(k*(x*np.cos(d)+y*np.sin(d))-np.sqrt(9.81*k)*t+p)
        return z
    def at(s,t):
        x,y=s.g.T; X=x.copy(); Y=y.copy(); Z=np.full(len(x),float(s.z)); J=0
        for k,a,d,p in s.W: f=k*(x*np.cos(d)+y*np.sin(d))-np.sqrt(9.81*k)*t+p; Z+=a*np.sin(f); q=.75*a*np.cos(f); X+=q*np.cos(d); Y+=q*np.sin(d); J=J+k*a*np.sin(f)
        d=s.o.data; d.vertices.foreach_set('co',np.stack([X,Y,Z],1).astype('f').ravel()); d.attributes['kopuk'].data.foreach_set('value',np.clip((J-.32)*1.6,0,1).astype('f')); s.n2.inputs['W'].default_value=t*.55; d.update()
def teller(name,P,rad,col,m=None,par=None,uc=.15,rough=.7):   # P (n,k,3) eğri noktaları, col (n,3)
    n,k=P.shape[:2]; me=bpy.data.hair_curves.new(name); me.add_curves([k]*n); me.attributes['position'].data.foreach_set('vector',P.astype('f').ravel()); q=me.attributes.get('radius') or me.attributes.new('radius','FLOAT','POINT'); q.data.foreach_set('value',(np.linspace(1,uc,k)[None]*np.broadcast_to(rad,(n,))[:,None]).astype('f').ravel())
    if m is None:
        a=me.attributes.new('renk','FLOAT_COLOR','CURVE'); a.data.foreach_set('color',np.c_[np.broadcast_to(col,(n,3)),np.ones(n)].astype('f').ravel()); m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='renk'; nt.links.new(at.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    me.materials.append(m); o=bpy.data.objects.new(name,me); link(o,par); return o
def saman(par,x,y,z,n=5000,seed=1,yigin=None,col=('#c79a45','#8f6a2a')):
    r=np.random.default_rng(seed); c=np.c_[r.uniform(*x,n),r.uniform(*y,n),np.full(n,z)]; a=r.uniform(0,6.28,n); L=r.uniform(.06,.20,n); 
    if yigin: d=np.sqrt(((c[:,:2]-np.array(yigin[:2]))**2).sum(1)); c[:,2]+=np.clip(1-d/yigin[2],0,1)**.7*yigin[3]*r.uniform(.5,1,n)
    d=np.c_[np.cos(a),np.sin(a),r.uniform(-.10,.35,n)]; P=np.stack([c-d*L[:,None]/2,c+np.array([0,0,.012]),c+d*L[:,None]/2],1); P[:,:,2]=np.maximum(P[:,:,2],z+.002); u=r.random((n,1)); return teller('saman',P,.0022,np.array(lin(col[0]))*u+np.array(lin(col[1]))*(1-u),par=par,uc=.8)
class Yagmur:
    def __init__(s,x,y,z,n=700,boy=.42,yat=(-.16,.05),hiz=9.,seed=5,guc=.55,kal=.0022,par=None):
        r=np.random.default_rng(seed); s.q=r.random((n,4)); s.b=(x,y,z); s.d=np.array([yat[0],yat[1],-1.]); s.boy=boy; s.h=hiz; s.dy=0; m=bpy.data.materials.new('yag'); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); t=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); e.inputs[0].default_value=(.70,.82,1,1); e.inputs[1].default_value=guc; mx.inputs[0].default_value=.34; L=m.node_tree.links; L.new(t.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'
        s.o=teller('yagmur',s.P(0),kal,None,m,par,uc=.5); s.o.visible_shadow=False; s.o.visible_glossy=False; s.o.visible_diffuse=False
    def P(s,t):
        (x0,x1),(y0,y1),(z0,z1)=s.b; q=s.q; H=z1-z0; u=(q[:,2]+t*s.h*(.85+.3*q[:,3])/H)%1; p=np.c_[x0+(x1-x0)*q[:,0],y0+(y1-y0)*q[:,1]+s.dy,z1-u*H]; p+=s.d*np.array([1,1,0])*(u*H)[:,None]; return np.stack([p,p+s.d*s.boy*.5,p+s.d*s.boy],1)
    def at(s,t): s.o.data.attributes['position'].data.foreach_set('vector',s.P(t).astype('f').ravel()); s.o.data.update_tag()
def model(ad,par=None,loc=(0,0,0),s=1,rot=0):
    on=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{D_}model/{ad}/{ad}.gltf'); yeni=[o for o in bpy.data.objects if o not in on]; e=empty('md_'+ad,par,loc); e.scale=(s,)*3; e.rotation_euler.z=rot
    for o in yeni:
        if o.parent is None: o.parent=e
    return e
def fener(par,loc,s=1.0,guc=26,renk='#ffab52'):   # elde/kancada mum feneri: taban orijinde değil, askı üstte (0,0,0)
    e=empty('fener',par,loc); ir=mat('ferforje','#3a2c20',.45,.8,var=.3,vs=9,bump=.3); w=mat('fahsap','#5a3518',.6,var=.35,vs=9,bump=.4,bs=40); c=empty('fg',e,(0,0,0)); c.scale=(s,)*3
    torus((0,0,-.045),.045,.006,ir,c,(pi/2,0,0),n=28,k=8); mesh('ft',*lathe([(.012,-.09),(.045,-.115),(.100,-.165),(.104,-.18)],4,cap=True),ir,c,smooth=False).rotation_euler.z=pi/4; box((0,0,-.187),(.150,.150,.018),w,c,bev=.004); box((0,0,-.415),(.158,.158,.026),w,c,bev=.005)
    [box((a*.066,b*.066,-.30),(.014,.014,.21),w,c,bev=.003) for a in(-1,1) for b in(-1,1)]; cyl((0,0,-.402),.020,.085,mat('mum','#f0e2c0',.5,sub=.3),c,n=16); f=mesh('alev',*lathe([(.001,0),(.009,.012),(.010,.022),(.005,.042),(.0008,.058)],12),glow('alevm','#ffb04a',26),c); f.location=(0,0,-.318)
    g=bpy.data.materials.get('fcam') or bpy.data.materials.new('fcam'); g.use_nodes=True; N=g.node_tree.nodes
    if 'k' not in g: 
        g['k']=1; N.clear(); o=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*lin('#ff9a3c'),1); em.inputs[1].default_value=1.5; tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.30; g.node_tree.links.new(tr.outputs[0],mx.inputs[1]); g.node_tree.links.new(em.outputs[0],mx.inputs[2]); g.node_tree.links.new(mx.outputs[0],o.inputs[0]); g.cycles.emission_sampling='NONE'
    for a,b,sx,sy in((1,0,.002,.12),(-1,0,.002,.12),(0,1,.12,.002),(0,-1,.12,.002)): q=box((a*.066,b*.066,-.30),(sx,sy,.20),g,c); q.visible_shadow=False
    l=light('POINT',(0,0,-.29),guc,renk,.05,c); l.visible_camera=False; e['g']=guc; e['l']=l.name; f['fl']=1
    def an(t,ph=0): bpy.data.objects[e['l']].data.energy=guc*(1+.07*MN.noise(V((t*2.2+ph,0,3)))); f.scale=(1,1,1+.14*MN.noise(V((t*3+ph,5,3)))); f.rotation_euler=(.10*MN.noise(V((t*2+ph,1,1))),.10*MN.noise(V((t*2+ph,9,1))),0)
    return e,an
def halat(par,a,b,r=.016,sark=.15,n=30):
    a,b=V(a),V(b); P=[a.lerp(b,i/n)-V((0,0,sark*4*(i/n)*(1-i/n))) for i in range(n+1)]; return mesh('halat',*tube(P,r,8),mat('halatm','#8a6a42',.9,var=.3,vs=20,bump=.9,bs=120),par)
def kisi(par,loc,rot,kaf='#2d4a63',turb='#e8dcc2',sash='#a8432a',skin='#a9714b',hair='#1c120c',sac='turban',boot='#4a2614'):   # yüzü arkadan/uzaktan görünen kişi
    CR.recol(kaf=kaf,turb=turb,sash=sash,skin=skin,hair=hair,capm='#8a2a1e',boot=boot,salvar='#cfc3a5'); _M.pop('lip',None); mat('lip','#5a3026' if lin(skin)[0]<.30 else '#a65a48',.55); b,m=AT.stander(par,loc,rot)
    if sac!='turban':
        for o in list(m.head.o.children):
            if o.type=='MESH' and (o.name.startswith('cap') or (o.name.startswith('t') and o.data.materials and o.data.materials[0]==m.M['turb'])): o.hide_render=True
        H=m.head.o; sph((0,.03,.03),(.122,.115,.125),m.M['hair'],H,seg=30); sph((0,.055,-.05),(.095,.080,.080),m.M['hair'],H,seg=24)
        if sac=='bere': k=mat('bere'+turb,turb,.85,var=.2,vs=12,bump=.6,bs=70,sheen=.4); mesh('br',*lathe([(.132,.045),(.136,.075),(.130,.12),(.105,.165),(.062,.192),(.001,.20)],40,lambda a,z:(1,1.0)),k,H).location=(0,.018,0); torus((0,.018,.062),.132,.016,k,H,n=40)
        if sac=='silindir': k=mat('silindirm','#17130f',.45,var=.2,vs=9,bump=.2,sheen=.5); mesh('sl',*lathe([(.205,.075),(.21,.085),(.135,.095),(.128,.12),(.122,.24),(.138,.335),(.134,.345),(.001,.348)],44),k,H).location=(0,.014,0); mesh('sb',*lathe([(.131,.098),(.129,.13)],44,cap=False),mat('serit','#5a1f1c',.6),H).location=(0,.014,0)
        if sac=='bone':   # 1820'ler hasır başlık: arkadan dar tepe, önde geniş siper, kurdele; ensede topuz
            k=mat('hasir'+turb,turb,.8,var=.22,vs=26,bump=.8,bs=120); e=empty('bn',H,(0,.045,.105)); e.rotation_euler.x=-.55; mesh('bt',*lathe([(.108,-.03),(.106,.05),(.098,.12),(.085,.142),(.001,.146)],44),k,e); mesh('bs',*lathe([(.108,-.03),(.150,-.045),(.215,-.030),(.219,-.024),(.150,-.036),(.108,-.02)],56,lambda a,z:(1,1.0+.25*max(0,-math.sin(a))),cap=False),k,e); mesh('bk',*lathe([(.112,-.022),(.113,.022)],44,cap=False),mat('kurd'+sash,sash,.6,sheen=.4),e); [mesh('fy',*tube([(0,.112,.0),(q*.05,.135,.03),(q*.085,.125,-.005),(q*.04,.128,-.02),(0,.112,.0)],[.006,.014,.016,.012,.006],8,18,flat=.4),mat('kurd'+sash,sash,.6),e) for q in(-1,1)]; sph((0,.125,-.055),(.055,.050,.052),m.M['hair'],H,seg=20)
            sa=mat('sal'+kaf,'#c9b493' if len(kaf)%2 else '#8a4a44',.85,var=.25,vs=14,bump=.4,bs=60,sheen=.4); mesh('sl',*lathe([(.30,.20),(.292,.30),(.262,.42),(.205,.52),(.115,.585),(.10,.59)],50,lambda a,z:(1+.02*math.sin(7*a),.80+.02*math.sin(9*a)),cap=False),sa,m.t)
    return b,m
def sak(o,on): o.hide_render=not on; [setattr(c,'hide_render',not on) for c in o.children_recursive]

def servi(par,loc,h,seed=0,tel=2600):   # servi: gövde + binlerce iğne yaprak
    cypress(par,loc,h,seed); r=np.random.default_rng(seed); n=tel; z=r.random(n)**.8; R=.13*h*np.sin(np.pi*np.minimum(1,z**.62))**.9*r.uniform(.86,1.10,n); a=r.uniform(0,6.28,n); p=np.c_[R*np.cos(a),R*np.sin(a),z*h]+np.array(loc); d=np.c_[np.cos(a)*.35,np.sin(a)*.35,np.full(n,1.)]+r.normal(0,.2,(n,3)); L=h*r.uniform(.022,.05,n)[:,None]; teller('ign',np.stack([p,p+d*L*.5,p+d*L],1),.0022*h,np.array(lin('#1d3a1c'))*r.uniform(.4,1.9,(n,1)),par=par,uc=.15)
