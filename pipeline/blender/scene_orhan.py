# usage: scene_orhan.py <shot> <outdir>
import sys, math, random, bpy
sys.path.insert(0,'.'); from bl_lib import *
shot,out=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:3]
R=(720,1280)
def common_mats():
    return dict(stone=mat("stone",(0.58,0.52,0.44),0.85,noise=0.45,noise_scale=4,bump=0.6),
        lead=mat("lead",(0.30,0.32,0.35),0.4,0.7,noise=0.2,noise_scale=5),gold=mat("gold",(1.0,0.72,0.3),0.25,1.0),
        house=mat("house",(0.78,0.70,0.58),0.85,noise=0.3,noise_scale=1.5,bump=0.1),roof=mat("roof",(0.45,0.17,0.08),0.7,noise=0.4,noise_scale=12,bump=0.5))
def town(M,cx,cy,n,spread,seed=3,hmin=4,hmax=9,avoid=()):
    r=random.Random(seed); cols=[(0.80,0.74,0.62),(0.74,0.62,0.48),(0.85,0.82,0.74),(0.66,0.52,0.40),(0.78,0.70,0.66)]
    pm=[mat("pl%d_%d"%(seed,i),c,0.85,noise=0.35,noise_scale=1.2,bump=0.15) for i,c in enumerate(cols)]
    win=bpy.data.materials.get("win") or mat("win",(0.02,0.02,0.025),0.4); beam=mat("beam%d"%seed,(0.22,0.13,0.07),0.8)
    for i in range(n):
        x=cx+r.gauss(0,spread); y=cy+r.gauss(0,spread*0.8)
        if any(abs(x-a)<b and abs(y-c)<b for a,c,b in avoid): continue
        w,d,h=r.uniform(6,10),r.uniform(6,10),r.uniform(hmin,hmax); rot=r.uniform(0,math.pi); ca,sa=math.cos(rot),math.sin(rot)
        box((x,y,h/2),(w,d,h),r.choice(pm),rot=(0,0,rot))
        box((x,y,h*0.55),(w+0.08,d+0.08,0.25),beam,rot=(0,0,rot))
        for k in range(int(w//2.5)):
            off=-w/2+1.5+k*2.5
            for zz in (h*0.3,h*0.75):
                box((x+ca*off-sa*(d/2+0.03),y+sa*off+ca*(d/2+0.03),zz),(0.7,0.08,1.0),win,rot=(0,0,rot))
        bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=max(w,d)*0.8,depth=2.6,location=(x,y,h+1.3),rotation=(0,0,rot+math.pi/4)); o=bpy.context.object; o.scale=(w/max(w,d),d/max(w,d),1); obj(o,M['roof'])
def walls(M,cx,cy,r,z,n=28,arc=(0.2,2.9)):
    for k in range(n):
        a=arc[0]+(arc[1]-arc[0])*k/(n-1); x,y=cx+math.cos(a)*r,cy+math.sin(a)*r
        box((x,y,z+4),(r*(arc[1]-arc[0])/n*1.05,3,8),M['stone'],rot=(0,0,a+math.pi/2))
        if k%4==0: cyl((x,y,z+6),3.2,12,M['stone'],verts=20); 
        for j in (-1,1): box((x+math.cos(a+math.pi/2)*j*1.2,y+math.sin(a+math.pi/2)*j*1.2,z+8.6),(1.0,3,1.2),M['stone'],rot=(0,0,a+math.pi/2))
def early_mosque(M,x,y,s=1):   # Bursa-style multi-dome
    box((x,y,4*s),(22*s,14*s,8*s),M['stone'],bevel=0.1)
    for dx in (-5.5,5.5): cyl((x+dx*s,y,8.6*s),5*s,1.2*s,M['stone'],verts=32); dome((x+dx*s,y,9.2*s),4.8*s,M['lead'],0.75)
    minaret(x+12*s,y-6*s,22*s,0.8*s,M['stone'],M['lead'])
if shot=='bursa':        # 1326 Bursa citadel at dawn, Uludağ behind
    sc=reset(R,40); M=common_mats(); sky(5,120,0.45,dust=2.5); sun(5,120,4.0,(1,0.66,0.42))
    terrain(1600,180,260,0.0035,7,(0,900,-10),height_mat("mt",(0.18,0.2,0.12),(0.32,0.28,0.24),(0.95,0.96,1.0),110,230),falloff=lambda x,y: max(0,min(1,(y+200)/700)))
    terrain(500,120,22,0.012,2,(0,60,-2),mat("hill",(0.2,0.22,0.12),0.9,noise=0.3,noise_scale=0.05))
    walls(M,0,90,70,14); town(M,0,90,70,26,4,avoid=((0,90,14),)); early_mosque(M,8,96,0.9)
    town(M,-40,-10,90,45,8,3,7); scatter_trees(120,-20,30,80,5,avoid=((0,90,40),))
    fog(0.0005,(1.0,0.82,0.68),2200); camera((-70,-160,40),(10,90,30),lens=40)
elif shot=='banner':     # walkway of the conquered ramparts, red banners, city below at golden hour
    sc=reset(R,48); M=common_mats(); sky(5,100,0.35,dust=2.5); sun(5,100,5.5,(1,0.6,0.34))
    box((0,0,4),(4,80,8),M['stone'],bevel=0.05)                       # wall body along +y
    for k in range(40): box((1.7,-38+k*2,8.75),(0.6,1.1,1.5),M['stone'],bevel=0.03)   # merlons (outer side)
    box((-1.6,0,8.3),(0.5,80,0.6),M['stone'])                        # inner parapet
    for k,yy in enumerate((30,46)): cyl((0.5,yy,7),4,14,M['stone'],verts=28); cyl((0.5,yy,14.4),4.5,0.8,M['stone'],verts=28)
    for i,yy in enumerate((3,10,17,30)): banner((1.6,yy,8.5),5,2.4,(0.52,0.03,0.03),i)
    sil=mat("sil",(0.04,0.035,0.03),0.9); tb=mat("tb",(0.7,0.66,0.58),0.9)
    for yy in (14,26): figure((0,yy,8),1.8,sil,tb)
    terrain(1600,140,40,0.005,4,(300,200,-25),mat("plain",(0.18,0.2,0.1),0.95,noise=0.35,noise_scale=0.03))
    town(M,120,120,240,80,6,4,9); early_mosque(M,110,150,1.6); scatter_trees(90,110,110,110,7)
    fog(0.0006,(1.0,0.78,0.58),2400); camera((-1.0,-12,10.6),(6,25,8.0),lens=28,dof=18,fstop=5.6)
elif shot=='city':       # street level inside the new capital, morning light on the domes
    sc=reset(R,48); M=common_mats(); sky(9,120,0.4,dust=2.0); sun(9,120,4.0,(1,0.72,0.5))
    terrain(500,120,22,0.012,2,(0,60,-2),mat("hill",(0.2,0.22,0.12),0.9,noise=0.3,noise_scale=0.05))
    box((0,60,0.05),(400,400,0.1),mat("cobble",(0.42,0.38,0.33),0.9,noise=0.5,noise_scale=40,bump=0.8))
    walls(M,0,90,70,14); early_mosque(M,8,96,0.9); town(M,0,90,70,26,4,avoid=((8,96,14),(-14,50,8)))
    scatter_trees(60,-10,60,40,5,avoid=((8,96,16),(-14,50,9)))
    terrain(1600,180,260,0.0035,7,(0,900,-10),height_mat("mt",(0.18,0.2,0.12),(0.32,0.28,0.24),(0.95,0.96,1.0),110,230),falloff=lambda x,y: max(0,min(1,(y+200)/700)))
    sil=mat("sil2",(0.12,0.08,0.06),0.9); tb=mat("tb2",(0.8,0.76,0.68),0.9)
    for (x,y) in ((-12,60),(-9,66),(-15,70)): figure((x,y,0),1.75,sil,tb)
    fog(0.0006,(1.0,0.85,0.7),2000); camera((-16,40,2.2),(6,96,10),lens=30,dof=30,fstop=6)
elif shot=='coins':      # first akçe, macro
    sc=reset(R,64); w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0.01,0.008,0.006,1)
    wood=mat("wood",(0.25,0.13,0.06),0.55,noise=0.5,noise_scale=40,bump=0.3); box((0,0,-0.01),(1.2,1.2,0.02),wood)
    silver=mat("silver",(0.85,0.85,0.86),0.32,1.0,noise=0.25,noise_scale=60,bump=0.6); r=random.Random(5)
    for i in range(18):
        x,y=r.gauss(0,0.03),r.gauss(0.02,0.03); bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=0.0095*r.uniform(0.9,1.1),depth=0.0015,location=(x,y,0.001+i*0.0005),rotation=(r.uniform(-0.15,0.15),r.uniform(-0.15,0.15),r.uniform(0,6)))
        o=bpy.context.object; obj(o,silver,False); bv=o.modifiers.new('b','BEVEL'); bv.width=0.0003; bv.segments=2
        for v in o.data.vertices: v.co.x*=1+r.uniform(-0.06,0.06); v.co.y*=1+r.uniform(-0.06,0.06)
    bpy.ops.object.light_add(type='POINT',location=(0.12,-0.05,0.09)); l=bpy.context.object; l.data.energy=2.5; l.data.color=(1,0.6,0.3); l.data.shadow_soft_size=0.02
    cyl((0.12,-0.05,0.04),0.012,0.08,mat("wax",(0.9,0.85,0.7),0.6),verts=16)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006,location=(0.12,-0.05,0.092)); f=bpy.context.object; f.scale.z=2.2; obj(f,mat("flame",(1,0.7,0.3),emit=(1,0.6,0.25),emit_str=40),True)
    bpy.ops.object.light_add(type='AREA',location=(-0.05,0.0,0.3)); a=bpy.context.object; a.data.energy=6; a.data.size=0.25; a.data.color=(1,0.85,0.7)
    camera((0.0,-0.07,0.095),(0.0,0.02,0.0),lens=60,dof=0.125,fstop=6)
elif shot=='aerial':     # state forming: aerial over the capital at golden hour
    sc=reset(R,40); M=common_mats(); sky(6,250,0.5,dust=2.5); sun(6,250,4.5,(1,0.65,0.4))
    terrain(1400,160,7,0.006,9,(0,0,-3),mat("plain",(0.14,0.2,0.08),0.95,noise=0.45,noise_scale=0.02))
    walls(M,0,40,90,0,40,(0,6.28)); town(M,0,40,320,55,21,4,9,avoid=((0,40,16),)); early_mosque(M,0,40,1.2)
    for k in range(5): early_mosque(M,random.Random(k).uniform(-120,120),random.Random(k+9).uniform(-60,140),0.7)
    scatter_trees(160,0,40,140,9,avoid=((0,40,20),)); fog(0.0004,(1.0,0.8,0.62),2400); camera((-120,-260,170),(0,60,0),lens=50)
elif shot=='dusk':       # ending: city at dusk with warm windows
    sc=reset(R,48); sc.view_settings.exposure=1.4; M=common_mats(); sky(-1.5,280,0.25,dust=3); sun(0.5,280,1.5,(1,0.45,0.25))
    terrain(1600,180,240,0.0035,7,(0,900,-10),height_mat("mt",(0.12,0.12,0.1),(0.22,0.2,0.2),(0.8,0.82,0.95),110,230),falloff=lambda x,y: max(0,min(1,(y+200)/700)))
    terrain(500,120,22,0.012,2,(0,60,-2),mat("hill",(0.12,0.13,0.09),0.9))
    walls(M,0,90,70,14); town(M,0,90,70,26,4,avoid=((0,90,14),)); early_mosque(M,8,96,0.9); town(M,-40,-10,90,45,8,3,7)
    r=random.Random(2)
    for i in range(70):
        bpy.ops.mesh.primitive_plane_add(size=0.9,location=(r.uniform(-90,60),r.uniform(-70,120),r.uniform(2,6)),rotation=(math.radians(90),0,r.uniform(0,6)))
        obj(bpy.context.object,mat("lamp%d"%(i%5),(1,0.6,0.25),emit=(1,0.55,0.2),emit_str=r.uniform(8,20)))
    scatter_trees(120,-20,30,80,5,avoid=((0,90,40),)); fog(0.0006,(0.6,0.55,0.75),2200); camera((-60,-170,34),(10,90,30),lens=40)
render(f"{out}/{shot}.png")
