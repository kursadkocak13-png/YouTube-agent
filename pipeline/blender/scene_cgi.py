# Realistic CGI shots for the Cengiz Topel tribute (Blender Cycles, CPU). usage: scene_cgi.py <shot> <outdir> [frames=all|N] [res=540]
import sys, math, random, bpy
sys.path.insert(0,'.'); from bl_lib import *; from props_1960s import f100
from mathutils import Vector
shot,out=sys.argv[1:3]; only=sys.argv[3] if len(sys.argv)>3 else 'all'; RES=int(sys.argv[4]) if len(sys.argv)>4 else 540
FPS=24; DUR={'air':7.5,'eren':6.0,'form':5.3,'hit':5.9,'chute':3.3,'ground':4.7,'flag':5.8}[shot]; NF=int(DUR*FPS)
sc=reset((RES,int(RES*16/9)),12); sc.cycles.volume_step_rate=3.0; sc.frame_step=2; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=0.5; sc.cycles.use_denoising=True; sc.cycles.adaptive_threshold=0.05
sc.render.use_persistent_data=True
def key(o,attr,frame,val):
    setattr(o,attr,val); o.keyframe_insert(attr,frame=frame)
def lin(o):
    if o.animation_data and o.animation_data.action:
        for fc in getattr(o.animation_data.action,'fcurves',[]) or []:
            for k in fc.keyframe_points: k.interpolation='LINEAR'
def vol_mat(name,density=1.0,color=(0.08,0.08,0.08),noise=4.0,emit=0.0,emit_col=(1,0.5,0.1)):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
    v=nt.nodes.new("ShaderNodeVolumePrincipled"); v.inputs["Color"].default_value=(*color,1)
    tc=nt.nodes.new("ShaderNodeTexCoord"); n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=noise; n.inputs["Detail"].default_value=6
    nt.links.new(tc.outputs["Object"],n.inputs["Vector"])
    gr=nt.nodes.new("ShaderNodeTexGradient"); gr.gradient_type='SPHERICAL'; nt.links.new(tc.outputs["Object"],gr.inputs["Vector"])
    mu=nt.nodes.new("ShaderNodeMath"); mu.operation='MULTIPLY'; nt.links.new(n.outputs["Fac"],mu.inputs[0]); nt.links.new(gr.outputs["Fac"],mu.inputs[1])
    mr=nt.nodes.new("ShaderNodeMapRange"); mr.inputs[1].default_value=0.12; mr.inputs[2].default_value=0.5; mr.inputs[4].default_value=density; nt.links.new(mu.outputs[0],mr.inputs[0])
    nt.links.new(mr.outputs[0],v.inputs["Density"])
    if emit: v.inputs["Emission Strength"].default_value=emit; v.inputs["Emission Color"].default_value=(*emit_col,1)
    nt.links.new(v.outputs[0],nt.nodes["Material Output"].inputs["Volume"]); return m
def puff(loc,r,m):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=loc); o=bpy.context.object; o.data.materials.append(m); o.scale=(r,r,r); return o
def sea(z=0,size=20000):
    bpy.ops.mesh.primitive_plane_add(size=size,location=(0,0,z)); o=bpy.context.object
    m=bpy.data.materials.new("sea"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(0.01,0.035,0.05,1); b.inputs["Roughness"].default_value=0.04; b.inputs["IOR"].default_value=1.33
    tc=nt.nodes.new("ShaderNodeTexCoord"); n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=0.04; n.inputs["Detail"].default_value=10; n.noise_dimensions='4D'
    nt.links.new(tc.outputs["Object"],n.inputs["Vector"]); n.inputs["W"].default_value=0; n.inputs["W"].keyframe_insert("default_value",frame=1); n.inputs["W"].default_value=NF/FPS*0.3; n.inputs["W"].keyframe_insert("default_value",frame=NF)
    bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=0.35; nt.links.new(n.outputs["Fac"],bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"],b.inputs["Normal"])
    o.data.materials.append(m); return o
def land(size,height,scale,seed,loc,col=(0.13,0.16,0.07),rock=(0.35,0.31,0.26),sub=200):
    m=bpy.data.materials.new("land"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=0.95
    tc=nt.nodes.new("ShaderNodeTexCoord"); n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=0.02; n.inputs["Detail"].default_value=12; nt.links.new(tc.outputs["Object"],n.inputs["Vector"])
    cr=nt.nodes.new("ShaderNodeValToRGB"); e=cr.color_ramp.elements; e[0].color=(*col,1); e[1].color=(*rock,1); e[0].position=0.45; e[1].position=0.62; nt.links.new(n.outputs["Fac"],cr.inputs[0]); nt.links.new(cr.outputs[0],b.inputs["Base Color"])
    n2=nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=2.0; nt.links.new(tc.outputs["Object"],n2.inputs["Vector"]); bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=0.4
    nt.links.new(n2.outputs["Fac"],bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"],b.inputs["Normal"])
    return terrain(size,sub,height,scale,seed,loc,m)
def track_cam(path,target,lens=35):
    """path/target: lists of (frame,(x,y,z)); camera tracks an empty"""
    bpy.ops.object.empty_add(location=target[0][1]); tg=bpy.context.object
    for f,p in target: key(tg,'location',f,Vector(p))
    bpy.ops.object.camera_add(location=path[0][1]); c=bpy.context.object; c.data.lens=lens; c.data.clip_end=30000; sc.camera=c
    for f,p in path: key(c,'location',f,Vector(p))
    con=c.constraints.new('TRACK_TO'); con.target=tg; con.track_axis='TRACK_NEGATIVE_Z'; con.up_axis='UP_Y'; return c,tg

import mathutils.noise as MN
def Hf(x,y,height,scale,seed,coast=None):
    n=MN.fractal(Vector((x*scale+seed,y*scale,0)),0.7,2.0,5)        # smoother (higher H) fractal
    h=(n*0.5+0.55)*height
    if coast: c=max(0.0,min(1.0,(y-coast[0])/coast[1])); h=h*c*c*(3-2*c)-12*(1-c)
    return h
def land2(size,sub,height,scale,seed,center,coast=None,col=(0.09,0.13,0.04),rock=(0.36,0.31,0.24)):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=sub,y_subdivisions=sub,size=size,location=(center[0],center[1],0)); o=bpy.context.object
    for v in o.data.vertices: v.co.z=Hf(v.co.x+center[0],v.co.y+center[1],height,scale,seed,coast)
    o.data.update(); o.modifiers.new("ss","SUBSURF").levels=1; bpy.ops.object.shade_smooth()
    m=bpy.data.materials.new("land2"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=0.95
    tc=nt.nodes.new("ShaderNodeTexCoord"); n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=0.01; n.inputs["Detail"].default_value=14; nt.links.new(tc.outputs["Object"],n.inputs["Vector"])
    gm=nt.nodes.new("ShaderNodeNewGeometry"); dt=nt.nodes.new("ShaderNodeVectorMath"); dt.operation='DOT_PRODUCT'; dt.inputs[1].default_value=(0,0,1); nt.links.new(gm.outputs["Normal"],dt.inputs[0])
    mix=nt.nodes.new("ShaderNodeMath"); mix.operation='MULTIPLY'; nt.links.new(n.outputs["Fac"],mix.inputs[0]); nt.links.new(dt.outputs["Value"],mix.inputs[1])
    cr=nt.nodes.new("ShaderNodeValToRGB"); e=cr.color_ramp.elements; e[0].color=(*rock,1); e[0].position=0.32; e[1].color=(*col,1); e[1].position=0.5; e.new(0.75).color=(0.24,0.22,0.12,1)
    nt.links.new(mix.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],b.inputs["Base Color"])
    n2=nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=1.5; nt.links.new(tc.outputs["Object"],n2.inputs["Vector"]); bp=nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=0.5
    nt.links.new(n2.outputs["Fac"],bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"],b.inputs["Normal"]); o.data.materials.append(m); return o
def scatter_cypress(n,cx,cy,spread,height,scale,seed,coast=None,minh=2):
    tm=mat("pine",(0.04,0.08,0.035),0.9,noise=0.4,noise_scale=5,bump=0.7)
    for i in range(n):
        x,y=cx+random.gauss(0,spread),cy+random.gauss(0,spread*0.7); z=Hf(x,y,height,scale,seed,coast)
        if z<minh: continue
        bpy.ops.mesh.primitive_cone_add(vertices=8,radius1=random.uniform(2,4),depth=random.uniform(7,13),location=(x,y,z+4)); o=bpy.context.object; o.data.materials.append(tm)
random.seed(4)
if shot=='air':      # dawn airfield, slow arc around a parked F-100
    sky(3.5,75,0.45,dust=2.0); sun(3.5,75,5.0,(1,0.6,0.36))
    box((0,0,-0.05),(3000,3000,0.1),mat("tarmac",(0.30,0.29,0.28),0.75,noise=0.45,noise_scale=4,bump=0.35))
    land(5000,220,0.0012,3,(0,4200,-90),sub=260); 
    f100((0,0,0),(0,0,math.radians(205))); f100((-30,26,0),(0,0,math.radians(205))); f100((-60,52,0),(0,0,math.radians(205)))
    for k in range(4): box((-160+k*60,140,9),(45,30,18),mat("hangar",(0.42,0.4,0.36),0.7,noise=0.3,noise_scale=1,bump=0.2))
    path=[(1,(-14,-11,1.5)),(NF,(-4,-16,1.9))]; tgt=[(1,(-1,0,1.9)),(NF,(1,0,1.8))]; c,_=track_cam(path,tgt,32); c.data.dof.use_dof=True; c.data.dof.focus_distance=13; c.data.dof.aperture_fstop=5.6
elif shot=='eren':   # aerial approach to the besieged coastal village, smoke rising
    sky(9,215,0.5,dust=2.5); sun(9,215,4.5,(1,0.72,0.5)); sea(0)
    CO=(250,450); HP=(160,0.0016,7)
    land2(3600,260,HP[0],HP[1],HP[2],(0,1500),coast=CO)
    wm=mat("whitehouse",(0.84,0.8,0.72),0.8,noise=0.25,noise_scale=2,bump=0.2); vx,vy=0,520
    for i in range(80):
        x,y=vx+random.gauss(0,55),vy+random.gauss(0,40); z=Hf(x,y,HP[0],HP[1],HP[2],CO); h=random.uniform(4,7); w=random.uniform(6,10)
        if z<1: continue
        box((x,y,z+h/2-1),(w,w*random.uniform(0.7,1.2),h),wm,rot=(0,0,random.uniform(0,3)))
    scatter_cypress(160,0,620,220,HP[0],HP[1],HP[2],CO)
    sm=vol_mat("smoke",0.45,(0.08,0.075,0.07),1.5)
    for (x,y) in ((vx-30,vy+10),(vx+50,vy-15),(vx+10,vy+60)):
        z0=Hf(x,y,HP[0],HP[1],HP[2],CO)
        for k in range(8): o=puff((x+k*5,y+k*2,z0-2+k*12),9+k*4.5,sm); key(o,'location',1,o.location); key(o,'location',NF,o.location+Vector((14,6,22))); lin(o)
    path=[(1,(-150,-420,190)),(NF,(-80,-200,140))]; tgt=[(1,(0,520,40)),(NF,(0,530,35))]; track_cam(path,tgt,38)
elif shot=='form':   # four F-100s low over the sea, camera flying alongside
    sky(7,95,0.5,dust=1.8); sun(7,95,5.0,(1,0.7,0.45)); sea(0); land(9000,250,0.0008,11,(0,9000,-60),sub=260)
    V=180.0; jets=[]
    for (ox,oy,oz) in ((0,0,0),(-14,10,-2),(-14,-10,-2),(-28,0,-4)):
        j=f100((ox,oy,60+oz),(0,0,math.radians(90)),gear=False); jets.append(j)
        key(j,'location',1,j.location); key(j,'location',NF,j.location+Vector((0,V*DUR,0)))
        key(j,'rotation_euler',1,(math.radians(2),0,math.radians(90))); key(j,'rotation_euler',NF//2,(math.radians(-3),0,math.radians(90))); key(j,'rotation_euler',NF,(math.radians(2),0,math.radians(90))); lin(j)
    path=[(1,(38,-30,66)),(NF,(30,V*DUR-12,64))]; tgt=[(1,(-10,5,58)),(NF,(-10,V*DUR+5,58))]; c,_=track_cam(path,tgt,45); lin(c)
elif shot=='hit':    # flak, hit, smoke trail, rolling dive
    sky(10,240,0.5,dust=2.0); sun(10,240,4.5,(1,0.78,0.55)); sea(-400); _l=land2(9000,260,160,0.0005,5,(0,-2500)); _l.location.z=-380
    V=160.0; HIT=int(NF*0.33)
    j=f100((0,0,0),(0,0,math.radians(90)),gear=False)
    def jp(f):
        t=(f-1)/FPS; th=max(0,(f-HIT)/FPS); return Vector((th*th*4,V*t,-th*th*9))
    for f in range(1,NF+1,4):
        key(j,'location',f,jp(f)); th=max(0,(f-HIT)/FPS); key(j,'rotation_euler',f,(math.radians(-th*9),math.radians(th*55),math.radians(90-th*6)))
    fl=vol_mat("flak",1.6,(0.03,0.03,0.03),2.2); fe=vol_mat("flash",0.5,(1,0.6,0.3),3.0,emit=60,emit_col=(1,0.55,0.15))
    for k in range(10):
        f0=random.randint(1,NF-20); p=jp(f0)+Vector((random.uniform(-70,70),random.uniform(20,160),random.uniform(-20,40)))
        o=puff(p,0.1,fl); key(o,'scale',1,(0.01,)*3); key(o,'scale',f0,(0.01,)*3); key(o,'scale',f0+4,(7,)*3); key(o,'scale',f0+40,(13,)*3)
        e=puff(p,0.1,fe); key(e,'scale',1,(0.01,)*3); key(e,'scale',f0,(0.01,)*3); key(e,'scale',f0+2,(5,)*3); key(e,'scale',f0+6,(0.01,)*3)
    hp=jp(HIT); e=puff(hp,0.1,fe); key(e,'scale',1,(0.01,)*3); key(e,'scale',HIT-1,(0.01,)*3); key(e,'scale',HIT+2,(9,)*3); key(e,'scale',HIT+10,(0.01,)*3)
    sm=vol_mat("trail",1.6,(0.04,0.04,0.04),2.5); fireM=vol_mat("fire",0.6,(1,0.5,0.2),3,emit=25,emit_col=(1,0.45,0.1))
    for f0 in range(HIT,NF,5):
        p=jp(f0)-Vector((0,9,0)); o=puff(p,0.1,sm); key(o,'scale',1,(0.01,)*3); key(o,'scale',f0,(0.01,)*3); key(o,'scale',f0+2,(2.2,)*3); key(o,'scale',f0+40,(7,)*3)
    bpy.ops.object.light_add(type='POINT'); L=bpy.context.object; L.data.color=(1,0.5,0.15); L.data.shadow_soft_size=2
    for f in range(1,NF+1,4): key(L,'location',f,jp(f)-Vector((0,9,0))); L.data.energy=0; L.data.keyframe_insert('energy',frame=HIT-1); L.data.energy=2e5; L.data.keyframe_insert('energy',frame=HIT+2)
    path=[(f,tuple(jp(f)+Vector((20,-30,5)))) for f in range(1,NF+1,6)]; tgt=[(f,tuple(jp(f)+Vector((0,12,0)))) for f in range(1,NF+1,6)]; track_cam(path,tgt,40)
elif shot in ('chute','ground'):
    dusk=shot=='ground'; sky(4 if not dusk else 1.5,250,0.45,dust=2.8); sun(4 if not dusk else 1.5,250,4.0,(1,0.55,0.3)); sea(-60) if not dusk else None
    (land2(4000,200,90,0.003,9,(0,600)) if not dusk else land2(3600,240,140,0.0018,9,(0,1400),coast=(150,400)))
    cl=bpy.data.materials.new("silk"); cl.use_nodes=True; b=cl.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(0.85,0.82,0.75,1); b.inputs["Roughness"].default_value=0.6
    b.inputs["Sheen Weight"].default_value=0.5; b.inputs["Transmission Weight"].default_value=0.0
    if not dusk:   # canopy descending and swinging
        bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=14,radius=4,location=(0,0,0)); cp=bpy.context.object
        import bmesh; bm=bmesh.new(); bm.from_mesh(cp.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<1.2],context='VERTS'); bm.to_mesh(cp.data)
        for i,v in enumerate(cp.data.vertices): v.co*= (1+0.05*math.sin(math.atan2(v.co.y,v.co.x)*14))
        cp.modifiers.new("s","SOLIDIFY").thickness=0.03; cp.data.materials.append(cl); bpy.ops.object.shade_smooth()
        lm=mat("line",(0.7,0.7,0.65),0.8)
        for k in range(12):
            a=k/12*2*math.pi; p0=Vector((math.cos(a)*3.8,math.sin(a)*3.8,1.3)); p1=Vector((0,0,-6)); mid=(p0+p1)/2
            bpy.ops.mesh.primitive_cylinder_add(vertices=4,radius=0.015,depth=(p0-p1).length,location=mid); ln=bpy.context.object; ln.rotation_euler=(p0-p1).to_track_quat('Z','Y').to_euler(); ln.data.materials.append(lm); ln.parent=cp; ln.location=mid
        bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=0.25,depth=1.6,location=(0,0,-6.8)); body=bpy.context.object; body.data.materials.append(mat("suit",(0.18,0.2,0.12),0.9)); body.parent=cp
        for f in range(1,NF+1,3): key(cp,'location',f,(0,0,260-f*0.9)); key(cp,'rotation_euler',f,(math.radians(7*math.sin(f/14)),math.radians(5*math.cos(f/17)),f*0.004))
        sm=vol_mat("dist_smoke",0.6,(0.06,0.06,0.06),2.0)
        for k in range(6): o=puff((260+k*8,900,-40+k*30),18+k*6,sm)
        path=[(1,(-26,-30,226)),(NF,(-22,-28,190))]; tgt=[(1,(0,0,252)),(NF,(0,0,192))]; track_cam(path,tgt,40)
    else:          # dusk over the Cyprus coast, a single smoke column rising from the hills
        sea(0); CO=(150,400); HP=(140,0.0018,9)
        scatter_cypress(120,0,700,300,HP[0],HP[1],HP[2],CO)
        sm=vol_mat("lone_smoke",0.35,(0.09,0.085,0.08),1.4); x,y=120,900; z0=Hf(x,y,HP[0],HP[1],HP[2],CO)
        for k in range(10): o=puff((x+k*5,y+k*2,z0-4+k*13),10+k*5,sm); key(o,'location',1,o.location); key(o,'location',NF,o.location+Vector((18,6,16))); lin(o)
        path=[(1,(-60,-380,60)),(NF,(-40,-300,52))]; tgt=[(1,(90,900,90)),(NF,(95,900,95))]; track_cam(path,tgt,45)
elif shot=='flag':   # Turkish flag (official proportions) in the wind at sunset, cloth sim
    sky(1.8,265,0.4,dust=3.0); sun(1.8,265,4.0,(1,0.5,0.28)); sea(-30); _l=land2(1500,160,40,0.006,2,(0,600)); _l.location.z=-28
    from PIL import Image, ImageDraw
    G=600; L=900; im=Image.new("RGB",(L,G),(227,10,23)); d=ImageDraw.Draw(im)
    def circ(cx,cy,r,col): d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
    circ(0.5*G,G/2,0.25*G,(255,255,255)); circ(0.5*G+0.0625*G,G/2,0.2*G,(227,10,23))
    sx=0.5*G+0.0625*G+0.2*G+G/3*0.0+0.333*G*0.5*0; scx=0.5*G+0.0625*G-0.2*G+0.4*G+ (1/3)*G+0.125*G - 0.4*G   # star circle centre per standard
    scx=0.5*G+0.0625*G+0.2*G+ (1/3)*G*0 + 0.125*G + 0.0   # inner circle edge + 1/3G gap is to the star circle edge -> centre = edge+1/3? keep visual proportion
    scx=0.5*G+0.0625*G+0.2*G-0.0+0.125*G+0.0*G+0.0
    scx=(0.5*G+0.0625*G)+0.2*G+(G/3)-(G/3)+0.125*G
    R=0.125*G; pts=[]
    for i in range(10):
        a=math.pi+i*math.pi/5; r=R if i%2==0 else R*0.382; pts.append((scx+r*math.cos(a),G/2+r*math.sin(a)))
    d.polygon(pts,fill=(255,255,255)); im.save(out+"/flag_tex.png")
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=60,y_subdivisions=40,size=1,location=(0,0,0)); fg=bpy.context.object; fg.scale=(3.0,2.0,1); bpy.ops.object.transform_apply(scale=True)
    fg.rotation_euler=(math.radians(90),0,0); bpy.ops.object.transform_apply(rotation=True); fg.location=(1.5,0,9)
    m=bpy.data.materials.new("flag"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; tx=nt.nodes.new("ShaderNodeTexImage"); tx.image=bpy.data.images.load(out+"/flag_tex.png")
    nt.links.new(tx.outputs["Color"],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=0.7; b.inputs["Sheen Weight"].default_value=0.6; fg.data.materials.append(m)
    vg=fg.vertex_groups.new(name="pin"); vg.add([v.index for v in fg.data.vertices if v.co.x<-1.45],1.0,'REPLACE')
    cm=fg.modifiers.new("cloth","CLOTH"); cm.settings.quality=6; cm.settings.vertex_group_mass="pin"; cm.settings.mass=0.12; fg.modifiers.new("s","SUBSURF").levels=1
    bpy.ops.object.shade_smooth(); cyl((-0.05,0,5),0.07,10.4,mat("pole",(0.8,0.8,0.8),0.25,1.0),verts=16)
    bpy.ops.object.effector_add(type='WIND',location=(-6,0,9),rotation=(0,math.radians(90),0)); wd=bpy.context.object; wd.field.strength=260; wd.field.noise=3
    cm.point_cache.frame_start=1; cm.point_cache.frame_end=NF; bpy.ops.ptcache.bake_all(bake=True)
    path=[(1,(-3,-11,4.5)),(NF,(-1,-9,5.5))]; tgt=[(1,(1.5,0,8.4)),(NF,(1.5,0,8.8))]; c,_=track_cam(path,tgt,35)
sc.render.filepath=f"{out}/{shot}_"
if only=='all': bpy.ops.render.render(animation=True)
else:
    import time; sc.frame_set(int(only)); t=time.time(); sc.render.filepath=f"{out}/{shot}_test.png"; bpy.ops.render.render(write_still=True); print("frame time",round(time.time()-t,1),"s",flush=True)
