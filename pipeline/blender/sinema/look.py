# look.py — sinematik görünüm katmanı (30-31 Ara kullanıcı yönü): doku + HDRI + yönlü yumuşak ışık + hafif hacim + 35 mm + canlı kamera
import bpy,math,os,sys,numpy as np
from mathutils import Vector as V, noise as MN
import lib3
DOKU='/home/user/animasyon/doku/'; _R={}
_eski=lib3.setmesh
def setmesh(me,vs,fs,smooth=True):   # dokular kol/kumaş hareket ederken kaymasın: ilk karedeki konum 'rest' olarak saklanır
    _eski(me,vs,fs,smooth); n=len(me.vertices); r=_R.get(me.name)
    if r is None or len(r)!=3*n: r=np.empty(3*n,'f'); me.vertices.foreach_get('co',r); _R[me.name]=r
    a=me.attributes.get('rest') or me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',r)
for m in list(sys.modules.values()):
    if getattr(m,'setmesh',None) is _eski: m.setmesh=setmesh
def kur():   # başka modüller sonradan yüklendiyse
    for m in list(sys.modules.values()):
        if getattr(m,'setmesh',None) is _eski: m.setmesh=setmesh
# ad: (paket, desen boyu m, renk, pürüz, kabartma m, ek)
K=dict(kaf=('caban',.55,1.2,.12,.0030,dict(Sheen=.10)),turb=('rough_linen',.80,.9,.10,.0040,dict(Sheen=.08)),sash=('rough_linen',.55,1.0,.1,.0036,dict(Sheen=.10)),capm=('velour_velvet',0.500,0.75,.1,0.0022,dict(Sheen=0.03)),tul=('rough_linen',0.364,0.85,.1,0.0028,dict(Sheen=0.13)),bagk=('rough_linen',0.416,1.02,.1,0.0028,{}),kurdele=('velour_velvet',0.400,0.60,.1,0.0013,dict(Sheen=0.15)),
 onluk=('brown_leather',1.265,1.60,.55,0.0108,dict(Coat=.22)),boot=('brown_leather',0.782,1.44,.5,0.0072,dict(Coat=.25)),
 desk=('wood_table_worn',1.1,1.1,.5,.0022,dict(Coat=.18)),plk=('wood_table_worn',1.0,1.1,.4,.003,{}),sandik=('wood_table_worn',.55,1.0,.4,.0015,dict(Coat=.2)),degnek=('wood_table_worn',.45,.8,.3,.0012,{}),kutuk=('wood_table_worn',.5,1,.3,.002,{}),
 siva2=('clay_plaster',1.5,.9,.3,.010,{}),duvar=('clay_plaster',1.5,.9,.3,.010,{}),hali=('caban',.9,1.2,.1,.010,dict(Sheen=.1)),minder=('velour_velvet',0.800,0.75,.1,0.0044,dict(Sheen=0.18)),
 brass=('metal_plate_02',.40,.8,.9,.0005,{}),trim=('rough_linen',.45,1.1,.3,.0030,{}),trimk=('metal_plate_02',.2,.6,.7,.0004,{}),altin=('metal_plate_02',.16,.35,.6,.0003,{}),demir=('metal_plate_02',.3,.9,.8,.0008,{}),celik=('metal_plate_02',.2,.5,.8,.0003,{}),canak=('clay_plaster',.35,.5,.2,.0008,dict(Coat=.6)))
KOYU=dict(kaf=.66,onluk=.55,turb=.76,capm=.36,siva2=.72,duvar=.72,plk=.8,sash=.8)
def doku(m,tex,size,kc,kr,h,ek):
    nt=m.node_tree; N=nt.nodes; L=nt.links; b=N.get('Principled BSDF')
    if not b or 'lk' in N: return
    at=N.new('ShaderNodeAttribute'); at.name='lk'; at.attribute_name='rest'; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size,)*3; L.new(at.outputs['Vector'],mp.inputs['Vector'])
    im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(DOKU+tex+'_p.png',check_existing=True); im.image.colorspace_settings.name='Non-Color'; im.projection='BOX'; im.projection_blend=.3; L.new(mp.outputs[0],im.inputs[0]); sp=N.new('ShaderNodeSeparateColor'); L.new(im.outputs[0],sp.inputs[0])
    s=b.inputs['Base Color']; mr=N.new('ShaderNodeMapRange'); mr.clamp=False; g=KOYU.get(m.name.split('.')[0].split('#')[0],.92); mr.inputs[3].default_value=g*(1-.75*kc); mr.inputs[4].default_value=g*(1+.75*kc); L.new(sp.outputs[0],mr.inputs[0]); mx=N.new('ShaderNodeVectorMath'); mx.operation='SCALE'
    if s.is_linked: L.new(s.links[0].from_socket,mx.inputs[0])
    else: mx.inputs[0].default_value=s.default_value[:3]
    L.new(mr.outputs[0],mx.inputs['Scale']); L.new(mx.outputs[0],s)
    q=b.inputs['Roughness']; r0=q.default_value; m2=N.new('ShaderNodeMapRange'); m2.inputs[3].default_value=max(.08,r0-.45*kr); m2.inputs[4].default_value=min(1,r0+.45*kr); L.new(sp.outputs[1],m2.inputs[0]); L.new(m2.outputs[0],q)
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.85; bp.inputs['Distance'].default_value=h; L.new(sp.outputs[2],bp.inputs['Height']); n=b.inputs['Normal']
    if n.is_linked: f=n.links[0].from_node; f.inputs['Strength'].default_value*=.45; L.new(n.links[0].from_socket,bp.inputs['Normal'])
    L.new(bp.outputs[0],n)
    for k,v in ek.items(): b.inputs[k+' Weight'].default_value=v
    if 'Coat' in ek: b.inputs['Coat Roughness'].default_value=.28
def malzeme():
    for m in bpy.data.materials:
        k=m.name.split('.')[0].split('#')[0]
        if m.use_nodes and k in K: doku(m,*K[k])
        if k=='skin': b=m.node_tree.nodes['Principled BSDF']; b.inputs['Subsurface Weight'].default_value=.22; b.inputs['Roughness'].default_value=.46; b.inputs['Specular IOR Level'].default_value=.45
def rest_tamam():   # box/sph/torus gibi hazır parçalar + ölçek
    bpy.context.view_layer.update(); i=0
    for o in bpy.context.scene.objects:
        if o.type!='MESH': continue
        i+=1; me=o.data; n=len(me.vertices); s=np.array(o.matrix_world.to_scale()); hazir=me.name in _R; r=_R[me.name].reshape(-1,3) if hazir else np.empty(3*n,'f')
        if not hazir: me.vertices.foreach_get('co',r); r=r.reshape(-1,3)
        r=(r*np.where(s<1e-4,1,s)+np.array([(i*.37)%1,(i*.61)%1,(i*.83)%1])*3).astype('f').ravel()
        if hazir: _R[me.name]=r
        a=me.attributes.get('rest') or me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',r)
def dunya(sc,hdr='hayloft',guc=.05,don=0.0):
    w=bpy.data.worlds.new('hdri'); sc.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; e=N.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(DOKU+hdr+'.hdr',check_existing=True); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value[2]=don; L.new(tc.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],e.inputs[0]); L.new(e.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=guc
def isik(sc,to=(.15,.3,1.45),key=135,dolgu=.10,arka=55,yon=-1):
    for o in sc.objects:
        if o.type=='LIGHT' and o.data.type=='AREA': o.data.energy*=dolgu
    c=sc.collection
    def al(ad,p,q,e,col,sx,sy,sac):
        l=bpy.data.lights.new(ad,'AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=lib3.lin(col); l.spread=sac; o=bpy.data.objects.new(ad,l); c.objects.link(o); o.location=p; o.visible_camera=False; o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler(); return o
    al('anahtar',(yon*2.5,-1.5,3.05),to,key,'#ffd3a0',.75,1.15,math.radians(58)); r=al('kenar',(-yon*1.7,1.35,2.9),(to[0],to[1]-.3,to[2]),arka,'#ffb46a',.35,.9,math.radians(110)); r.visible_glossy=True
def hacim(sc,yog=.010):
    me=bpy.data.meshes.new('hv'); x0,x1,y0,y1,z0,z1=-3,3,-2.2,1.72,.0,3.4; me.from_pydata([(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); m=bpy.data.materials.new('hacim'); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); o=N.new('ShaderNodeOutputMaterial'); v=N.new('ShaderNodeVolumeScatter'); v.inputs['Color'].default_value=(1,.90,.78,1); v.inputs['Density'].default_value=yog; v.inputs['Anisotropy'].default_value=.45; m.node_tree.links.new(v.outputs[0],o.inputs['Volume']); me.materials.append(m); q=bpy.data.objects.new('hv',me); sc.collection.objects.link(q); sc.cycles.volume_bounces=0
def kamera(cam,t,sid=0,lens=35,f=1.1,g=1.0):   # tripod değil: 0,1–0,4 Hz süzülme, sallantı yok
    k=lens/cam.data.lens; d=cam.data.dof.focus_distance if cam.data.dof.use_dof else 3.2; F=cam.matrix_basis.to_quaternion()@V((0,0,-1)); cam.location=cam.location-F*(d*(k-1)); cam.data.lens=lens; cam.data.dof.use_dof=True; cam.data.dof.focus_distance=d*k; cam.data.dof.aperture_fstop=f; cam.data.dof.aperture_blades=7
    s=lambda a,b,c:math.sin(2*math.pi*(a*t+c+sid*.31))*.62+math.sin(2*math.pi*(b*t+c*2.3+sid*.17))*.38
    cam.location+=V((.016*s(.17,.31,.1),.010*s(.13,.27,.4),.011*s(.21,.37,.7)))*g; q=cam.rotation_quaternion if cam.rotation_mode=='QUATERNION' else None
    if q is not None: from_=math.radians(.22)*g; from mathutils import Euler; cam.rotation_quaternion=q@Euler((from_*s(.19,.33,.2),from_*s(.15,.29,.5),from_*.8*s(.12,.23,.8))).to_quaternion()
def uygula(sc,cam,**k):
    sc.view_settings.exposure=k.get('poz',.30); malzeme(); rest_tamam(); dunya(sc,**k.get('hdri',{})); isik(sc,**k.get('isik',{}))
    if k.get('hacim',.010): hacim(sc,k.get('hacim',.010))
