# lib3.py — Divan Defteri 3D modelleme kiti (Blender/bpy, tamamı kodla özgün modeller)
import bpy, math, random, numpy as np
from mathutils import Vector as V, Matrix, Quaternion, noise as MN
pi=math.pi
HAZE=dict(col=(0.035,0.06,0.13),H=420.0,on=True)
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in c)
_M={}
def mat(name,col='#888888',rough=.6,metal=0,var=0,vs=6,bump=0,bs=None,emit=None,es=0,haze=False,sheen=0,sub=0,coat=0,stripes=None,alpha=None):
    if name in _M: return _M[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
    b=N['Principled BSDF']; out=N['Material Output']; c=lin(col) if isinstance(col,str) else col
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if sheen: b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Sheen Roughness'].default_value=.4
    if coat: b.inputs['Coat Weight'].default_value=coat
    if sub: b.inputs['Subsurface Weight'].default_value=sub; b.inputs['Subsurface Radius'].default_value=(.02,.008,.004)
    if var or bump or stripes:
        tc=N.new('ShaderNodeTexCoord')
        if var:
            n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=vs; n.inputs['Detail'].default_value=5; L.new(tc.outputs['Object'],n.inputs['Vector'])
            mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*[x*(1-var) for x in c],1); mx.inputs[7].default_value=(*[min(1,x*(1+var)) for x in c],1)
            L.new(n.outputs['Fac'],mx.inputs[0]); L.new(mx.outputs[2],b.inputs['Base Color'])
        if bump:
            n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=bs or vs*4; n2.inputs['Detail'].default_value=4; L.new(tc.outputs['Object'],n2.inputs['Vector'])
            bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02; L.new(n2.outputs['Fac'],bp.inputs['Height']); L.new(bp.outputs['Normal'],b.inputs['Normal'])
    if emit:
        e=lin(emit) if isinstance(emit,str) else emit; b.inputs['Emission Color'].default_value=(*e,1); b.inputs['Emission Strength'].default_value=es; m.cycles.emission_sampling='NONE'
    if haze and HAZE['on']:
        cd=N.new('ShaderNodeCameraData'); d=N.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[1].default_value=-HAZE['H']; L.new(cd.outputs['View Distance'],d.inputs[0])
        ex=N.new('ShaderNodeMath'); ex.operation='EXPONENT'; L.new(d.outputs[0],ex.inputs[0]); iv=N.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; L.new(ex.outputs[0],iv.inputs[1])
        em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*HAZE['col'],1); ms=N.new('ShaderNodeMixShader'); L.new(iv.outputs[0],ms.inputs[0]); L.new(b.outputs[0],ms.inputs[1]); L.new(em.outputs[0],ms.inputs[2]); L.new(ms.outputs[0],out.inputs[0]); m.cycles.emission_sampling='NONE'
    _M[name]=m; return m
def glow(name,col,s):
    if name in _M: return _M[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); e=N.new('ShaderNodeEmission'); o=N.new('ShaderNodeOutputMaterial')
    e.inputs[0].default_value=(*(lin(col) if isinstance(col,str) else col),1); e.inputs[1].default_value=s; m.node_tree.links.new(e.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; _M[name]=m; return m
def jet(name,L,k):
    if name in _M: return _M[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); mr=N.new('ShaderNodeMapRange'); lw=N.new('ShaderNodeLayerWeight')
    K.new(tc.outputs['Object'],sp.inputs[0]); K.new(sp.outputs[2],mr.inputs[0]); mr.inputs[1].default_value=0; mr.inputs[2].default_value=-L
    cr=N.new('ShaderNodeValToRGB'); q=cr.color_ramp.elements; q[0].position=0; q[0].color=(1,.72,.25,1); q[1].position=1; q[1].color=(.7,.03,0,1); x=q.new(.3); x.color=(1,.40,.05,1); x=q.new(.62); x.color=(1,.13,.008,1); K.new(mr.outputs[0],cr.inputs[0]); K.new(cr.outputs[0],e.inputs[0])
    st=N.new('ShaderNodeMapRange'); st.inputs[3].default_value=k; st.inputs[4].default_value=k*.18; K.new(mr.outputs[0],st.inputs[0]); K.new(st.outputs[0],e.inputs[1])
    lw.inputs[0].default_value=.35; iv=N.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; K.new(lw.outputs['Facing'],iv.inputs[1]); fa=N.new('ShaderNodeMapRange'); fa.inputs[1].default_value=.35; fa.inputs[2].default_value=1; fa.inputs[3].default_value=.95; fa.inputs[4].default_value=0; K.new(mr.outputs[0],fa.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; K.new(iv.outputs[0],mu.inputs[0]); K.new(fa.outputs[0],mu.inputs[1])
    K.new(mu.outputs[0],mx.inputs[0]); K.new(tr.outputs[0],mx.inputs[1]); K.new(e.outputs[0],mx.inputs[2]); K.new(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; _M[name]=m; return m
def link(o,par=None):
    bpy.context.scene.collection.objects.link(o)
    if par: o.parent=par
    return o
def empty(name,par=None,loc=(0,0,0)):
    o=bpy.data.objects.new(name,None); o.location=loc; return link(o,par)
def setmesh(me,vs,fs,smooth=True):
    me.clear_geometry(); me.from_pydata([tuple(v) for v in vs],[],fs)
    if smooth: me.shade_smooth()
    me.update()
def mesh(name,vs,fs,m=None,par=None,smooth=True):
    me=bpy.data.meshes.new(name); setmesh(me,vs,fs,smooth); o=bpy.data.objects.new(name,me)
    if m: me.materials.append(m)
    return link(o,par)
def rings(R,cap=True,closed=True):
    n=len(R[0]); vs=[p for r in R for p in r]; fs=[]
    for i in range(len(R)-1):
        for j in range(n if closed else n-1):
            a=i*n+j; b=i*n+(j+1)%n; fs.append((a,b,b+n,a+n))
    if cap and closed: fs.append(tuple(range(n))[::-1]); fs.append(tuple((len(R)-1)*n+j for j in range(n)))
    return vs,fs
def lathe(prof,n=40,fn=None,cap=True):
    R=[]
    for r,z in prof:
        ring=[]
        for j in range(n):
            t=2*pi*j/n; k=fn(t,z) if fn else 1; k=k if isinstance(k,tuple) else (k,k); ring.append(V((r*k[0]*math.cos(t),r*k[1]*math.sin(t),z)))
        R.append(ring)
    return rings(R,cap)
def spline(P,n):
    P=[V(p) for p in P]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; o=[]; S=len(P)-1
    for i in range(n+1):
        t=i/n*S; k=min(int(t),S-1); t-=k; a,b,c,d=Q[k:k+4]
        o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o
def interp(xs,n): return [float(np.interp(i/n*(len(xs)-1),range(len(xs)),xs)) for i in range(n+1)]
def tube(P,rad,n=14,seg=None,flat=1,up=None,fold=0):
    if seg: P=spline(P,seg)
    else: P=[V(p) for p in P]
    k=len(P)-1; r=interp(rad,k) if isinstance(rad,(list,tuple)) else [rad]*(k+1); R=[]; prev=None
    for i,p in enumerate(P):
        t=(P[min(i+1,k)]-P[max(i-1,0)]).normalized()
        if prev is None:
            u=V(up) if up else (V((0,0,1)) if abs(t.z)<.9 else V((1,0,0))); prev=(u-t*u.dot(t)).normalized()
        else: prev=(prev-t*prev.dot(t)).normalized()
        w=t.cross(prev); R.append([p+(prev*math.cos(a)*flat+w*math.sin(a))*r[i]*(1+fold*math.sin(a*5+i*.35)) for a in (2*pi*j/n for j in range(n))])
    return rings(R)
_SP={}
def sph(loc,r,m,par=None,name='s',seg=24,rot=None):
    if seg not in _SP: _SP[seg]=lathe([(max(math.sin(pi*i/(seg//2)),1e-4),-math.cos(pi*i/(seg//2))) for i in range(seg//2+1)],seg)
    k=r if isinstance(r,(tuple,list)) else (r,r,r)
    o=mesh(name,*_SP[seg],m,par); o.location=loc; o.scale=k
    if rot: o.rotation_euler=rot
    return o
def box(loc,size,m,par=None,rot=(0,0,0),bev=.0,name='b'):
    x,y,z=[s/2 for s in size]; vs=[(a*x,b*y,c*z) for c in(-1,1) for b in(-1,1) for a in(-1,1)]
    o=mesh(name,vs,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,par,smooth=False); o.location=loc; o.rotation_euler=rot
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=2
    return o
def cyl(loc,r,h,m,par=None,r2=None,n=32,rot=(0,0,0),name='c'):
    r2=r if r2 is None else r2; e=min(r,h)*.06
    o=mesh(name,*lathe([(max(r-e,1e-4),0),(r,e),(max(r2,1e-4),h-e),(max(r2-e,1e-4),h)],n),m,par); o.location=loc; o.rotation_euler=rot
    o.data.shade_auto_smooth() if hasattr(o.data,'shade_auto_smooth') else None
    return o
def torus(loc,R,r,m,par=None,rot=(0,0,0),n=48,k=12,fn=None):
    rr=[]
    for i in range(n+1):
        a=2*pi*i/n; q=fn(a) if fn else 0; rr.append([V(((R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a),r*math.sin(b)+q)) for b in (2*pi*j/k for j in range(k))])
    o=mesh('t',*rings(rr,cap=False),m,par); o.location=loc; o.rotation_euler=rot; return o
def ik(a,b,l1,l2,pole):
    a,b,pole=V(a),V(b),V(pole); d=b-a; L=min(d.length,(l1+l2)*.999); u=d.normalized(); x=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(l1*l1-x*x,0)); p=(pole-a); p=(p-u*p.dot(u)).normalized()
    return a+u*x+p*h
def sculpt(parts,m,par,voxel=.005,smooth=6,name='sc'):
    """küre/elipsoid parçaları birleştir → voksel remesh → yumuşat (organik heykel)"""
    vs=[];fs=[]
    S,F=lathe([(max(math.sin(pi*i/14),1e-4),-math.cos(pi*i/14)) for i in range(15)],28)
    for loc,r,*rot in parts:
        k=r if isinstance(r,(tuple,list)) else (r,r,r); q=Matrix.Identity(3) if not rot else __import__('mathutils').Euler(rot[0]).to_matrix(); b=len(vs)
        vs+= [q@V((v.x*k[0],v.y*k[1],v.z*k[2]))+V(loc) for v in S]; fs+=[tuple(i+b for i in f) for f in F]
    o=mesh(name,vs,fs,m,par); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=voxel; r.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=smooth; return o
def bake(o):
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; return o
def light(kind,loc,e,col,size=.3,par=None,name='l'):
    l=bpy.data.lights.new(name,kind); l.energy=e; l.color=lin(col) if isinstance(col,str) else col
    if kind=='POINT': l.shadow_soft_size=size
    if kind=='AREA': l.size=size
    if kind=='SUN': l.angle=size
    o=bpy.data.objects.new(name,l); o.location=loc; return link(o,par)
def aim(o,to,roll=0):
    q=(V(to)-o.location).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@Quaternion((0,0,1),roll)
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def mixv(a,b,t): return V(a).lerp(V(b),t)
def start(spp=8,scale=1.0):
    bpy.ops.wm.read_factory_settings(use_empty=True); _M.clear(); _SP.clear(); sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.samples=spp
    c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'
    c.max_bounces=4; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=2; c.transparent_max_bounces=8; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3; c.sample_clamp_direct=12; c.seed=3
    sc.render.resolution_x=int(1080*scale); sc.render.resolution_y=int(1920*scale); sc.render.fps=30; sc.render.use_persistent_data=True
    sc.view_settings.view_transform='Filmic'; sc.view_settings.look='Medium High Contrast'; sc.view_settings.exposure=.55
    cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); link(cam); cam.data.clip_end=5000; cam.data.clip_start=.02; cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=24; sc.camera=cam; return sc,cam
