# Kronik ayar - cinematic realistic scene toolkit for Blender (bpy, Cycles, free/GPL)
import bpy, math, random, addon_utils
from mathutils import Vector
def reset(res=(720,1280),samples=64):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable("cycles", default_set=True)
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=samples
    sc.cycles.use_denoising=True; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=0.03
    sc.cycles.max_bounces=6; sc.cycles.volume_bounces=1; sc.cycles.glossy_bounces=2
    sc.render.resolution_x,sc.render.resolution_y=res; sc.render.film_transparent=False
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'; sc.view_settings.exposure=-0.3
    sc.render.image_settings.file_format='PNG'; return sc
def mat(name,base=(0.8,0.8,0.8),rough=0.6,metal=0.0,noise=0.0,noise_scale=8,bump=0.0,emit=None,emit_str=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*base,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if noise or bump:
        tc=nt.nodes.new("ShaderNodeTexCoord"); n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=noise_scale; n.inputs["Detail"].default_value=8
        nt.links.new(tc.outputs["Object"],n.inputs["Vector"])
        if noise:
            r=nt.nodes.new("ShaderNodeMix"); r.data_type='RGBA'; r.inputs[6].default_value=(*base,1); r.inputs[7].default_value=(*[c*(1-noise) for c in base],1)
            nt.links.new(n.outputs["Fac"],r.inputs[0]); nt.links.new(r.outputs[2],b.inputs["Base Color"])
        if bump:
            bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=bump; nt.links.new(n.outputs["Fac"],bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"],b.inputs["Normal"])
    if emit: b.inputs["Emission Color"].default_value=(*emit,1); b.inputs["Emission Strength"].default_value=emit_str
    return m
def obj(o,m=None,smooth=False,bevel=0):
    if m: o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    if bevel: mod=o.modifiers.new("b","BEVEL"); mod.width=bevel; mod.segments=2
    return o
def box(loc,size,m=None,bevel=0.0,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.scale=(size[0]/2,size[1]/2,size[2]/2); return obj(o,m,bevel=bevel)
def cyl(loc,r,h,m=None,verts=32,r2=None,smooth=True):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=h,location=loc)
    else: bpy.ops.mesh.primitive_cone_add(vertices=verts,radius1=r,radius2=r2,depth=h,location=loc)
    return obj(bpy.context.object,m,smooth)
def dome(loc,r,m=None,squash=1.0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=loc); o=bpy.context.object
    bpy.ops.object.mode_set(mode='EDIT'); import bmesh; bm=bmesh.from_edit_mesh(o.data)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z< -0.001],context='VERTS'); bmesh.update_edit_mesh(o.data); bpy.ops.object.mode_set(mode='OBJECT')
    o.scale.z=squash; return obj(o,m,True)
def minaret(x,y,h,r,m,cap):
    cyl((x,y,h/2),r,h,m,verts=16); cyl((x,y,h*0.72),r*1.6,r*0.5,m,verts=16); cyl((x,y,h*0.9),r*1.5,r*0.4,m,verts=16)
    cyl((x,y,h+r*2.6),r*1.05,r*5.2,cap,verts=16,r2=0.0); cyl((x,y,h+r*5.6),r*0.08,r*1.4,cap,verts=6)
def mosque(x,y,s,stone,lead,gold):
    g=[]
    box((x,y,4*s),(26*s,26*s,8*s),stone,bevel=0.1)
    cyl((x,y,9.5*s),10.5*s,3*s,stone,verts=48)
    for k in range(16):   # window ring under the main dome
        a=k/16*2*math.pi; box((x+math.cos(a)*10.6*s,y+math.sin(a)*10.6*s,9.6*s),(0.6*s,0.6*s,1.6*s),bpy.data.materials.get("win") or mat("win",(0.02,0.02,0.03),0.3),rot=(0,0,a))
    dome((x,y,11*s),10*s,lead,0.62); cyl((x,y,17.6*s),0.15*s,2.2*s,gold,verts=8)
    for dx,dy in((-11,0),(11,0),(0,-11),(0,11)):
        cyl((x+dx*s,y+dy*s,8.4*s),5*s,1.0*s,stone,verts=32); dome((x+dx*s,y+dy*s,8.9*s),4.8*s,lead,0.6)
    for dx,dy in((-11,-11),(11,-11),(-11,11),(11,11)):
        cyl((x+dx*s,y+dy*s,8.8*s),2.2*s,1.5*s,stone,verts=24); dome((x+dx*s,y+dy*s,9.5*s),2.1*s,lead,0.7)
    for dx,dy in((-17,-17),(17,-17),(-17,17),(17,17)): minaret(x+dx*s,y+dy*s,34*s,0.9*s,stone,lead)
def sky(sun_elev_deg=4,sun_rot_deg=200,strength=0.6,dust=2.0,air=1.0):
    w=bpy.data.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree
    s=nt.nodes.new("ShaderNodeTexSky"); s.sky_type='MULTIPLE_SCATTERING'
    s.sun_elevation=math.radians(sun_elev_deg); s.sun_rotation=math.radians(sun_rot_deg)
    for k,v in (("air_density",air),("dust_density",dust),("aerosol_density",dust)):
        if hasattr(s,k): setattr(s,k,v)
    nt.links.new(s.outputs[0],nt.nodes["Background"].inputs[0]); nt.nodes["Background"].inputs[1].default_value=strength
    return s
def sun(elev,rot,strength=4,color=(1,0.62,0.35),angle=1.5):
    bpy.ops.object.light_add(type='SUN'); l=bpy.context.object; l.data.energy=strength; l.data.color=color; l.data.angle=math.radians(angle)
    l.rotation_euler=(math.radians(90-elev),0,math.radians(rot)); return l
def fog(density=0.01,color=(1,0.8,0.65),size=600,z=0,anis=0.6):
    box((0,0,z+size*0.25),(size,size,size*0.5),None); o=bpy.context.object; m=bpy.data.materials.new("fog"); m.use_nodes=True; nt=m.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"]); v=nt.nodes.new("ShaderNodeVolumePrincipled"); v.inputs["Density"].default_value=density
    v.inputs["Color"].default_value=(*color,1); v.inputs["Anisotropy"].default_value=anis; nt.links.new(v.outputs[0],nt.nodes["Material Output"].inputs["Volume"])
    o.data.materials.append(m); o.visible_shadow=False; return o
def water(z=0,size=800,color=(0.02,0.05,0.07)):
    bpy.ops.mesh.primitive_plane_add(size=size,location=(0,0,z)); o=bpy.context.object
    m=mat("water",color,0.06,0.0,bump=0.25,noise_scale=0.6); o.data.materials.append(m); return o
def camera(loc,target,lens=35,dof=None,fstop=4.0):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.data.lens=lens
    d=Vector(target)-Vector(loc); c.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=c
    if dof: c.data.dof.use_dof=True; c.data.dof.focus_distance=dof; c.data.dof.aperture_fstop=fstop
    c.data.clip_end=3000; return c
def terrain(size=600,sub=160,height=60,scale=0.006,seed=1,loc=(0,0,0),m=None,falloff=None):
    import bmesh, mathutils.noise as N
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=sub,y_subdivisions=sub,size=size,location=loc); o=bpy.context.object
    for v in o.data.vertices:
        p=v.co; h=N.fractal(Vector((p.x*scale+seed,p.y*scale,0)),0.5,2.0,6)*height
        if falloff: h*=falloff(p.x,p.y)
        v.co.z=max(h,-2)
    o.data.update(); bpy.ops.object.shade_smooth(); 
    if m: o.data.materials.append(m)
    return o
def height_mat(name,low=(0.2,0.22,0.12),mid=(0.35,0.3,0.25),snow=(0.95,0.95,1.0),z1=40,z2=120):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=0.9
    tc=nt.nodes.new("ShaderNodeTexCoord"); sp=nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"],sp.inputs[0])
    mr=nt.nodes.new("ShaderNodeMapRange"); mr.inputs[1].default_value=z1; mr.inputs[2].default_value=z2; nt.links.new(sp.outputs[2],mr.inputs[0])
    n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=0.05; nt.links.new(tc.outputs["Object"],n.inputs["Vector"])
    ad=nt.nodes.new("ShaderNodeMath"); ad.operation='ADD'; nt.links.new(mr.outputs[0],ad.inputs[0]); nt.links.new(n.outputs["Fac"],ad.inputs[1]); ad.inputs[1].default_value=0
    cr=nt.nodes.new("ShaderNodeValToRGB"); e=cr.color_ramp.elements; e[0].color=(*low,1); e[1].position=1.0; e[1].color=(*snow,1)
    e.new(0.55).color=(*mid,1); e.new(0.8).color=(*mid,1); nt.links.new(ad.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],b.inputs["Base Color"]); return m
def figure(loc,h=1.8,m=None,turban=None,rot=0):
    x,y,z=loc; s=h/1.8
    cyl((x,y,z+0.55*s),0.32*s,1.1*s,m,verts=24,r2=0.2*s); cyl((x,y,z+1.3*s),0.2*s,0.5*s,m,verts=20,r2=0.17*s)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12*s,location=(x,y,z+1.66*s)); obj(bpy.context.object,m,True)
    if turban: bpy.ops.mesh.primitive_uv_sphere_add(radius=0.17*s,location=(x,y,z+1.8*s)); o=bpy.context.object; o.scale.z=0.75; obj(o,turban,True)
def banner(loc,h=6,w=1.6,color=(0.5,0.04,0.04),seed=0):
    x,y,z=loc; cyl((x,y,z+h/2),0.05,h,mat("pole",(0.25,0.15,0.08),0.7),verts=8)
    bpy.ops.mesh.primitive_plane_add(size=1,location=(x+w/2,y,z+h-1.1)); o=bpy.context.object; o.scale=(w/2*2,1,1.1); o.rotation_euler=(math.radians(90),0,0)
    bpy.ops.object.transform_apply(scale=True,rotation=True); sd=o.modifiers.new("s","SUBSURF"); sd.levels=4; sd.render_levels=4
    t=bpy.data.textures.new("wave%d"%seed,'CLOUDS'); t.noise_scale=0.6; d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.strength=0.35; d.direction='Y'
    m=mat("cloth%d"%seed,color,0.8); m.node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value=0.0
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def render(path):
    import time; t=time.time(); bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True); print("render",path.split('/')[-1],round(time.time()-t,1),"s",flush=True)
_TM={}
def tree_mats():
    if not _TM:
        _TM['cy']=mat("cypress",(0.04,0.09,0.04),0.85,noise=0.5,noise_scale=6,bump=0.8)
        _TM['lf']=mat("leaf",(0.10,0.16,0.05),0.85,noise=0.5,noise_scale=4,bump=0.8)
        _TM['tr']=mat("trunk",(0.18,0.12,0.08),0.9)
    return _TM
def cypress(x,y,z=0,h=10,seed=0):
    T=tree_mats(); bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=10,radius=1,location=(x,y,z+h*0.5)); o=bpy.context.object
    o.scale=(h*0.11,h*0.11,h*0.5); d=o.modifiers.new("d","DISPLACE"); t=bpy.data.textures.get("cyt") or bpy.data.textures.new("cyt",'CLOUDS'); t.noise_scale=0.4; d.texture=t; d.strength=0.35
    obj(o,T['cy'],True)
def bush_tree(x,y,z=0,h=7,seed=0):
    T=tree_mats(); cyl((x,y,z+h*0.25),0.25,h*0.5,T['tr'],verts=8)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=h*0.32,location=(x,y,z+h*0.68)); o=bpy.context.object; o.scale.z=0.8
    d=o.modifiers.new("d","DISPLACE"); t=bpy.data.textures.get("bt") or bpy.data.textures.new("bt",'CLOUDS'); t.noise_scale=0.8; d.texture=t; d.strength=1.2; obj(o,T['lf'],True)
def scatter_trees(n,cx,cy,spread,seed=1,avoid=()):
    r=random.Random(seed)
    for i in range(n):
        x,y=cx+r.gauss(0,spread),cy+r.gauss(0,spread*0.8)
        if any(abs(x-a)<b and abs(y-c)<b for a,c,b in avoid): continue
        (cypress if r.random()<0.6 else bush_tree)(x,y,0,r.uniform(7,13))
