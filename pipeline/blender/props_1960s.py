# Accurate period props built from primitives: F-100 Super Sabre, HGU-2/P pilot helmet.
import bpy, bmesh, math
from mathutils import Vector
from bl_lib import mat, cyl, box, obj
def _join(objs,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); o=bpy.context.object; o.name=name; return o
def _wing(pts,thick,z,m,mirror=True):
    """pts: planform polygon (x forward, y out). returns mesh object(s)."""
    out=[]
    for s in ((1,-1) if mirror else (1,)):
        me=bpy.data.meshes.new("w"); bm=bmesh.new()
        top=[bm.verts.new((x,y*s,z+thick*(1-abs(y)/max(1e-3,max(abs(q[1]) for q in pts))*0.6))) for x,y in pts]
        bot=[bm.verts.new((x,y*s,z-thick*0.3)) for x,y in pts]
        bm.faces.new(top); bm.faces.new(bot[::-1])
        for i in range(len(pts)): j=(i+1)%len(pts); bm.faces.new((top[i],top[j],bot[j],bot[i]))
        bm.normal_update(); bm.to_mesh(me); o=bpy.data.objects.new("w",me); bpy.context.collection.objects.link(o); o.data.materials.append(m); out.append(o)
    return out
def f100(loc=(0,0,0),rot=(0,0,0),scale=1.0,gear=True):
    """North American F-100 Super Sabre, ~15 m long, x = forward."""
    metal=bpy.data.materials.get("f100metal") or mat("f100metal",(0.78,0.79,0.8),0.28,1.0,noise=0.08,noise_scale=3,bump=0.02)
    dark=bpy.data.materials.get("f100dark") or mat("f100dark",(0.02,0.02,0.02),0.6)
    glass=bpy.data.materials.get("f100glass") or mat("f100glass",(0.1,0.12,0.14),0.05,0.3)
    burnt=bpy.data.materials.get("f100burnt") or mat("f100burnt",(0.25,0.2,0.18),0.35,1.0)
    red=bpy.data.materials.get("trred") or mat("trred",(0.6,0.02,0.03),0.5); white=bpy.data.materials.get("trwhite") or mat("trwhite",(0.9,0.9,0.9),0.5)
    parts=[]
    # fuselage: lofted rings (x, half-width, half-height, z-offset)
    prof=[(7.6,0.55,0.42,0.05),(7.3,0.64,0.5,0.03),(6.0,0.72,0.66,0),(4.0,0.78,0.78,0),(1.0,0.8,0.82,0),(-2.5,0.8,0.8,0),(-5.0,0.7,0.7,0),(-6.8,0.6,0.6,0),(-7.4,0.56,0.56,0)]
    me=bpy.data.meshes.new("fus"); bm=bmesh.new(); N=32; rings=[]
    for x,hw,hh,zo in prof: rings.append([bm.verts.new((x,hw*math.cos(a),zo+hh*math.sin(a))) for a in [i/N*2*math.pi for i in range(N)]])
    for r0,r1 in zip(rings,rings[1:]):
        for i in range(N): j=(i+1)%N; bm.faces.new((r0[i],r0[j],r1[j],r1[i]))
    bm.normal_update(); bm.to_mesh(me); fus=bpy.data.objects.new("fus",me); bpy.context.collection.objects.link(fus); fus.data.materials.append(metal)
    bpy.context.view_layer.objects.active=fus; fus.select_set(True); bpy.ops.object.shade_smooth(); parts.append(fus)
    # oval nose intake: dark disc + lip ring
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=1,depth=0.05,location=(7.58,0,0.05),rotation=(0,math.radians(90),0)); d=bpy.context.object; d.scale=(0.40,0.5,1); obj(d,dark); parts.append(d)
    bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=0.06,location=(7.6,0,0.05),rotation=(0,math.radians(90),0)); t=bpy.context.object; t.scale=(0.42,0.54,1); obj(t,metal,True); parts.append(t)
    # pitot boom under intake
    parts.append(cyl((8.3,0,-0.32),0.025,1.4,metal,verts=8)); parts[-1].rotation_euler=(0,math.radians(90),0)
    # canopy bubble + dorsal spine
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=1,location=(3.4,0,0.72)); c=bpy.context.object; c.scale=(1.45,0.48,0.5); obj(c,glass,True); parts.append(c)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=1,location=(0.3,0,0.66)); sp=bpy.context.object; sp.scale=(3.4,0.32,0.34); obj(sp,metal,True); parts.append(sp)
    # wings: 45 deg leading-edge sweep, low-mid
    parts+=_wing([(1.6,0.7),(-4.1,6.0),(-5.6,6.0),(-3.6,0.7)],0.12,-0.25,metal)
    # horizontal tail (low, swept)
    parts+=_wing([(-5.2,0.5),(-7.6,2.8),(-8.5,2.8),(-7.4,0.5)],0.06,-0.35,metal)
    # vertical tail: tall, swept
    me=bpy.data.meshes.new("fin"); bm=bmesh.new(); th=0.07
    pts=[(-4.0,0.6),(-7.4,3.4),(-8.6,3.4),(-7.6,0.6)]
    a=[bm.verts.new((x,th,z)) for x,z in pts]; b=[bm.verts.new((x,-th,z)) for x,z in pts]; bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(4): j=(i+1)%4; bm.faces.new((a[i],a[j],b[j],b[i]))
    bm.to_mesh(me); fin=bpy.data.objects.new("fin",me); bpy.context.collection.objects.link(fin); fin.data.materials.append(metal); parts.append(fin)
    # exhaust nozzle
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=0.5,depth=0.6,location=(-7.6,0,0),rotation=(0,math.radians(90),0)); n=bpy.context.object; obj(n,burnt,True); parts.append(n)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=0.42,depth=0.05,location=(-7.92,0,0),rotation=(0,math.radians(90),0)); obj(bpy.context.object,dark); parts.append(bpy.context.object)
    # Turkish Air Force roundels (red ring, white centre) on fuselage sides and wings
    for (x,y,z,rx) in ((-3.0,0.81,0.05,90),(-3.0,-0.81,0.05,-90)):
        for r,m,dy in ((0.42,red,0),(0.2,white,0.004)):
            bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r,depth=0.01,location=(x,y+(dy if y>0 else -dy),z),rotation=(math.radians(rx),0,0)); obj(bpy.context.object,m); parts.append(bpy.context.object)
    for s in (1,-1):
        for r,m,dz in ((0.55,red,0),(0.26,white,0.005)):
            bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r,depth=0.01,location=(-3.6,4.2*s,-0.09+dz)); obj(bpy.context.object,m); parts.append(bpy.context.object)
    if gear:
        for (x,y) in ((5.2,0),(-2.2,1.6),(-2.2,-1.6)):
            parts.append(cyl((x,y,-1.05),0.05,1.2,metal,verts=8))
            bpy.ops.mesh.primitive_torus_add(major_radius=0.3,minor_radius=0.12,location=(x,y,-1.6),rotation=(math.radians(90),0,0)); obj(bpy.context.object,dark,True); parts.append(bpy.context.object)
    o=_join(parts,"F100"); o.location=loc; o.rotation_euler=rot; o.scale=(scale,)*3
    if gear: o.location.z+=1.75*scale
    return o
def hgu2p(loc=(0,0,0),rot=(0,0,0),s=1.0):
    """HGU-2/P jet pilot helmet (1960s): white shell, visor housing, dark visor, green oxygen mask + hose."""
    shell=mat("shell",(0.92,0.92,0.9),0.35,noise=0.05,noise_scale=20,bump=0.02); visor=mat("visor",(0.05,0.06,0.04),0.05,0.4)
    rub=mat("rubber",(0.13,0.16,0.10),0.7); strap=mat("strap",(0.25,0.15,0.07),0.8); metal=mat("hw",(0.6,0.6,0.62),0.3,1.0)
    P=[]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=0.14,location=(0,0,0.0)); h=bpy.context.object; h.scale=(1.08,0.95,1.12)
    bm=bmesh.new(); bm.from_mesh(h.data)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.co.x>0.035 and v.co.z<0.05 and abs(v.co.y)<0.11) or v.co.z<-0.08],context='VERTS'); bm.to_mesh(h.data)
    sol=h.modifiers.new("s","SOLIDIFY"); sol.thickness=0.008; obj(h,shell,True); P.append(h)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=0.158,location=(0,0,0.0)); vh=bpy.context.object; vh.scale=(1.08,0.95,1.12)
    bm=bmesh.new(); bm.from_mesh(vh.data); bmesh.ops.delete(bm,geom=[q for q in bm.verts if not (q.co.x>-0.02 and 0.055<q.co.z<0.12)],context='VERTS'); bm.to_mesh(vh.data)
    vs=vh.modifiers.new("s","SOLIDIFY"); vs.thickness=0.012; obj(vh,shell,True); P.append(vh)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=0.15,location=(0.03,0,0.02)); v=bpy.context.object; v.scale=(0.95,1.0,0.75)
    bm=bmesh.new(); bm.from_mesh(v.data); bmesh.ops.delete(bm,geom=[q for q in bm.verts if q.co.x<0.06 or q.co.z<-0.02 or q.co.z>0.11],context='VERTS'); bm.to_mesh(v.data); obj(v,visor,True); P.append(v)
    bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=0.06,radius2=0.03,depth=0.09,location=(0.16,0,-0.07),rotation=(0,math.radians(100),0)); obj(bpy.context.object,rub,True); P.append(bpy.context.object)
    for k in range(14):   # corrugated hose
        bpy.ops.mesh.primitive_torus_add(major_radius=0.022,minor_radius=0.009,location=(0.2+k*0.012,0.01*k,-0.11-k*0.016),rotation=(0,math.radians(60),0)); obj(bpy.context.object,rub,True); P.append(bpy.context.object)
    for y in (0.1,-0.1): P.append(cyl((0.08,y,-0.06),0.008,0.08,strap,verts=6)); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.012,location=(0.12,y*0.9,-0.04)); obj(bpy.context.object,metal); P.append(bpy.context.object)
    o=_join(P,"HGU2P"); o.location=loc; o.rotation_euler=rot; o.scale=(s,)*3; return o
