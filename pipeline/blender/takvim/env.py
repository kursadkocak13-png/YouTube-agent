# env.py — 1633 Sarayburnu gecesi: deniz, ay, yıldız, surlar, Sinan Paşa Köşkü, saray, servi, fişek, duman
from lib3 import *; from lib3 import _M
from actor import person
MOON=V((-160,900,330))
def world(sc,moon=True,k=1.0):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes; L=nt.links; bg=N['Background']
    tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0])
    cr=N.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.0; e[0].color=(.045,.085,.17,1); e[1].position=1; e[1].color=(.004,.008,.028,1); x=e.new(.12); x.color=(.034,.066,.15,1); x=e.new(.42); x.color=(.012,.024,.07,1); L.new(sp.outputs[2],cr.inputs[0])
    vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=95; L.new(tc.outputs['Generated'],vo.inputs['Vector'])
    ma=N.new('ShaderNodeMapRange'); ma.inputs[1].default_value=.0; ma.inputs[2].default_value=.085; ma.inputs[3].default_value=1; ma.inputs[4].default_value=0; L.new(vo.outputs['Distance'],ma.inputs[0])
    pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2; L.new(ma.outputs[0],pw.inputs[0])
    sc2=N.new('ShaderNodeSeparateColor'); L.new(vo.outputs['Color'],sc2.inputs[0]); p2=N.new('ShaderNodeMath'); p2.operation='POWER'; p2.inputs[1].default_value=5; L.new(sc2.outputs[0],p2.inputs[0])
    mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(pw.outputs[0],mu.inputs[0]); L.new(p2.outputs[0],mu.inputs[1]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=2.6; L.new(mu.outputs[0],m2.inputs[0])
    cb=N.new('ShaderNodeCombineColor'); [L.new(m2.outputs[0],cb.inputs[i]) for i in range(3)]
    ad=N.new('ShaderNodeMix'); ad.data_type='RGBA'; ad.blend_type='ADD'; ad.inputs[0].default_value=1; L.new(cr.outputs[0],ad.inputs[6]); L.new(cb.outputs[0],ad.inputs[7]); L.new(ad.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=k
    if moon:
        d=MOON.normalized(); m=mat('moonm','#000000',1); nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=6; nt.links.new(t.outputs['Object'],n.inputs['Vector'])
        r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.38; r.color_ramp.elements[0].color=(.55,.6,.66,1); r.color_ramp.elements[1].position=.62; r.color_ramp.elements[1].color=(1,.97,.88,1); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.9; m.cycles.emission_sampling='NONE'
        o=sph(d*3000,120,m,seg=48); o.visible_glossy=True
        s=light('SUN',(0,0,0),4.2*k,'#a9c4ff',.03); s.rotation_mode='QUATERNION'; s.rotation_quaternion=(-d).to_track_quat('-Z','Y')
def sea(y0=0,size=3000,z=0,amp=1.0):
    m=mat('sea','#04131f',.13); nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); H=None; b.inputs['IOR'].default_value=1.33; ws=[]
    for sc,st,di in((.16,1.9,3),(.55,1.0,3),(2.3,.26,2)):
        n=N.new('ShaderNodeTexNoise'); n.noise_dimensions='4D'; n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=di; L.new(tc.outputs['Object'],n.inputs['Vector']); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=st*amp; L.new(n.outputs[0],mu.inputs[0]); ws.append((n,sc))
        if H: a=N.new('ShaderNodeMath'); L.new(H,a.inputs[0]); L.new(mu.outputs[0],a.inputs[1]); H=a.outputs[0]
        else: H=mu.outputs[0]
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=1; L.new(H,bp.inputs['Height']); L.new(bp.outputs['Normal'],b.inputs['Normal'])
    o=mesh('sea',[(-size,y0,z),(size,y0,z),(size,y0+size,z),(-size,y0+size,z)],[(0,1,2,3)],m,smooth=False)
    def anim(t):
        for n,sc in ws: n.inputs['W'].default_value=t*(.35 if sc<.3 else .6 if sc<1 else 1.0)
    return o,anim
def stone(name='stone',c='#a08c70',haze=True): 
    if name in _M: return _M[name]
    m=mat(name,c,.85,haze=haze); nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'],mp.inputs[0]); br=N.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value=1.0; br.inputs['Brick Width'].default_value=1.1; br.inputs['Row Height'].default_value=.5; br.inputs['Mortar Size'].default_value=.018
    sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sx.inputs[0]); ad=N.new('ShaderNodeMath'); L.new(sx.outputs[0],ad.inputs[0]); L.new(sx.outputs[1],ad.inputs[1]); cb=N.new('ShaderNodeCombineXYZ'); L.new(ad.outputs[0],cb.inputs[0]); L.new(sx.outputs[2],cb.inputs[1]); L.new(cb.outputs[0],br.inputs['Vector'])
    k=lin(c); br.inputs['Color1'].default_value=(*k,1); br.inputs['Color2'].default_value=(*[v*.62 for v in k],1); br.inputs['Mortar'].default_value=(*[v*.25 for v in k],1)
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=6; L.new(tc.outputs['Object'],n.inputs['Vector']); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.8; L.new(br.outputs[0],mx.inputs[6]); L.new(n.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],b.inputs['Base Color'])
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.05; L.new(mx.outputs[2],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def paving(x0,x1,y0,y1,z,m,par=None): return box(((x0+x1)/2,(y0+y1)/2,z-.6),(x1-x0,y1-y0,1.2),m,par)
def dome(loc,r,m,par=None,sq=.62,al=True,gold=None):
    o=mesh('dome',*lathe([(r*math.cos(a),r*sq*math.sin(a)) for a in [pi/2*i/14 for i in range(15)]][:-1]+[(.001,r*sq)],40),m,par); o.location=loc
    if al: g=gold or mat('gold','#d9a441',.35,.9); cyl((loc[0],loc[1],loc[2]+r*sq),.035*r**.4,.32*r**.5,g,par,n=8); sph((loc[0],loc[1],loc[2]+r*sq+.2*r**.5),.09*r**.5,g,par,seg=10)
    return o
def kiosk(par,loc,rot=0):
    """Sinan Paşa (İncili) Köşkü: sur üstünde kemerli, kubbeli, geniş saçaklı"""
    o=empty('kiosk',par,loc); o.rotation_euler.z=rot; st=stone(); wh=mat('plas','#d8c7a4',.8,var=.12,vs=1.5,haze=True); ld=mat('lead','#5d6e7c',.45,.3,var=.15,vs=1.2,haze=True); wn=glow('win','#ff8420',2.6); ti=mat('tile','#1d6f86',.25,var=.3,vs=6,haze=True); wd=mat('eave','#5a3318',.7,haze=True)
    box((0,0,3),(13,9,6),st,o,bev=.1)
    for x in(-4.3,0,4.3): mesh('ar',*tube([(x-1.35,-4.52,0),(x-1.35,-4.52,2.8),(x-.8,-4.52,4),(x,-4.52,4.55),(x+.8,-4.52,4),(x+1.35,-4.52,2.8),(x+1.35,-4.52,0)],.16,8,30),wh,o); box((x,-4.42,1.9),(2.6,.3,3.8),mat('dark','#0b0a0c',.9),o)
    box((0,0,8.2),(12,8,4.4),wh,o,bev=.05)
    for x in(-4.6,-2.75,-.92,.92,2.75,4.6): box((x,-4.03,8.0),(1.0,.1,2.3),wn,o); box((x,-4.06,9.3),(1.15,.1,.28),ti,o); [box((x+q,-4.1,8.0),(.05,.05,2.3),wd,o) for q in(-.25,0,.25)]; [box((x,-4.1,8.0+q),(1,.05,.05),wd,o) for q in(-.5,.2)]
    for sx in(-1,1):
        for y in(-2.4,0,2.4): box((sx*6.03,y,8.0),(.1,1.0,2.3),wn,o); box((sx*6.06,y,9.3),(.1,1.15,.28),ti,o)
    box((0,0,6.15),(12.6,8.6,.3),ti,o); box((0,0,10.55),(15,11,.22),wd,o); mesh('rf',*rings([[V((a*7.4,b*5.4,10.66)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[V((a*3.4,b*3.2,11.9)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]]),ld,o,smooth=False); cyl((0,0,11.7),3.15,.9,wh,o); dome((0,0,12.55),3.1,ld,o,.75); return o
def wall(par,x0,x1,y,h=6,t=2,towers=()):
    st=stone(); box(((x0+x1)/2,y,h/2),(x1-x0,t,h),st,par); n=int((x1-x0)/1.5)
    vs=[];fs=[]
    for i in range(n):
        x=x0+1.5*i+.4; b=len(vs); vs+=[(x+a*.8,y-t/2+c*.6,h+d*1.0) for d in(0,1) for c in(0,1) for a in(0,1)]; fs+=[tuple(b+k for k in f) for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    mesh('mer',vs,fs,st,par,smooth=False)
    for x in towers:
        box((x,y,h*.7),(5,5,h*1.4),st,par)
        for a in range(4):
            for q in(-1,1): box((x-1.9+a*1.27,y+q*2.3,h*1.4+.45),(.75,.45,.9),st,par); box((x+q*2.3,y-1.9+a*1.27,h*1.4+.45),(.45,.75,.9),st,par)
_cy=None
def cypress(par,loc,h,seed=0):
    global _cy
    m=mat('cyp','#0f2416',.9,var=.5,vs=2,haze=True)
    R=random.Random(seed%5); key='cy%d'%(seed%5)
    if key not in bpy.data.meshes:
        pr=[(max(.004,.5*math.sin(pi*min(1,(i/22)**.62))**.9),i/22) for i in range(23)]; vf=lathe(pr,22); me=bpy.data.meshes.new(key); vs=[(v.x*(1+.35*MN.noise(V((v.x*5+seed%5,v.y*5,v.z*16)))),v.y*(1+.35*MN.noise(V((v.x*5,v.y*5+3,v.z*16)))),v.z) for v in vf[0]]; setmesh(me,vs,vf[1]); me.materials.append(m)
    o=bpy.data.objects.new('cy',bpy.data.meshes[key]); o.location=loc; o.scale=(h*.26,h*.26,h); return link(o,par)
def palace(par,y=-105,z=16):
    """Topkapı silueti: kubbeler, mutfak bacaları; Ayasofya uzakta (4 minare, 1633)"""
    st=stone('pst','#8d7d68'); wh=mat('plas','#d8c7a4',.8,var=.12,vs=1.5,haze=True); ld=mat('lead','#5d6e7c',.45,.3,var=.15,vs=1.2,haze=True); wn=glow('win','#ff8420',2.6); g=mat('gold','#d9a441',.35,.9); r=random.Random(5)
    # tepe
    vs=[];n=60;q=16
    for j in range(q+1):
        for i in range(n+1):
            x=-190+380*i/n; f=j/q; yy=-32-190*f; vs.append((x,yy,z*ease(f*1.35)*(1-.45*(abs(x)/190)**2)+1.3*MN.noise(V((x*.06,yy*.06,0)))))
    mesh('hill',vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(q) for i in range(n)],mat('hill','#1c2616',.95,var=.4,vs=.3,haze=True),par)
    for i,(x,w,h) in enumerate(((-62,18,8),(-42,14,9),(-24,20,7.5),(-2,16,10),(17,18,8),(38,22,7),(60,16,8.5))):
        yy=y-6*(i%3); zz=z*.93; box((x,yy,zz+h/2-2),(w,13,h+4),wh,par)
        for k in range(int(w/3)): 
            if r.random()<.75: box((x-w/2+1.8+k*3,yy+6.55,zz+h*.55),(.9,.1,1.7),wn,par)
        for k in range(max(1,int(w/8))): xx=x-w/2+w*(k+.5)/max(1,int(w/8)); cyl((xx,yy,zz+h-.2),3.3,1.3,wh,par); dome((xx,yy,zz+h+1),3.3,ld,par,.7,gold=g)
    for i in range(9): x=48+4.6*i; cyl((x,y-20,z*.9),1.7,8.5,st,par,r2=1.0,n=12); mesh('k',*lathe([(1.25,0),(1.2,.4),(.001,2.0)],12),ld,par).location=(x,y-20,z*.9+8.4)
    # Ayasofya
    ax,ay,az=-118,-250,8; box((ax,ay,az+9),(52,48,22),st,par); cyl((ax,ay,az+19),18,5,st,par,n=48); dome((ax,ay,az+23.6),17.5,ld,par,.72,gold=g); 
    for sx in(-1,1): dome((ax+sx*19,ay,az+16),13,ld,par,.7,False)
    for dx,dy in((-31,27),(31,27),(-31,-27),(31,-27)): cyl((ax+dx,ay+dy,az-2),2.3,46,st,par,r2=1.9,n=16); cyl((ax+dx,ay+dy,az+30),3.0,1.2,st,par,n=16); mesh('kul',*lathe([(2.2,0),(.02,12)],16),ld,par).location=(ax+dx,ay+dy,az+44)
    for i in range(70):
        x=r.uniform(-170,170); f=r.random(); yy=-38-60*f*1.6; cypress(par,(x,yy,z*ease(min(1,(-yy-32)/190*1.35))*(1-.45*(abs(x)/190)**2)-1),r.uniform(8,15),r.randrange(99))
def torch(par,loc,h=2.2,L=True):
    ir=mat('iron','#4a4743',.42,.85); o=empty('torch',par,loc); cyl((0,0,0),.03,h,mat('wood2','#7a4d27',.55),o,n=10); mesh('bs',*lathe([(.05,h-.05),(.13,h+.12),(.14,h+.2),(.12,h+.2),(.04,h)],14),ir,o)
    fl=[mesh('fl',*lathe([(.004,-.62),(.055*k,-.40),(.1*k,-.2),(.085*k,-.08),(.02,0)],14),jet('fire%d'%i,.6,(3,6,12)[i]),o) for i,(k,c,s) in enumerate(((1,'#ff5200',2.6),(.68,'#ff8a10',5),(.36,'#ffc850',10)))]
    for f in fl: f.location.z=h+.12
    l=light('POINT',(0,0,h+.45),60,'#ff8a35',.12,o) if L else None; ph=random.random()*50
    def an(t):
        for i,f in enumerate(fl): f.scale=(1,1,-(.95+.25*MN.noise(V((t*7+ph,i*3,0))))*(1-.16*i)); f.rotation_euler=(.18*MN.noise(V((t*5+ph,i,5))),.18*MN.noise(V((t*5+ph,i,9))),t*3)
        if l: l.data.energy=60*(1+.35*MN.noise(V((t*8+ph,0,3))))
    return an
_pf=None
class Puffs:
    """duman topakları: hacim yerine yumuşak gürültülü küreler; emisyon ile ateş ışığı"""
    def __init__(s,n,col='#8a8580',par=None,glowc=None,seed=1):
        s.n=n; r=random.Random(seed); s.r=r; s.o=[]; m=mat('puff'+col+str(glowc),col,1,var=.25,vs=3,haze=True,emit=glowc,es=.6 if glowc else 0)
        for k in range(4):
            key='pf%d%s%s'%(k,col,glowc)
            if key not in bpy.data.meshes:
                vf=lathe([(max(math.sin(pi*i/20),1e-4),-math.cos(pi*i/20)) for i in range(21)],36); me=bpy.data.meshes.new(key); vs=[]
                for v in vf[0]:
                    w=v.normalized(); d=1+.26*(1-abs(MN.noise(w*1.7+V((k*7,0,0))))*2)+.13*(1-abs(MN.noise(w*4+V((k*3,1,0))))*2); vs.append(w*d*.8)
                setmesh(me,vs,vf[1]); me.materials.append(m)
        for i in range(n):
            o=bpy.data.objects.new('puff',bpy.data.meshes['pf%d%s%s'%(i%4,col,glowc)]); link(o,par); o.rotation_euler=(r.random()*6,r.random()*6,r.random()*6); s.o.append(o); o['q']=[r.random() for _ in range(5)]
class Sparks:
    def __init__(s,n,par=None,seed=3,col='#ffb347',e=22,name='spk'):
        r=random.Random(seed); m=glow(name,col,e); s.o=[]
        for i in range(n): o=sph((0,0,0),.01,m,par,seg=12); s.o.append((o,[r.random() for _ in range(6)]))
    def at(s,t,src,dir=V((0,0,1)),speed=1.6,life=.55,spread=.8,g=3.2,size=.011,st=1.2):
        for o,q in s.o:
            u=((t/life+q[0])%1); a=q[1]*2*pi; d=(V(dir)+V((math.cos(a),math.sin(a),q[2]*1.2-.5))*spread*(.3+.7*q[3])).normalized(); T=u*life; v=d*speed*(.5+q[4]); p=V(src)+v*T+V((0,0,-g*T*T/2)); o.location=p; k=size*(1-u)**.6*(.6+.8*q[5]); vv=(v+V((0,0,-g*T))); o.scale=(k,k,k*(1+vv.length*st)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=vv.to_track_quat('Z','Y')
class Flame:
    """roket alevi: iç içe gürültülü koniler; aşağı (-Z)"""
    def __init__(s,par,loc,r,L,k=1.0):
        s.o=empty('fl',par,loc); s.r=r; s.L=L; s.m=[mesh('fc',*s.vf(i,0),jet('jet%.2f_%d'%(L,i),L*(1,.8,.5)[i],(3.2,7,17)[i]*k),s.o) for i in range(3)]
    def vf(s,i,t):
        w=(1,.7,.42)[i]; l=(1,.74,.5)[i]; pr=[]
        R=[]
        for j in range(15):
            f=j/14; r=s.r*w*(1.0+1.1*f*(1-f)*2)*(1-f)**.75+.002; R.append([V((r*(1+.32*f*MN.noise(V((math.cos(a)*1.5,math.sin(a)*1.5,f*5+t*16+i*3))))*math.cos(a),r*(1+.32*f*MN.noise(V((math.sin(a)*1.5+4,math.cos(a)*1.5,f*5+t*16+i*3))))*math.sin(a),-f*s.L*l)) for a in [2*pi*q/14 for q in range(14)]])
        return rings(R)
    def at(s,t,k=1):
        s.o.scale=(k**.6,k**.6,max(k,.01)); 
        for i,o in enumerate(s.m): setmesh(o.data,*s.vf(i,t))
