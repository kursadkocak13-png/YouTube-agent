# Selimiye Camii (Edirne, 1568-1575) 3D test - Blender Cycles CPU. Free/GPL, no external assets.
# usage: python scene_selimiye.py <shot A|B|C|D|E|F> <outdir> [all|N] [res=540] [samples=24] [fps=15] [dur]
import sys, os, math, random, json, bpy, bmesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from bl_lib import *
from mathutils import Vector
import mathutils.noise as MN
shot, out = sys.argv[1:3]; only = sys.argv[3] if len(sys.argv) > 3 else 'all'
RES = int(sys.argv[4]) if len(sys.argv) > 4 else 540; SPP = int(sys.argv[5]) if len(sys.argv) > 5 else 24
FPS = int(sys.argv[6]) if len(sys.argv) > 6 else 15
DUR = float(sys.argv[7]) if len(sys.argv) > 7 else {'A': 9.0, 'B': 4.5, 'C': 6.0, 'D': 4.5, 'E': 7.0, 'F': 4.0, 'G': 8.5}[shot]
NF = int(round(DUR * FPS)); os.makedirs(out, exist_ok=True)
sc = reset((RES, int(RES * 16 / 9)), SPP); sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
sc.cycles.adaptive_threshold = 0.04; sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1
sc.cycles.transmission_bounces = 1; sc.cycles.volume_bounces = 0; sc.cycles.volume_step_rate = 4.0
sc.render.use_persistent_data = True; sc.view_settings.exposure = -0.1
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
except Exception: pass
random.seed(7)
def key(o, attr, f, v): setattr(o, attr, v); o.keyframe_insert(attr, frame=f)
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
# ---------------- materials ----------------
def stone_mat(name='stone', base=(0.74, 0.62, 0.46), scale=1.2):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.78
    tc = nt.nodes.new("ShaderNodeTexCoord"); br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = scale; br.inputs["Mortar Size"].default_value = 0.012; br.inputs["Brick Width"].default_value = 0.9; br.inputs["Row Height"].default_value = 0.45
    br.inputs["Color1"].default_value = (*base, 1); br.inputs["Color2"].default_value = (*[c * 0.88 for c in base], 1); br.inputs["Mortar"].default_value = (*[c * 0.7 for c in base], 1)
    br.offset = 0.5
    mp = nt.nodes.new("ShaderNodeMapping"); nt.links.new(tc.outputs["Object"], mp.inputs[0]); mp.inputs["Rotation"].default_value = (math.radians(90), 0, 0)
    nt.links.new(mp.outputs[0], br.inputs["Vector"])
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 3; n.inputs["Detail"].default_value = 8; nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 0.35
    nt.links.new(br.outputs["Color"], mx.inputs[6]); nt.links.new(n.outputs["Color"], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; nt.links.new(br.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m
STONE = stone_mat('stone', (0.60, 0.47, 0.33)); STONE2 = stone_mat('stone2', (0.52, 0.41, 0.29), 0.8)
LEAD = mat("lead", (0.26, 0.29, 0.31), 0.5, 0.35, noise=0.3, noise_scale=3, bump=0.05)
GOLD = mat("gold", (1.0, 0.72, 0.32), 0.25, 1.0)
WIN = mat("win", (0.025, 0.025, 0.03), 0.25)
MARBLE = mat("marble", (0.6, 0.57, 0.52), 0.35, noise=0.15, noise_scale=6)
TILE = mat("roof", (0.30, 0.10, 0.05), 0.8, noise=0.35, noise_scale=2, bump=0.2)
PLASTER = mat("plaster", (0.55, 0.46, 0.34), 0.85, noise=0.35, noise_scale=1.5)
TIMBER = mat("timber", (0.25, 0.16, 0.1), 0.8)
def tube(z, r, h, m, t=0.6, verts=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=h, location=(0, 0, z), end_fill_type='NOTHING'); o = bpy.context.object
    o.modifiers.new("s", "SOLIDIFY").thickness = t; return obj(o, m)
def annulus(z, r0, r1, m, n=64):
    me = bpy.data.meshes.new("ann"); bm = bmesh.new()
    a_ = [bm.verts.new((math.cos(k / n * 2 * math.pi) * r0, math.sin(k / n * 2 * math.pi) * r0, z)) for k in range(n)]
    b_ = [bm.verts.new((math.cos(k / n * 2 * math.pi) * r1, math.sin(k / n * 2 * math.pi) * r1, z)) for k in range(n)]
    for k in range(n): bm.faces.new((a_[k], a_[(k + 1) % n], b_[(k + 1) % n], b_[k]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("ann", me); bpy.context.collection.objects.link(o); me.materials.append(m)
    o.modifiers.new("s", "SOLIDIFY").thickness = 0.4; return o
def octprism(loc, r, h, m, n=8, r2=None, rot=0):
    o = cyl(loc, r, h, m, verts=n, r2=r2, smooth=False); o.rotation_euler.z = rot; return o
def ring_windows(x, y, z, r, n, w, h, m=WIN, off=0):
    for k in range(n):
        a = (k + off) / n * 2 * math.pi; box((x + math.cos(a) * r, y + math.sin(a) * r, z), (0.5, w, h), m, rot=(0, 0, a))
def facade_windows(x0, x1, y, z, n, w, h, axis='x'):
    for k in range(n):                       # arched window: rectangle + half-round head, stone frame
        t = x0 + (x1 - x0) * (k + 0.5) / n
        p = (t, y, z) if axis == 'x' else (y, t, z)
        box(p, (w, 0.6, h) if axis == 'x' else (0.6, w, h), WIN)
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=w / 2, depth=0.6, location=(p[0], p[1], z + h / 2)); c_ = bpy.context.object
        c_.rotation_euler = (math.radians(90), 0, 0) if axis == 'x' else (0, math.radians(90), 0); c_.data.materials.append(WIN)
        box((p[0], p[1], z + h / 2 + w / 2 + 0.25), (w + 0.6, 0.66, 0.5) if axis == 'x' else (0.66, w + 0.6, 0.5), STONE2)
def minaret(x, y, H=70.9, r=1.9):
    octprism((x, y, 11), r * 1.35, 22, STONE, 12)                       # polygonal base up to roof line
    octprism((x, y, 22 + (H - 30) / 2), r, H - 30, STONE, 12)             # fluted (12-faceted) shaft
    for hz in (38.0, 48.5, 58.0):                                          # three serefe (balconies)
        cyl((x, y, hz - 0.9), r, 1.8, STONE, verts=24, r2=r * 1.55)        # corbel (muqarnas approx.)
        cyl((x, y, hz + 0.1), r * 1.6, 0.25, STONE, verts=24)              # balcony floor
        cyl((x, y, hz + 0.75), r * 1.58, 1.1, STONE2, verts=24)            # parapet
        cyl((x, y, hz + 0.75), r * 1.45, 1.2, WIN, verts=24)               # hollow look
    octprism((x, y, 61.2), r * 0.9, 4.0, STONE, 12)
    cyl((x, y, 63.2 + (H - 2 - 63.2) / 2), r * 1.05, H - 2 - 63.2, LEAD, verts=16, r2=0.06)   # kalemtiras lead cone
    cyl((x, y, H - 0.6), 0.08, 2.6, GOLD, verts=6)
    for dz in (H - 1.5, H - 0.6): bpy.ops.mesh.primitive_uv_sphere_add(radius=0.28, location=(x, y, dz)); obj(bpy.context.object, GOLD, True)
def halfdome(loc, r, m, rot, squash=0.75):
    o = dome(loc, r, m, squash); o.rotation_euler.z = rot; return o
def selimiye(cx=0, cy=0, z0=0, courtyard=True, detail=True):
    """prayer hall centred on (cx,cy), qibla to -y, courtyard to +y. Dimensions approx. (dome ~31 m, minarets ~71 m)."""
    X = lambda x, y, z: (cx + x, cy + y, z0 + z)
    box(X(0, 0, 0), (52, 46, 1.2), STONE2)                                  # platform
    box(X(0, 0, 11), (46, 38, 22), STONE, bevel=0.15)                       # prayer hall walls
    box(X(0, 0, 22.3), (46.6, 38.6, 0.6), STONE2)                           # cornice
    if detail:
        for z, h, n1, n2 in ((5.0, 3.4, 5, 4), (14.5, 3.2, 5, 4)):
            facade_windows(-17, 17, cy - 19.05, z0 + z, n1, 1.8, h); facade_windows(-17, 17, cy + 19.05, z0 + z, n1, 1.8, h)
            facade_windows(-13, 13, cx - 23.05, z0 + z, n2, 1.8, h, 'y'); facade_windows(-13, 13, cx + 23.05, z0 + z, n2, 1.8, h, 'y')
        for s_ in (-1, 1):                    # wall buttress strips
            for u in (-11.5, 0.0, 11.5): box(X(u, s_ * 19.4, 11), (1.4, 0.8, 22), STONE2)
            for u in (-9.5, 9.5): box(X(s_ * 23.4, u, 11), (0.8, 1.4, 22), STONE2)
    octprism(X(0, 0, 24.5), 19.5, 5, STONE, 8, rot=math.radians(22.5))   # octagonal base
    for k in range(8):                                                     # 8 buttress turrets around the drum
        a = math.radians(22.5 + k * 45); px, py = math.cos(a) * 19.2, math.sin(a) * 19.2
        octprism(X(px, py, 27), 1.7, 8, STONE, 8); cyl(X(px, py, 32.2), 1.85, 2.6, LEAD, verts=16, r2=0.1); cyl(X(px, py, 33.8), 0.06, 1.2, GOLD, verts=6)
    for k in range(4):                                                     # corner semi-domes
        a = math.radians(45 + k * 90); halfdome(X(math.cos(a) * 14.5, math.sin(a) * 14.5, 22.6), 7.2, LEAD, a, 0.55)
    for s in (-1, 1):                                                      # lead-covered small domes over side galleries
        for k in range(4): dome(X(s * 20.5, -12 + k * 8, 22.6), 2.6, LEAD, 0.7)
    cyl(X(0, 0, 29.2), 16.6, 4.4, STONE, verts=48)                          # drum
    ring_windows(cx, cy, z0 + 29.2, 16.65, 24, 1.3, 2.4)
    dome(X(0, 0, 31.3), 16.4, LEAD, 0.72)                                   # main dome ~31 m internal span
    cyl(X(0, 0, 43.6), 0.6, 1.2, LEAD, verts=12)
    cyl(X(0, 0, 45.4), 0.1, 3.0, GOLD, verts=6)
    for dz in (44.6, 45.6): bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45, location=X(0, 0, dz)); obj(bpy.context.object, GOLD, True)
    cyl(X(0, 0, 47.1), 0.35, 0.12, GOLD, verts=12)
    for sx in (-1, 1):
        for sy in (-1, 1): minaret(cx + sx * 23.5, cy + sy * 19.5)
    if courtyard:                                                          # avlu with domed porticoes and sadirvan
        Y0, Y1, XW = 19.2, 63, 29
        box(X(0, (Y0 + Y1) / 2, 0.1), (2 * XW, Y1 - Y0, 0.6), MARBLE)
        for sx in (-1, 1): box(X(sx * XW, (Y0 + Y1) / 2, 4), (1.4, Y1 - Y0, 8), STONE)
        box(X(0, Y1, 4), (2 * XW, 1.4, 8), STONE); box(X(0, Y1 + 0.2, 6), (6, 1.6, 12), STONE)   # north gate
        facade_windows(-26, 26, cy + Y1 + 0.71, z0 + 3.5, 10, 1.4, 2.6)
        def portico(p0, p1, n, side):
            for k in range(n):
                t = (k + 0.5) / n; p = Vector(p0).lerp(Vector(p1), t)
                box(X(p.x, p.y, 6.4), (4.6, 4.6, 0.8), STONE2); dome(X(p.x, p.y, 6.8), 2.1, LEAD, 0.75)
                q = p + Vector(side) * 2.2; cyl(X(q.x, q.y, 3), 0.32, 6, MARBLE, verts=12)
        portico((-XW + 2.5, Y1 - 2.5), (XW - 2.5, Y1 - 2.5), 11, (0, -1))
        portico((-XW + 2.5, Y0 + 7.5), (-XW + 2.5, Y1 - 5), 7, (1, 0)); portico((XW - 2.5, Y0 + 7.5), (XW - 2.5, Y1 - 5), 7, (-1, 0))
        for k in range(5):                                                 # son cemaat yeri (larger domes)
            x = -18 + k * 9; box(X(x, Y0 + 3.2, 7.2), (8.6, 6, 0.9), STONE2); dome(X(x, Y0 + 3.2, 7.6), 3.4, LEAD, 0.75)
            cyl(X(x - 4.3, Y0 + 6.2, 3.6), 0.45, 7.2, MARBLE, verts=12)
        octprism(X(0, 41, 0.9), 3.4, 1.4, MARBLE, 8); octprism(X(0, 41, 1.9), 2.6, 0.8, MARBLE, 8)   # sadirvan
        for k in range(8):
            a = k / 8 * 2 * math.pi; cyl(X(math.cos(a) * 3.1, 41 + math.sin(a) * 3.1, 3.2), 0.12, 2.6, MARBLE, verts=8)
        octprism(X(0, 41, 4.6), 3.6, 0.3, TIMBER, 8); cyl(X(0, 41, 5.4), 3.9, 1.4, LEAD, verts=16, r2=0.3)
    # outer precinct (dis avlu) low wall
    for (a, b) in (((-75, -60), (75, -60)), ((75, -60), (75, 95)), ((75, 95), (-75, 95)), ((-75, 95), (-75, -60))):
        p, q = Vector(a), Vector(b); m_ = (p + q) / 2; d = q - p
        box(X(m_.x, m_.y, 1.6), (abs(d.x) + 1.2, abs(d.y) + 1.2, 3.2), STONE2)
# ---------------- town, land, trees ----------------
HILL = 12.0
def ground_h(x, y):
    n = MN.fractal(Vector((x * 0.0016 + 3.1, y * 0.0016, 0)), 0.7, 2.0, 5)
    base = 4 + n * 14 + max(0, (math.hypot(x, y) - 1500)) * 0.04          # far hills rise
    d = math.hypot(x, y - 15); hill = HILL * math.exp(-(d / 260) ** 2)
    h = base * (1 - math.exp(-(d / 180) ** 2)) + hill + (4 * math.exp(-(d / 180) ** 2))
    if d < 140: w_ = ease((d - 100) / 40); h = (HILL - 0.25) * (1 - w_) + h * w_   # flat terrace the mosque stands on
    ry = -520 + 90 * math.sin(x / 260) + 40 * math.sin(x / 97)               # river (Tunca) meander south of the hill
    rv = abs(y - ry)
    if rv < 70: h = h * ease(rv / 70) + (-2.0) * (1 - ease(rv / 70))
    return h
def land_mesh(size=7000, sub=280):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=sub, y_subdivisions=sub, size=size, location=(0, 0, 0)); o = bpy.context.object
    for v in o.data.vertices: v.co.z = ground_h(v.co.x, v.co.y)
    o.data.update(); bpy.ops.object.shade_smooth()
    m = bpy.data.materials.new("land"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.95
    tc = nt.nodes.new("ShaderNodeTexCoord"); n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 0.004; n.inputs["Detail"].default_value = 10
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    v = nt.nodes.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = 0.012; nt.links.new(tc.outputs["Object"], v.inputs["Vector"])   # field patches
    cr = nt.nodes.new("ShaderNodeValToRGB"); e = cr.color_ramp.elements
    e[0].color = (0.07, 0.10, 0.03, 1); e[1].color = (0.22, 0.17, 0.08, 1); e.new(0.5).color = (0.12, 0.13, 0.04, 1)
    mx = nt.nodes.new("ShaderNodeMath"); mx.operation = 'ADD'; nt.links.new(n.outputs["Fac"], mx.inputs[0]); nt.links.new(v.outputs["Distance"], mx.inputs[1])
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs[1].default_value = 0.5; mr.inputs[2].default_value = 1.3; nt.links.new(mx.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], cr.inputs[0])
    nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 0.8; nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.3; nt.links.new(n2.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    o.data.materials.append(m); return o
def river():
    bpy.ops.mesh.primitive_plane_add(size=7000, location=(0, 0, 0.0)); o = bpy.context.object
    m = bpy.data.materials.new("river"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.03, 0.05, 0.05, 1); b.inputs["Roughness"].default_value = 0.05
    tc = nt.nodes.new("ShaderNodeTexCoord"); n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 0.08; n.inputs["Detail"].default_value = 6
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"]); bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.08
    nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"]); o.data.materials.append(m)
_PROTO = {}
def proto(name, make):
    if name not in _PROTO:
        o = make(); o.hide_render = True; o.hide_viewport = True; o.location = (0, 0, -9999); _PROTO[name] = o
    return _PROTO[name]
def inst(p, loc, scale, rotz=0.0):
    o = bpy.data.objects.new(p.name + "_i", p.data); bpy.context.collection.objects.link(o)
    o.location = loc; o.scale = scale; o.rotation_euler.z = rotz
    for md in p.modifiers:
        m2 = o.modifiers.new(md.name, md.type)
        if md.type == 'DISPLACE': m2.texture = md.texture; m2.strength = md.strength
    return o
def _roof():
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.414, radius2=0, depth=1, location=(0, 0, 0)); r = bpy.context.object
    for v in r.data.vertices:
        X_, Y_ = v.co.x, v.co.y; v.co.x = (X_ - Y_) * 0.7071; v.co.y = (X_ + Y_) * 0.7071
    r.data.materials.append(TILE); return r
def _hbox(m):
    def f():
        bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0)); o = bpy.context.object; o.data.materials.append(m); return o
    return f
def _cyp():
    cypress(0, 0, 0, 1.0); return bpy.context.object
def _bush():
    T = tree_mats(); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1, location=(0, 0, 0)); o = bpy.context.object
    d = o.modifiers.new("d", "DISPLACE"); t = bpy.data.textures.get("bt2") or bpy.data.textures.new("bt2", 'CLOUDS'); t.noise_scale = 0.5; d.texture = t; d.strength = 0.45
    return obj(o, T['lf'], True)
def house(x, y, rng):
    z = ground_h(x, y); w, d, h = rng.uniform(6, 11), rng.uniform(6, 10), rng.uniform(4, 7.5); rot = rng.uniform(-0.3, 0.3) + rng.choice((0, math.pi / 2))
    inst(proto('hp', _hbox(PLASTER)) if rng.random() < 0.7 else proto('hs', _hbox(STONE2)), (x, y, z + h / 2 - 0.5), (w / 2, d / 2, h / 2), rot)
    inst(proto('roof', _roof), (x, y, z + h - 0.5 + 1.2), (w / 2 + 0.6, d / 2 + 0.6, 2.4), rot)
def tree_i(kind, x, y, z, h):
    if kind == 'c': inst(proto('cyp', _cyp), (x, y, z + h * 0.5), (h * 0.11, h * 0.11, h * 0.5))
    else: inst(proto('bush', _bush), (x, y, z + h * 0.6), (h * 0.3, h * 0.3, h * 0.26))
def town(n=1200, seed=3, avoid_r=98):
    rng = random.Random(seed)
    for i in range(n):
        a = rng.uniform(0, 2 * math.pi); d = avoid_r + abs(rng.gauss(0, 270))
        x, y = math.cos(a) * d * 1.2, 15 + math.sin(a) * d
        ry = -520 + 90 * math.sin(x / 260) + 40 * math.sin(x / 97)
        if abs(y - ry) < 85: continue
        house(x, y, rng)
        if rng.random() < 0.12: tree_i('b', x + rng.uniform(-9, 9), y + rng.uniform(-9, 9), ground_h(x, y) - 0.5, rng.uniform(7, 11))
        if rng.random() < 0.25: tree_i('c', x + rng.uniform(-8, 8), y + rng.uniform(-8, 8), ground_h(x, y) - 0.5, rng.uniform(9, 14))
def trees(n=400, seed=5):
    rng = random.Random(seed)
    for i in range(n):        # poplars & willows along the river, cypresses in the yards
        x = rng.uniform(-1800, 1800); ry = -520 + 90 * math.sin(x / 260) + 40 * math.sin(x / 97); y = ry + rng.choice((-1, 1)) * rng.uniform(72, 110)
        tree_i('c' if rng.random() < 0.4 else 'b', x, y, ground_h(x, y) - 0.5, rng.uniform(9, 15))
def small_mosques():   # a few distant period mosques (single dome + one minaret) - Edirne skyline
    for (x, y) in ((-620, 340), (540, 260), (-300, -260), (380, -300)):
        z = ground_h(x, y); box((x, y, z + 5), (16, 16, 10), STONE); cyl((x, y, z + 11), 7.4, 2, STONE, verts=32); dome((x, y, z + 12), 7.2, LEAD, 0.75)
        mx, my = x + 10, y + 7; octprism((mx, my, z + 14), 1.1, 28, STONE, 12); cyl((mx, my, z + 22), 1.6, 0.6, STONE, verts=16)
        cyl((mx, my, z + 30.5), 1.2, 5, LEAD, verts=12, r2=0.05)
def fog_box(density, size=9000, h=600):
    box((0, 0, h / 2 - 5), (size, size, h), None); o = bpy.context.object; m = bpy.data.materials.new("haze"); m.use_nodes = True; nt = m.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"]); v = nt.nodes.new("ShaderNodeVolumeScatter"); v.inputs["Density"].default_value = density
    v.inputs["Color"].default_value = (1, 0.86, 0.72, 1); v.inputs["Anisotropy"].default_value = 0.65
    nt.links.new(v.outputs[0], nt.nodes["Material Output"].inputs["Volume"]); o.data.materials.append(m); o.visible_shadow = False; return o
def cam_path(keys, lens=30):
    """keys: list of (frame, pos, target). Bezier-eased camera."""
    bpy.ops.object.empty_add(location=keys[0][2]); tg = bpy.context.object
    bpy.ops.object.camera_add(location=keys[0][1]); c = bpy.context.object; c.data.lens = lens; c.data.clip_end = 20000; c.data.clip_start = 0.3; sc.camera = c
    for f, p, t in keys: key(c, 'location', f, Vector(p)); key(tg, 'location', f, Vector(t))
    con = c.constraints.new('TRACK_TO'); con.target = tg; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'; return c, tg
def exterior(sun_el=3.2, sun_rot=240, haze=float(os.environ.get('HAZE', 0.00022)), town_on=True):
    sky(sun_el, sun_rot, 0.5, dust=3.2, air=1.3); sun(sun_el, sun_rot, 3.6, (1, 0.5, 0.26), 1.2); sc.view_settings.exposure = -0.35
    land_mesh(); river(); selimiye(0, 0, HILL)
    if town_on:
        town(); trees(); small_mosques(); rng = random.Random(9)
        for i in range(70):                                   # cypress & plane trees inside the outer precinct
            x, y = rng.uniform(-70, 70), rng.uniform(-56, 90)
            if abs(x) < 31 and -26 < y < 66: continue
            tree_i('c' if rng.random() < 0.6 else 'b', x, y, HILL, rng.uniform(8, 14))
    if haze: fog_box(haze)
# ---------------- shots ----------------
A0 = ((-300, -720, 125), (0, 10, 48))         # shared opening / closing pose (loop)
A1 = ((-95, -215, 62), (0, 15, 44))
if shot == 'A':      # drone approach over the plain and river at sunset
    exterior()
    cam_path([(1, *A0), (NF, *A1)], 32)
elif shot == 'F':    # pull back from the courtyard side to the opening pose -> loop
    exterior()
    k = [(1, (-95, -150, 52), (0, 12, 36)), (NF, *A0)]
    c, tg = cam_path(k, 30)
    for ob in (c, tg):
        for fc in getattr(ob.animation_data.action, 'fcurves', []) or []:
            for kp in fc.keyframe_points: kp.interpolation = 'BEZIER'; kp.easing = 'EASE_IN'
elif shot == 'G':    # slow golden-hour orbit around the mosque
    exterior(haze=float(os.environ.get('HAZE', 0.00015)))
    ks = []
    for i in range(7):
        t = i / 6; a = math.radians(-165 + 40 * t); r = 108 - 10 * t
        ks.append((1 + round((NF - 1) * t), (math.cos(a) * r, 15 + math.sin(a) * r, HILL + 20 + 8 * t), (0, 8, HILL + 30)))
    cam_path(ks, 28)
elif shot == 'B':    # minaret base -> tilt up to the lead cone
    exterior(haze=float(os.environ.get('HAZE', 0.00015)))
    cam_path([(1, (34.0, -31.0, HILL + 1.7), (23.5, -19.5, HILL + 10)), (NF, (33.0, -29.5, HILL + 1.7), (23.5, -19.5, HILL + 66))], 20)
elif shot == 'E':    # courtyard at golden hour, slow dolly toward the prayer hall
    exterior(haze=float(os.environ.get('HAZE', 0.00015)))
    cam_path([(1, (9, 58, HILL + 1.7), (0, 0, HILL + 30)), (NF, (4, 47, HILL + 1.9), (0, 0, HILL + 34))], 20)
elif shot == 'C':    # interior: looking up into the dome, light shafts through drum windows
    sc.world = None; sky(22, 200, 0.35, dust=1.5); sun(22, 200, 14.0, (1, 0.74, 0.5), 0.6)
    sc.view_settings.exposure = 1.0
    CREAM = mat("cream", (0.86, 0.8, 0.68), 0.7, noise=0.04, noise_scale=0.5)
    box((0, 0, -0.1), (60, 60, 0.2), mat("carpet", (0.36, 0.06, 0.05), 0.95, noise=0.4, noise_scale=12, bump=0.2))
    R = 22.5
    for k in range(8):               # octagonal outer walls with two rows of window openings
        a = math.radians(k * 45); cx_, cy_ = math.cos(a) * R, math.sin(a) * R; L = 2 * R * math.tan(math.pi / 8) + 0.6
        def wb(u, z, w, h):
            px = cx_ - math.sin(a) * u; py = cy_ + math.cos(a) * u; box((px, py, z), (1.2, w, h), CREAM, rot=(0, 0, a))
        wb(0, 2.5, L, 5); wb(0, 9.25, L, 2.5); wb(0, 15.5, L, 2.0); wb(0, 21.3, L, 1.8)
        for j, u in enumerate((-L / 2 + 1, -L / 4, 0, L / 4, L / 2 - 1)):
            wb(u, 6.75, 2.6 if j in (0, 4) else 2.2, 3.5); wb(u, 12.75, 2.6 if j in (0, 4) else 2.2, 4.5)
    annulus(22.4, 16.5, 34, CREAM)                                       # ceiling ring around the dome base
    def disc_ring(z, r0, r1, m):
        bpy.ops.mesh.primitive_circle_add(vertices=64, radius=r1, fill_type='NOTHING', location=(0, 0, z)); o = bpy.context.object
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.extrude_region_shrink_fatten(); bpy.ops.object.mode_set(mode='OBJECT')
        for v in o.data.vertices[64:]: v.co.x *= r0 / r1; v.co.y *= r0 / r1
        o.data.materials.append(m); return o
    PIER = stone_mat('pier', (0.85, 0.78, 0.66), 2.0)
    for k in range(8):               # 8 piers carrying the dome, arches between them
        a = math.radians(22.5 + k * 45); octprism((math.cos(a) * 15.4, math.sin(a) * 15.4, 11), 1.5, 22, PIER, 8)
        a2 = math.radians(22.5 + (k + 0.5) * 45); span = 2 * 15.4 * math.sin(math.radians(22.5))
        bpy.ops.mesh.primitive_torus_add(major_radius=span / 2, minor_radius=0.7, major_segments=32, minor_segments=8, location=(0, 0, 0)); t = bpy.context.object
        bm = bmesh.new(); bm.from_mesh(t.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -0.05], context='VERTS'); bm.to_mesh(t.data); bm.free()
        t.rotation_euler = (math.radians(90), 0, a2 + math.pi / 2); t.location = (math.cos(a2) * 14.3, math.sin(a2) * 14.3, 19.5); t.data.materials.append(PIER)
        bpy.ops.object.shade_smooth()
    tube(21.3, 16.8, 0.8, CREAM, 1.4)
    for k in range(24):              # drum: wall segments with open windows between
        a = (k + 0.5) / 24 * 2 * math.pi; box((math.cos(a) * 16.2, math.sin(a) * 16.2, 24.4), (1.2, 2.6, 5.4), CREAM, rot=(0, 0, a))
    tube(27.55, 16.9, 0.9, PIER, 1.4)
    # painted dome: concentric bands, petal rosette, central medallion
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=15.9, location=(0, 0, 28)); dm = bpy.context.object
    bm = bmesh.new(); bm.from_mesh(dm.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.01], context='VERTS'); bm.to_mesh(dm.data); bm.free(); dm.scale.z = 0.92
    bpy.ops.object.shade_smooth(); s_ = dm.modifiers.new("s", "SOLIDIFY"); s_.thickness = 0.6
    m = bpy.data.materials.new("domepaint"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.75
    tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], sp.inputs[0])
    def M(op, a_, b_=None, v=None):
        n = nt.nodes.new("ShaderNodeMath"); n.operation = op
        for i, x in enumerate((a_, b_)):
            if x is None: continue
            if isinstance(x, (int, float)): n.inputs[i].default_value = x
            else: nt.links.new(x, n.inputs[i])
        return n.outputs[0]
    rr = M('SQRT', M('ADD', M('MULTIPLY', sp.outputs[0], sp.outputs[0]), M('MULTIPLY', sp.outputs[1], sp.outputs[1])))
    ang = M('ARCTAN2', sp.outputs[1], sp.outputs[0])
    petal = M('MULTIPLY', M('ADD', M('SINE', M('MULTIPLY', ang, 32.0)), 1.0), 0.5)
    band = M('MULTIPLY', M('ADD', M('SINE', M('MULTIPLY', rr, 2.2)), 1.0), 0.5)
    rn = M('DIVIDE', rr, 15.9)
    cr = nt.nodes.new("ShaderNodeValToRGB"); e = cr.color_ramp.elements; cr.color_ramp.interpolation = 'CONSTANT'
    e[0].position = 0.0; e[0].color = (0.32, 0.06, 0.05, 1)          # central medallion red
    e[1].position = 0.97; e[1].color = (0.12, 0.08, 0.05, 1)
    for p, c_ in ((0.07, (0.85, 0.75, 0.5)), (0.10, (0.07, 0.17, 0.32)), (0.18, (0.86, 0.8, 0.66)), (0.42, (0.62, 0.22, 0.1)), (0.45, (0.86, 0.8, 0.66)), (0.72, (0.07, 0.17, 0.32)), (0.76, (0.86, 0.8, 0.66))):
        e.new(p).color = (*c_, 1)
    nt.links.new(rn, cr.inputs[0])
    pat = M('MULTIPLY', petal, band); mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = 'RGBA'; mx.inputs[7].default_value = (0.55, 0.18, 0.08, 1)
    msk = M('MULTIPLY', M('GREATER_THAN', pat, 0.55), M('MULTIPLY', M('GREATER_THAN', rn, 0.2), M('LESS_THAN', rn, 0.7)))
    nt.links.new(msk, mx.inputs[0]); nt.links.new(cr.outputs[0], mx.inputs[6]); nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    dm.data.materials.append(m)
    box((0, 0, 60), (80, 80, 2), CREAM)                                   # lid (blocks sky light from above)
    # god-ray volume inside
    VOL = False
    if VOL: cyl((0, 0, 20), 22, 40, None, verts=32); vo = bpy.context.object; vm = bpy.data.materials.new("air"); vm.use_nodes = True; nt2 = vm.node_tree
    if VOL: nt2.nodes.remove(nt2.nodes["Principled BSDF"]); vs = nt2.nodes.new("ShaderNodeVolumeScatter"); vs.inputs["Density"].default_value = 0.008; vs.inputs["Anisotropy"].default_value = 0.55
    if VOL: nt2.links.new(vs.outputs[0], nt2.nodes["Material Output"].inputs["Volume"]); vo.data.materials.append(vm); vo.visible_shadow = False
    sc.cycles.volume_bounces = 0
    c, tg = cam_path([(1, (0, -10, 1.6), (0, 7, 34)), (NF, (1.5, -6.5, 1.6), (4, 8, 38))], 14)
elif shot == 'D':    # Ayasofya vs Selimiye: side-by-side silhouette comparison at sunset
    sky(3.0, 35, 0.5, dust=3.0, air=1.4); sun(3.0, 35, 3.2, (1, 0.52, 0.28), 1.0)     # low sun behind-left -> rim light
    box((0, 0, -0.5), (6000, 6000, 1), mat("plain", (0.06, 0.07, 0.03), 0.95, noise=0.4, noise_scale=0.3))
    AYA = mat("aya", (0.55, 0.32, 0.22), 0.85, noise=0.3, noise_scale=1.5, bump=0.1)
    AX = -46
    # --- Ayasofya (simplified massing): big rectangular body, buttresses, shallow ribbed dome with window ring, semi-domes E/W, 4 minarets
    box((AX, 0, 14), (64, 70, 28), AYA)
    for sx in (-1, 1):
        for sy in (-1, 1): box((AX + sx * 20, sy * 26, 20), (10, 8, 40), AYA)
    cyl((AX, 0, 41), 17.2, 4, AYA, verts=40); ring_windows(AX, 0, 41.3, 17.25, 40, 1.0, 1.8)
    dome((AX, 0, 42.8), 16.2, LEAD, 0.52)
    for sy in (-1, 1): halfdome((AX, sy * 17, 30), 15, LEAD, 0, 0.5)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = AX + sx * 33, sy * 38; octprism((x, y, 26), 2.2, 52, AYA, 12); cyl((x, y, 42), 3.2, 1, AYA, verts=16)
            cyl((x, y, 57), 2.3, 10, LEAD, verts=16, r2=0.05)
    # --- Selimiye, same scale
    selimiye(40, 0, 0, courtyard=False, detail=False)
    c, tg = cam_path([(1, (-14, -235, 12), (-10, 0, 56)), (NF, (-6, -215, 11), (-6, 0, 56))], 21)
    proj = {}
    from bpy_extras.object_utils import world_to_camera_view
    for f in range(1, NF + 1):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); ce = c.evaluated_get(dg)
        P = lambda p: tuple(round(v, 4) for v in world_to_camera_view(sc, ce, Vector(p))[:2])
        proj[f] = dict(a=[P((AX - 15.5, 0, 46)), P((AX + 15.5, 0, 46)), P((AX, 0, 51.3))], s=[P((40 - 15.6, 0, 37)), P((40 + 15.6, 0, 37)), P((40, 0, 43.2))])
    json.dump(proj, open(f"{out}/D_proj.json", "w"))
if shot in ('A', 'F', 'B', 'E', 'G'):
    sc.cycles.volume_step_rate = 8.0
sc.render.filepath = f"{out}/{shot}_"
if only == 'all':
    import time; t = time.time()
    for f in range(1, NF + 1):
        p = f"{out}/{shot}_{f:04d}.png"
        if os.path.exists(p): continue
        sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
        print("frame", shot, f, "/", NF, round(time.time() - t, 1), flush=True)
else:
    import time; sc.frame_set(int(only)); t = time.time(); sc.render.filepath = f"{out}/{shot}_test{only}.png"; bpy.ops.render.render(write_still=True); print("frame time", shot, round(time.time() - t, 1), "s", flush=True)
