# shots.py — "Gizli sayı" sahneleri (özgün 3B; mısra gerçek Osmanlıca nestalik)
import json; from kshots import *; from kshots import __dict__ as _k
YZ=json.load(open('yazi.json')); FNT='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def gold(): return mat('altin','#e8b04a',.24,.95,bump=.08,bs=60)
def maskmat(name,png,col='#1d110b',gl='#ff8f1e',metal=0,rough=.7):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(col),1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Emission Color'].default_value=(*lin(gl),1); b.inputs['Emission Strength'].default_value=0; m.cycles.emission_sampling='NONE'
    im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath(png),check_existing=True); im.image.colorspace_settings.name='Non-Color'; im.extension='CLIP'; uv=N.new('ShaderNodeUVMap'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0],im.inputs[0]); L.new(uv.outputs[0],sp.inputs[0])
    mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.05; L.new(sp.outputs[0],mr.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(im.outputs[0],mu.inputs[0]); L.new(mr.outputs[0],mu.inputs[1]); tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(mu.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(b.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],N['Material Output'].inputs[0])
    def rev(f): e=1-f*1.06; mr.inputs[1].default_value=e; mr.inputs[2].default_value=e+.05   # sağdan sola yazılır
    def glo(v): b.inputs['Emission Strength'].default_value=v
    rev(1); return m,rev,glo
def quad(name,P,m,par):   # P: 4 köşe (sol alt, sağ alt, sağ üst, sol üst)
    o=mesh(name,[V(p) for p in P],[(0,1,2,3)],m,par,smooth=False); uv=o.data.uv_layers.new(name='UVMap')
    for l,c in zip(o.data.loops,((0,0),(1,0),(1,1),(0,1))): uv.data[l.index].uv=c
    return o
class Misra:
    def __init__(s,par,c,w,z=.9085):   # kâğıt üstünde mısra; w = tüm satırın genişliği
        s.par=par; s.k=k=w/(YZ['w'][0]['bb'][2]-YZ['w'][3]['bb'][0]); mx=(YZ['w'][0]['bb'][2]+YZ['w'][3]['bb'][0])/2; s.T=lambda x,y,h=0:V((c[0]+(x-mx)*k,c[1]-(y-YZ['base']+110)*k,z+h)); s.w=[]
        for i,q in enumerate(YZ['w']): a,b,c_,d=q['bb']; m,r,g=maskmat(f'yz{i}',f'w{i}.png'); quad('yz',[s.T(a,d),s.T(c_,d),s.T(c_,b),s.T(a,b)],m,par); s.w.append((q,r,g))
    def write(s,f):   # f 0..4 kelime; kalem ucunu döndürür
        for i,(q,r,g) in enumerate(s.w): r(min(1,max(0,f-i)))
        i=min(3,int(max(0,f))); u=min(1,max(0,f-i)); a,b,c,d=s.w[i][0]['bb']; return s.T(c-(c-a)*u,lerp(b,d,.52+.30*math.sin(u*(17+3*i))),.002)
    def glow(s,G): [g(v) for (q,r,g),v in zip(s.w,G)]
def digit(par,txt,size,m=None,depth=.10):
    c=bpy.data.curves.new('d','FONT'); c.body=str(txt); c.font=bpy.data.fonts.load(FNT,check_existing=True); c.align_x='CENTER'; c.align_y='CENTER'; c.size=1; c.extrude=depth/2; c.bevel_depth=.012; c.bevel_resolution=2; o=bpy.data.objects.new('d',c); c.materials.append(m or gold()); link(o,par); o.scale=(size,)*3; o.rotation_mode='QUATERNION'; return o
def face(o,cam): o.rotation_quaternion=cam.rotation_quaternion
def kagit(root,c=(0,-.34),wd=.80,hd=.44):
    paper(root,c,0,wd,hd,0)
    for o in root.children:
        if o.name.startswith('pp'):
            for v in o.data.vertices: v.co.z-=.004*math.sin((v.co.x-c[0])*9)
def oda(root):   # pencerede yalnız dikey çıta
    room(root); [bpy.data.objects.remove(o) for o in list(root.children) if o.name.startswith('b') and abs(o.location.y-2.22)<.001 and o.location.z>2]
def pen(k): mats(); kc=mat('skaf','#8e1420',.55,var=.2,vs=4,bump=.3,bs=50,sheen=.5); EL(k,kc); mesh('q',*tube([(0,0,0),(-.01,-.02,.04),(-.035,-.075,.16),(-.055,-.12,.29)],[.003,.009,.010,.009],10,12),mat('kamis','#a87436',.4,var=.3,vs=30),k)
def jit(t): return V((0,.003*math.sin(t*22),.003+.005*abs(math.sin(t*9))))
def moon(root,e=26,loc=(-1.9,1.2,3.4),to=(0,-.2,1)): return lamp(e,root,loc,1.2,'#8fb0ff',to=to)
def smoke(root,p):
    m=bpy.data.materials.new('duman'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); a=N.new('ShaderNodeBsdfTransparent'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.75,.72,.70,1); e.inputs[1].default_value=.55; mx=N.new('ShaderNodeMixShader'); L.new(a.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; ob=mesh('dm',*tube([p,V(p)+V((0,0,.1))],[.003,.003],8,30),m,root)
    def at(t,t0):
        if t<t0: ob.hide_render=True; return
        ob.hide_render=False; h=min(.75,.05+.55*(t-t0)); mx.inputs[0].default_value=.20*min(1,(t-t0)*5)*max(.2,1-(t-t0)*.45); P=[V(p)+V((.10*(q/8)**1.3*math.sin(q*.9-t*2.2),.05*(q/8)*math.cos(q*1.1-t*1.7),h*q/8)) for q in range(9)]; vs,fs=tube(P,[.0025+.011*math.sin(pi*(q/8)**.8) for q in range(9)],8,30); setmesh(ob.data,vs,fs)
    return at
def kavuk(par,loc,s=1,red='#9c2018'):
    o=empty('kvk',par,loc); o.scale=(s,)*3; t=mat('turb','#efe6d2',.8); mesh('kv',*lathe([(.12,.0),(.14,.05),(.13,.3),(.11,.46),(.05,.52),(.001,.53)],36),mat('capm',red,.7),o); rn=random.Random(8); [torus((0,0,.05+.27*(i/14)),.165+.055*math.sin(pi*((i/14)*.85+.15)),.036,t,o,(rn.uniform(-.2,.2),rn.uniform(-.2,.2),rn.uniform(0,6)),56,12) for i in range(15)]; mesh('sg',*tube([(.06,-.22,.30),(.07,-.24,.52),(.10,-.22,.70),(.17,-.17,.84)],[.009,.034,.038,.004],10,20,flat=.3),mat('plume','#f4efe2',.8,bump=.6,bs=80),o); sph((.06,-.235,.27),(.042,.024,.055),mat('ruby','#b00016',.1,coat=1),o); return o
# 0 kanca: padişahın omzundan, mum ışığında yazan el
def s0(sc,cam,D):
    dark(sc,(.020,.024,.040)); root=empty('r'); desk(root); tiles(root,-3,3,1.15,-1.2,3.6); kagit(root); M=Misra(root,(0,-.34),.64); an=candle(root,(-.62,-.10,.9),15); an2=candle(root,(.80,.02,.9),12); hokka(root,(.62,-.20,.9)); k=empty('kal',root); pen(k); su=Sultan(root,(.30,-1.52,0),pi); lamp(30,root,(-1.9,-2.2,3.0),1.0,'#ffc48c',to=(.2,-1.2,1.5)); moon(root,14); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.2
    def up(t):
        an(t); an2(t+4); k.location=M.write(.45+2.45*t/D)+jit(t); k.rotation_euler=(.05*math.sin(t*13),.06*math.sin(t*9),0); su.o.rotation_euler=(.05+.02*math.sin(t*1.3),0,pi+.02*math.sin(t*1.1)); e=ease(t/D)**1.05; cam.location=mixv((-.95,-2.75,2.35),(-.10,-.98,2.02),e); aim(cam,mixv((.10,-.60,1.35),(.03,-.36,.92),fr(t,0,D*.8))); cam.data.lens=lerp(27,30,e); cam.data.dof.focus_distance=(cam.location-V((0,-.34,.92))).length
    return up
# 1 harfler sırayla ışıldar: gizli sayı
def s1(sc,cam,D):
    dark(sc,(.010,.012,.022)); root=empty('r'); desk(root); tiles(root,-2.4,2.4,1.7,-1.2,2.7); kagit(root); M=Misra(root,(0,-.34),.64); an=candle(root,(-.47,-.02,.9),3.2); moon(root,7,(1.6,.9,2.2)); sp=Sparks(46,root,5,'#ffc45a',14,'toz'); L=light('POINT',(0,-.34,1.03),0,'#ffb648',.05,root); L.visible_glossy=False; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=2.8
    def up(t):
        an(t); u=t/D; G=[fr(t,.15+.42*i,.75+.42*i)*(3.4+.7*math.sin(t*5+i)) for i in range(4)]; M.glow(G); L.data.energy=.10*sum(G)/4; x=lerp(.22,-.22,ease(u)); L.location.x=x; sp.at(t,(x,-.34,.915),(0,0,1),.16,1.5,.9,-.02,.0022*min(1,t*1.5)); cam.location=(lerp(.30,-.02,ease(u)),lerp(-.92,-1.12,u),lerp(1.22,1.80,ease(u))); aim(cam,(lerp(.18,0,ease(u)),-.34,.925)); cam.data.lens=lerp(32,25,u); cam.data.dof.focus_distance=(cam.location-V((x*.7,-.34,.91))).length
    return up
# 2 Manisa: boş kalan yastıkta şehzadenin kavuğu, sönen mum
def s2(sc,cam,D):
    sunset(sc,.75,2.2,.22); root=empty('r'); oda(root); fl=mat('hali','#7a1f22',.95,var=.35,vs=6,bump=.7,bs=60); box((0,.6,-.03),(8,6,.06),fl,root); sd=mat('sedir','#23506b',.9,var=.25,vs=5,bump=.5,bs=50,sheen=.4); box((.1,1.35,.34),(2.4,.95,.62),sd,root,bev=.05); g=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); box((.1,.87,.60),(2.42,.03,.05),g,root); ys=mat('yastik','#a3202a',.75,var=.2,vs=5,bump=.3,bs=60,sheen=.6); mesh('ys',*lathe([(.001,0),(.30,.01),(.40,.06),(.42,.10),(.39,.15),(.28,.185),(.001,.17)],4*14,lambda a,z:((abs(math.cos(a))**8+abs(math.sin(a))**8)**(-1/8),)*2),ys,root).location=(.05,1.22,.66); [sph((.05+sx*.37,1.22+sy*.37,.76),(.045,.045,.045),g,root) for sx in(-1,1) for sy in(-1,1)]
    kv=kavuk(root,(.05,1.20,.80),.92); mosque(root,(9,120,-14),.8,2); [cypress(root,(x,y,-6),h,i) for i,(x,y,h) in enumerate(((-6,46,10),(-3.6,50,12),(3.2,48,9)))]; tb=mat('desk','#5a3318',.5,var=.45,vs=2.2,bump=.3,bs=9,coat=.25); cyl((-.62,.52,.33),.23,.04,tb,root); cyl((-.62,.52,0),.05,.33,tb,root); an=candle(root,(-.62,.52,.37),11); C=[o for o in root.children if o.type=='EMPTY' and o.name.split('.')[0]=='c'][-1]; fl_=[o for o in C.children if o.type=='LIGHT' or 'cf' in [m.name for m in getattr(o.data,'materials',[])]]; sm=smoke(root,V((-.62,.52,.70))); lamp(20,root,(-1.7,-1.9,2.5),1.3,'#a9b8ff',to=(0,1,.8)); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3.4
    def up(t):
        t0=D*.70; an(t); [setattr(o,'hide_render',t>t0) for o in fl_]; sm(t,t0+.03); e=ease(t/D); cam.location=mixv((-.78,-1.45,1.28),(-.42,-1.45,1.26),e); aim(cam,mixv((-.28,1.0,.86),(-.20,1.0,.94),e)); cam.data.lens=lerp(27,29,e); cam.data.dof.focus_distance=lerp((cam.location-V((-.4,.7,.7))).length,(cam.location-V((.05,1.1,1.0))).length,fr(t,t0-.3,t0+.6))
    return up
# 3 son kelime ve kâğıda düşen gözyaşı
def s3(sc,cam,D):
    dark(sc,(.016,.02,.034)); root=empty('r'); desk(root); tiles(root,-2.4,2.4,1.0,-1.2,3); kagit(root); M=Misra(root,(0,-.34),.64); an=candle(root,(-.52,-.03,.9),12); k=empty('kal',root); pen(k); hokka(root,(.60,-.12,.9)); moon(root,12); lamp(12,root,(1.5,-1.8,2.6),.9,'#ffc48c',to=(0,-.3,.9)); w=mat('damla','#cfe4f2',.03,coat=1); w.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.95; dr=sph((0,0,0),.0085,w,root,seg=20); bl=mat('leke','#a07c48',.2,coat=.3); lk=sph((-.115,-.425,.9075),(.015,.013,.0004),bl,root,seg=24); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=3
    def up(t):
        an(t); tw=D*.52; f=2.55+1.45*min(1,t/tw); p=M.write(f)+jit(t)*(1 if t<tw else .15); l=fr(t,tw,tw+.7); k.location=p+V((.34,-.06,.05))*l; k.rotation_euler=(.05*math.sin(t*13)*(1-l),.06*math.sin(t*9)*(1-l),0); td=D*.72; q=(t-td); h=.55*max(0,1-(max(0,q)/.30)**2); dr.location=(-.115,-.425,.912+h); dr.hide_render=not(0<=q<.30); dr.scale=(.0085,.0085,.0125); s=ease((q-.28)/.35); lk.hide_render=q<.28; lk.scale=(.015*max(.01,s),.013*max(.01,s),.0004); e=ease(t/D); cam.location=mixv((-.30,-1.10,1.62),(-.36,-.90,1.50),e); aim(cam,mixv((.0,-.32,.94),(-.11,-.35,.91),e)); cam.data.lens=lerp(27,29,e); cam.data.dof.focus_distance=(cam.location-V((-.15,-.36,.91))).length
    return up
# 4 mısra baştan sona: kamera sağdan sola okur
def s4(sc,cam,D):
    dark(sc,(.016,.018,.030)); root=empty('r'); desk(root); tiles(root,-2.4,2.4,1.0,-1.2,3); kagit(root); M=Misra(root,(0,-.34),.64); an=candle(root,(-.47,-.03,.9),8); an2=candle(root,(.50,-.03,.9),7); lk=sph((-.115,-.425,.9075),(.015,.013,.0004),mat('leke','#a07c48',.2,coat=.3),root,seg=24); lamp(10,root,(0,-1.9,2.6),1,'#ffcf9c',to=(0,-.3,.9)); r=random.Random(5); pm=mat('gul','#8f1022',.6,sheen=.5,sub=.1); [sph((x,y,.909),(.020,.015,.003),pm,root,seg=14,rot=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.random()*6)) for x,y in((.27,-.50),(.33,-.47),(-.29,-.49),(-.35,-.20))]; cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=4
    def up(t):
        an(t); an2(t+3); u=ease(t/D); c=lerp(.16,-.16,u); cam.location=(c+.02,lerp(-.96,-1.02,u),lerp(1.42,1.50,u)); aim(cam,(c,-.32,.93)); cam.data.lens=30; cam.data.dof.focus_distance=(cam.location-V((c,-.34,.91))).length
    return up
# 5 her harf bir sayı: rakamlar yükselir, 950 olur
def s5(sc,cam,D):
    dark(sc,(.010,.012,.024)); root=empty('r'); desk(root); tiles(root,-2.4,2.4,1.9,-1.2,3); kagit(root); M=Misra(root,(0,-.34),.64); an=candle(root,(-.47,.0,.9),2.6); an2=candle(root,(.50,.0,.9),2.6); gm=glow('rakam','#ffa82a',2.4); A=[]; r=random.Random(7); [A.append((digit(root,v,.030,gm),M.T(x,YZ['base']-90),i,r.random())) for i,q in enumerate(YZ['w']) for x,v in zip(q['x'],q['v'])]; B=digit(root,'950',.24,mat('altin2','#ffbe4a',.30,.55,emit='#ff8a14',es=.22),.22); C=V((0,-.30,1.25)); sp=Sparks(70,root,9,'#ffc45a',16,'toz'); L=light('POINT',C+V((0,-.25,.1)),0,'#ffb648',.08,root); L.visible_glossy=False; lamp(15,root,(-.9,-1.9,1.5),.5,'#ffe2b8',to=C+V((0,0,.15))); lamp(4,root,(1.2,-1.0,2.2),.6,'#a9c0ff',to=C); cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=5
    tm=3.35
    def up(t):
        an(t); an2(t+3); e=ease(t/D); cam.location=mixv((.03,-1.30,1.92),(0,-1.50,1.62),e); aim(cam,mixv((0,-.30,.98),(0,-.30,1.12),fr(t,1.4,3.4))); cam.data.lens=lerp(24.5,26,e); cam.data.dof.focus_distance=(cam.location-V((0,-.32,1.05))).length; M.glow([3.0*fr(t,.05+.18*i,.5+.18*i)*(1-.75*fr(t,tm,tm+.6)) for i in range(4)]); n=len(A)
        for j,(o,p,i,q) in enumerate(A):
            a=.12+.045*j; u=fr(t,a,a+.75); z=fr(t,tm-.65+.012*j,tm+.10+.012*j); hv=p+V((0,.02,.075+.07*(j%4)+.03*q))+V((0,0,.008*math.sin(t*3+j))); an_=j*2.4+t*3; w=hv.lerp(C,z)+V((math.cos(an_),0,math.sin(an_)))*.13*math.sin(pi*z); o.location=p.lerp(w,u); s=.046*u*(1-.6*z)*(1.0 if j%2 else 1.12); o.scale=(max(1e-4,s),)*3; o.hide_render=u<=0 or z>=1; face(o,cam)
        b=fr(t,tm-.02,tm+.42); s=.29*b*(1+.18*math.sin(pi*min(1,b)))+.004*math.sin(t*2)*b; B.scale=(max(1e-4,s),)*3; B.hide_render=b<=0; B.location=C+V((0,0,.006*math.sin(t*1.8))); face(B,cam); L.data.energy=9*bump_(t,tm+.18,.35)+2.2*b; sp.at(t,C,(0,0,.3),.42*(b>0)+.02,1.1,1.4,.10,.0042*fr(t,tm-.05,tm+.1))
    return up
# 6 taş kitabe: sene ٩٥٠, arkada şehzade camii (iki minare)
def s6(sc,cam,D):
    sunset(sc,.95,3.4,1.0); root=empty('r'); g=mat('grass','#5a7a34',.95,var=.45,vs=1.4,bump=.8,bs=9,haze=True); box((0,40,-.5),(200,110,1),g,root); mosque(root,(5.5,96,-1.5),.80,2); [cypress(root,(x,y,0),h,i) for i,(x,y,h) in enumerate(((-9,34,9),(-6.4,37,11),(12,38,9),(14.5,41,11),(-13,40,8)))]; st=mat('mermer','#cfc6b4',.6,var=.16,vs=3,bump=.35,bs=22); box((0,0,.62),(1.30,.18,1.24),st,root,bev=.02); box((0,-.02,1.27),(1.44,.26,.10),st,root,bev=.02); box((0,-.02,.05),(1.5,.34,.14),st,root,bev=.02); go=gold()
    box((0,-.085,.71),(1.09,.014,.70),mat('pano','#123a30',.45,var=.2,vs=4,bump=.15,bs=30),root)
    [box(p,s,go,root,bev=.004) for p,s in(((0,-.098,1.06),(1.10,.016,.018)),((0,-.098,.36),(1.10,.016,.018)),((-.545,-.098,.71),(.018,.016,.70)),((.545,-.098,.71),(.018,.016,.70)))]; m,rv,gl=maskmat('sene','sene.png','#e8b04a','#ffb038',.85,.28); quad('sn',[(-.50,-.0945,.42),(.50,-.0945,.42),(.50,-.0945,.927),(-.50,-.0945,.927)],m,root); lamp(34,root,(-1.6,-2.4,2.3),.9,'#ffe0bc',to=(0,0,.7)); L=light('AREA',(-1.2,-.55,.75),0,'#ffd08a',.25,root); r=random.Random(4); fm=mat('gul','#b3202c',.6,sub=.1)
    for i in range(34): x=r.choice((-1,1))*r.uniform(.62,1.5); y=r.uniform(-.5,.5); h=r.uniform(.16,.42); cyl((x,y,0),.006,h,leafm(2),root,n=5); sph((x,y,h),(.034,.034,.036),fm,root,seg=10)
    B=birds(root) if 'birds' in globals() else None
    def up(t):
        u=t/D; e=ease(u); q=lerp(-1.1,1.1,fr(t,.15,1.5)); L.location=(q,-.60,.75); aim(L,(q,-.09,.7)); L.data.energy=9*bump_(t,.8,.8); gl(.12+1.3*bump_(t,.8,.7)); cam.location=mixv((.02,-3.05,.80),(-.50,-3.5,1.30),fr(t,.6,D)); aim(cam,mixv((0,0,.80),(.18,2.0,1.62),fr(t,.6,D))); cam.data.lens=lerp(30,25,fr(t,.7,D))
    return up
# 7 türbe: padişah, oğlunun sandukası başında (arkadan)
def s7(sc,cam,D):
    dark(sc,(.030,.034,.052)); root=empty('r'); tiles(root,-3.3,3.3,2.2,0,4.2); fl=mat('zemin','#8a7a66',.5,var=.25,vs=2,coat=.3); box((0,.3,-.05),(9,8,.1),fl,root); box((0,.6,.005),(3.4,2.6,.012),mat('hali','#7a1f22',.95,var=.35,vs=6,bump=.7,bs=60),root); cv=mat('ortu','#1d5a3c',.7,var=.2,vs=4,bump=.4,bs=50,sheen=.7); go=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); box((.35,1.15,.16),(2.35,.92,.32),mat('mermer','#cfc6b4',.5,var=.16,vs=3,bump=.3,bs=22),root,bev=.02); X=[(-.80,-.40),(1.50,-.40),(1.50,.40),(-.80,.40)]
    mesh('sn',[V((x,1.15+y,.32)) for x,y in X]+[V((-.76,1.15-.24,.80)),V((1.46,1.15-.20,.72)),V((1.46,1.15+.20,.72)),V((-.76,1.15+.24,.80)),V((-.72,1.15,.98)),V((1.42,1.15,.86))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(6,7,8,9),(5,6,9),(7,4,8)],cv,root,smooth=False); [box((lerp(-.7,1.4,f),1.15-.335+.02,.56),(.02,.012,.40),go,root,rot=(-.32,0,0)) for f in(.0,.2,.4,.6,.8,1.0)]; [box((.35,1.15-y,z),(2.24,.014,.022),go,root) for y,z in((.402,.36),(.262,.745))]; cyl((-.98,1.15,0),.045,1.0,mat('ahsap','#4a2a14',.6),root); kv=kavuk(root,(-.98,1.15,.98),.80)
    an=candle(root,(-.70,.42,.0),1); C=[o for o in root.children if o.type=='EMPTY' and o.name.split('.')[0]=='c' and o.scale.x<2][-1]; C.scale=(2.6,)*3; an=candle(root,(1.22,.42,.0),1); C=[o for o in root.children if o.type=='EMPTY' and o.name.split('.')[0]=='c' and o.scale.x<2][-1]; C.scale=(2.6,)*3; LL=[light('POINT',(x,.38,1.0),24,'#ff9c4a',.03,root) for x in(-.70,1.22)]; [setattr(l,'visible_glossy',False) for l in LL]; su=Sultan(root,(.38,-.05,0),pi); lamp(46,root,(-2.2,-2.6,3.4),1.2,'#ffcf9c',to=(.2,.2,1.2)); moon(root,60,(2.4,-.6,4.2),(0,1.1,.8))
    def up(t):
        for i,l in enumerate(LL): l.data.energy=24*(1+.16*MN.noise(V((t*6,i*9,0))))
        b=fr(t,.5,2.2); su.o.rotation_euler=(.03+.09*b,.012*math.sin(t*1.2),pi); e=ease(t/D); cam.location=mixv((-.55,-2.35,1.62),(-.10,-3.75,1.86),e); aim(cam,mixv((-.12,.9,1.22),(.10,.9,1.34),e)); cam.data.lens=lerp(28,25,e)
    return up
ALL=dict(s0=s0,s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6,s7=s7); _k['ALL']=ALL
if __name__=='__main__':
    n=sys.argv[1]; D=float(sys.argv[2]); ts=[float(x) for x in sys.argv[3].split(',')]; go(n,D,list(enumerate(ts)),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6])
