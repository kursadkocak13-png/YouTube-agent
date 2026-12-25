# croc.py — 1720 şenliğinin timsah biçimli dalan aracı + gün batımı Haliç'i (hepsi kodla özgün)
from env import *; from actor import *; from lib3 import _M
YB=[-.3,.8,2,3.5,5,6.2,7.5,9,10.5,12]; WB=[1.15,1.35,1.6,1.7,1.5,1.1,.75,.5,.3,.04]; TB=[.75,.88,1.0,1.05,.95,.78,.66,.58,.5,.4]; BB=[.7,.95,1.1,1.15,1.0,.75,.5,.32,.15,.05]
YH=[.3,-.4,-1.2,-2.0,-3.0,-3.9,-4.4,-4.62]; WH=[1.12,1.2,1.12,.90,.74,.80,.66,.22]; TH=[.78,.95,.80,.52,.42,.50,.42,.12]; DH=[.62,.62,.55,.46,.38,.33,.26,.08]
def ip(y,X,Y): return float(np.interp(y,X,Y)) if X[0]<X[-1] else float(np.interp(-y,[-q for q in X],Y))
def sp1(X,Y,n):   # yumuşak istasyonlar
    P=spline([(0,x,0) for x in X],n); Q=spline([(0,y,0) for y in Y],n); return [(p.y,max(.02,q.y)) for p,q in zip(P,Q)]
def cskin(name,c1,c2,sc=3.2,b=.55):
    if name in _M: return _M[name]
    m=mat(name,c1,.42,haze=True,coat=.35); nt=m.node_tree; N=nt.nodes; L=nt.links; p=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord')
    v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc; L.new(tc.outputs['Object'],v.inputs['Vector']); v2=N.new('ShaderNodeTexVoronoi'); v2.feature='DISTANCE_TO_EDGE'; v2.inputs['Scale'].default_value=sc; L.new(tc.outputs['Object'],v2.inputs['Vector'])
    s=N.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'],s.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*lin(c1),1); mx.inputs[7].default_value=(*lin(c2),1); L.new(s.outputs[0],mx.inputs[0])
    r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=0; r.inputs[2].default_value=.09; r.inputs[3].default_value=.25; r.inputs[4].default_value=1; L.new(v2.outputs['Distance'],r.inputs[0]); mu=N.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; L.new(mx.outputs[2],mu.inputs[6]); L.new(r.outputs[0],mu.inputs[7]); L.new(mu.outputs[2],p.inputs['Base Color'])
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=b; bp.inputs['Distance'].default_value=.05; L.new(r.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],p.inputs['Normal']); return m
class Croc:
    """Yüz -Y; su çizgisi z=0 civarı; boy ~16,6 m"""
    def __init__(s,par,mouthlight=True,legs=True,eyeglow=.35):
        s.o=o=empty('croc',par); g=cskin('cg','#2f6b34','#4f8f3f'); g2=cskin('cg2','#1f4f2a','#3a7434',5); be=mat('cbelly','#c9b777',.5,var=.15,vs=3,bump=.3,bs=9,haze=True); go=mat('ctrim','#d9a441',.35,.8,bump=.2,bs=40,haze=True); iv=mat('ivory','#efe4c6',.3,coat=.4,haze=True); red=mat('cred','#a3231f',.45,var=.2,vs=4,bump=.3,bs=14,coat=.3,haze=True); dk=mat('cdark','#120806',.9); am=mat('camber','#ffb01e',.12,coat=1,emit='#ff9a10',es=eyeglow); pu=mat('cpup','#050302',.1,coat=1)
        s.sw=[]
        def sway(name,vf,m):
            q=mesh(name,*vf,m,o); s.sw.append((q,np.array([tuple(v) for v in vf[0]],'float32'))); return q
        # gövde
        W_=sp1(YB,WB,46); T_=sp1(YB,TB,46); B_=sp1(YB,BB,46); R=[];Rb=[]; n=44; sg=lambda c,p:math.copysign(abs(c)**p,c)
        for (y,w),(_,t),(_,b) in zip(W_,T_,B_):
            R.append([V((w*sg(math.cos(a),.8),y,(t if math.sin(a)>0 else b)*sg(math.sin(a),.78))) for a in [pi*(-.12)+pi*1.24*j/n for j in range(n+1)]]); Rb.append([V((w*sg(math.cos(a),.8),y,b*sg(math.sin(a),.78))) for a in [pi*1.10+pi*.80*j/20 for j in range(21)]])
        sway('body',rings(R,False,False),g); sway('belly',rings(Rb,False,False),be)
        # altın kuşaklar (tekne işçiliği)
        for y in(.35,2.6,5.0):
            w,t,b=ip(y,YB,WB)+.025,ip(y,YB,TB)+.025,ip(y,YB,BB)+.02; rr=[[V(((w)*sg(math.cos(a),.8),y+dy,(t if math.sin(a)>0 else b)*sg(math.sin(a),.78))) for a in [2*pi*j/60 for j in range(60)]] for dy in(-.07,.07)]; sway('kus',rings(rr,False),go)
        # sırt dikenleri
        vs=[];fs=[]
        def scute(x,y,h,l,w):
            W=ip(y,YB,WB); t=ip(y,YB,TB); c=min(.97,(abs(x)/W))**1.25; z=t*max(0,(1-c*c))**.39-.03; k=len(vs); vs.extend([(x-w,y-l,z-.03),(x+w,y-l,z-.03),(x+w,y+l,z-.03),(x-w,y+l,z-.03),(x,y+l*.55,z+h),(x,y-l*.7,z+h*.45)]); fs.extend([tuple(k+i for i in f) for f in((0,1,5),(1,2,4,5),(2,3,4),(3,0,5,4))])
        for i in range(12):
            y=.55+.52*i
            for x,h in((.28,.26),(.82,.17)): [scute(sx*x*min(1,ip(y,YB,WB)/1.45),y,h,.23,.14) for sx in(-1,1)]
        for i in range(12): y=6.75+.43*i; scute(0,y,.42*(1-i/15),.2,.07)
        sc=sway('scute',(vs,fs),g2); sc.data.shade_flat()
        # çeneler
        s.up=empty('up',o,(0,.1,.06)); s.lo=empty('lo',o,(0,.1,-.0))
        W2=sp1(YH,WH,34); T2=sp1(YH,TH,34); D2=sp1(YH,DH,34); U=[];LW=[];P=[];Q=[]
        for (y,w),(_,t),(_,d) in zip(W2,T2,D2):
            U.append([V((w*sg(math.cos(a),.75),y-.1,.05+t*abs(math.sin(a))**.8)) for a in [pi*j/30 for j in range(31)]]); LW.append([V((w*.965*sg(math.cos(a),.75),y-.1,-.05-d*abs(math.sin(a))**.8)) for a in [pi*j/30 for j in range(31)]])
            P.append([V((w*.985*u,y-.1,.055+.16*(1-u*u))) for u in [-1+j/6 for j in range(13)]]); Q.append([V((w*.95*u,y-.1,-.055-.12*(1-u*u))) for u in [-1+j/6 for j in range(13)]])
        mesh('uj',*rings(U,False,False),g,s.up); mesh('lj',*rings(LW,False,False),g,s.lo); mesh('pal',*rings(P,False,False),red,s.up); mesh('flo',*rings(Q,False,False),red,s.lo)
        mesh('ton',*tube([(0,-.2,-.12),(0,-1.4,-.03),(0,-2.6,-.02),(0,-3.5,-.06)],[.5,.52,.42,.12],14,20,flat=.18,up=(0,0,1)),mat('ton','#d4555a',.4,bump=.3,bs=20,coat=.4,haze=True),s.lo)
        rim=lambda k,z:[(sx*(w*k),y-.1,z) for sx in(1,) for y,w in W2]+[(-w*k,y-.1,z) for y,w in W2[::-1]]
        mesh('ru',*tube(rim(1.0,.05),.045,8),go,s.up); mesh('rl',*tube(rim(.965,-.05),.045,8),go,s.lo)
        for up,par_,k,z0 in((1,s.up,.93,.05),(0,s.lo,.90,-.05)):
            vs=[];fs=[]; y=-.75+(0 if up else -.17); i=0
            while y>-4.5:
                w=ip(y,YH,WH)*k; h=(.36 if i%3==1 else .22)*(1 if up else .85); r=.085 if i%3==1 else .06
                for sx in(-1,1):
                    c=lathe([(r,0),(r*.85,h*.35),(r*.45,h*.75),(.004,h)],10); b=len(vs); vs+=[(sx*w+v.x,y-.1+v.y,z0+(-v.z if up else v.z)) for v in c[0]]; fs+=[tuple(b+q for q in f) for f in c[1]]
                y-=.34; i+=1
            for x in(-.3,0,.3):
                c=lathe([(.06,0),(.05,.08),(.02,.17),(.004,.21)],10); b=len(vs); vs+=[(x+v.x,-4.56+abs(x)*.35+v.y,z0+(-v.z if up else v.z)) for v in c[0]]; fs+=[tuple(b+q for q in f) for f in c[1]]
            mesh('teeth',vs,fs,iv,par_)
        for sx in(-1,1):   # göz + kaş + burun
            sph((sx*.66,-.62,.92),(.36,.46,.36),g,s.up); e=empty('eye',s.up,(sx*.73,-.80,1.02)); sph((0,0,0),.29,am,e); sph((sx*.075,-.215,.03),(.055,.09,.19),pu,e,rot=(.1,0,sx*.33)); sph((sx*.02,-.27,.12),(.03,.02,.035),glow('cspec','#ffffff',2.5),e,seg=10)
            l=mesh('lid',*tube([(sx*.42,-1.06,1.12),(sx*.72,-1.10,1.29),(sx*1.0,-.86,1.20),(sx*1.04,-.5,1.02)],[.05,.11,.11,.04],14,12),g2,s.up); sph((sx*.27,-4.22,.46),(.19,.24,.14),g,s.up); sph((sx*.29,-4.42,.49),(.075,.05,.055),dk,s.up,seg=14)
            for i in range(4): sph((sx*(.34+.05*i),-1.55-.55*i,.62-.03*i),(.1,.17,.07),g2,s.up,seg=14)
        # boğaz (karnına açılan kapı)
        mesh('th',*lathe([(.98,0),(.8,.5),(.7,1.4)],30,lambda a,z:(1,.62),cap=True),mat('cthr','#3a0d0a',.8),o).rotation_euler=(-pi/2,0,0)
        s.ml=light('POINT',(0,-.5,.25),0 if not mouthlight else 25,'#ff9a45',.2,o); s.legs=[]
        if legs:
            for sx in(-1,1):
                for y in(1.35,5.0):
                    e=empty('leg',o,(sx*ip(y,YB,WB)*.88,y,-.35)); mesh('lg',*tube([(0,0,0),(sx*.55,.12,-.12),(sx*.95,-.12,-.5),(sx*1.25,-.4,-.62)],[.38,.34,.24,.2],16,16),g,e)
                    for q in(-.24,0,.24): mesh('cl',*tube([(sx*1.2,-.42+q*.4,-.62),(sx*1.42,-.62+q,-.66),(sx*1.5,-.78+q*1.2,-.74)],[.11,.09,.012],8,10),iv if 0 else g2,e)
                    s.legs.append((e,sx,y))
        s.pose(0)
    def pose(s,t,jaw=0,sw=.5,paddle=1,lo=.18):
        s.up.rotation_euler.x=-jaw*.82; s.lo.rotation_euler.x=jaw*lo
        for q,r in s.sw:
            v=r.copy(); v[:,0]+=sw*np.sin(.5*v[:,1]-2.4*t)*(np.clip(v[:,1]-3,0,9)/9)**1.4; q.data.vertices.foreach_set('co',v.ravel()); q.data.update()
        for i,(e,sx,y) in enumerate(s.legs): e.rotation_euler=(.25*paddle*math.sin(t*2.6+i*1.7),0,sx*.3*paddle*math.sin(t*2.6+i*1.7+1))
# ------------------------------------------------------------------ gün batımı
SUN=V((-.10,1,.155)).normalized()
def sunset(sc,k=1.0,sun=3.6,fill=1.5):
    HAZE.update(col=(.40,.155,.075),H=560.0); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes; L=nt.links; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0])
    cr=N.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(1.0,.34,.07,1); e[1].position=1; e[1].color=(.035,.075,.19,1)
    for p,c in((.07,(.95,.33,.10,1)),(.17,(.66,.24,.15,1)),(.32,(.24,.15,.23,1)),(.55,(.09,.13,.27,1))): x=e.new(p); x.color=c
    L.new(sp.outputs[2],cr.inputs[0]); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,1.6,11); L.new(tc.outputs['Generated'],mp.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.1; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=.55; L.new(mp.outputs[0],n.inputs['Vector'])
    r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.50; r.inputs[2].default_value=.72; r.inputs[4].default_value=.85; L.new(n.outputs[0],r.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; cc=N.new('ShaderNodeValToRGB'); q=cc.color_ramp.elements; q[0].color=(1.0,.55,.22,1); q[1].position=.5; q[1].color=(.40,.17,.20,1); L.new(sp.outputs[2],cc.inputs[0]); L.new(r.outputs[0],mx.inputs[0]); L.new(cr.outputs[0],mx.inputs[6]); L.new(cc.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.85*k
    sph(SUN*3500,125,glow('sund','#ffb347',9),seg=40)
    s=light('SUN',(0,0,0),sun,'#ffae66',.02); s.rotation_mode='QUATERNION'; s.rotation_quaternion=(-SUN).to_track_quat('-Z','Y')
    f=light('SUN',(0,0,0),fill,'#ffe0c8',.7); f.rotation_mode='QUATERNION'; f.rotation_quaternion=V((-.45,.85,-.65)).to_track_quat('-Z','Y'); f.visible_glossy=False
def foamy(m):
    nt=m.node_tree; N=nt.nodes; L=nt.links; out=N['Material Output']; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.012,.045,.05,1); at=N.new('ShaderNodeAttribute'); at.attribute_name='foam'; tc=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.6; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.68; L.new(tc.outputs['Object'],n.inputs['Vector'])
    vo=N.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=5.5; dw=N.new('ShaderNodeVectorMath'); dw.operation='ADD'; L.new(tc.outputs['Object'],dw.inputs[0]); L.new(n.outputs['Color'],dw.inputs[1]); L.new(dw.outputs[0],vo.inputs['Vector']); ce=N.new('ShaderNodeMapRange'); ce.inputs[1].default_value=.0; ce.inputs[2].default_value=.16; ce.inputs[3].default_value=.30; ce.inputs[4].default_value=-.10; L.new(vo.outputs['Distance'],ce.inputs[0])
    a=N.new('ShaderNodeMath'); a.operation='ADD'; L.new(n.outputs[0],a.inputs[0]); L.new(ce.outputs[0],a.inputs[1]); s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; s.inputs[1].default_value=.78; s.inputs[2].default_value=-1.02; L.new(at.outputs['Fac'],s.inputs[0]); r=N.new('ShaderNodeMath'); r.operation='ADD'; L.new(a.outputs[0],r.inputs[0]); L.new(s.outputs[0],r.inputs[1]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.42; mr.inputs[4].default_value=.86; L.new(r.outputs[0],mr.inputs[0]); fb=N.new('ShaderNodeBump'); fb.inputs['Strength'].default_value=1; fb.inputs['Distance'].default_value=.22; L.new(a.outputs[0],fb.inputs['Height'])
    d=N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.74,.68,.62,1); L.new(fb.outputs[0],d.inputs['Normal']); mx=N.new('ShaderNodeMixShader'); L.new(mr.outputs[0],mx.inputs[0]); L.new(b.outputs[0],mx.inputs[1]); L.new(d.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0])
class Water:
    """yakın su: dalga, halka, köpük; uzakta düz deniz"""
    def __init__(s,par=None,x=(-15,15),y=(-15,17),n=190,amp=.6):
        s.far,s.an=sea(-1200,2400,z=-.035,amp=amp); m=_M['sea']; foamy(m); gx=np.linspace(*x,n+1); gy=np.linspace(*y,n+1); s.X,s.Y=np.meshgrid(gx,gy); f=[]; 
        vs=np.stack([s.X.ravel(),s.Y.ravel(),np.zeros((n+1)**2)],1); i=np.arange(n*n); r=i//n; q=i%n; a=r*(n+1)+q; fs=np.stack([a,a+1,a+n+2,a+n+1],1); s.o=mesh('w',vs.tolist(),fs.tolist(),m,par); s.att=s.o.data.attributes.new('foam','FLOAT','POINT'); s.v=vs.astype('float32')
        ex=np.clip((np.minimum(s.X-x[0],x[1]-s.X))/3,0,1); ey=np.clip((np.minimum(s.Y-y[0],y[1]-s.Y))/3,0,1); s.edge=(ex*ey)**1.0; s.ev=[]
    def at(s,t,hull=None,foam=1.0):
        X,Y=s.X,s.Y; s.an(t); z=.035*np.sin(1.1*X+1.7*t)+.03*np.sin(1.6*Y-1.3*t+.6*X)+.02*np.sin(2.9*X-2.1*Y+2.4*t); F=np.zeros_like(z)
        for x0,y0,t0,A,c in s.ev:
            d=t-t0; r=np.hypot(X-x0,(Y-y0)*.62)
            if d<0: 
                k=max(0,1+d/.55); z+=A*.55*k*k*np.exp(-(r/1.7)**2); F+=.75*k*np.exp(-(r/1.8)**2)
            else:
                k=np.exp(-d*1.0); u=r-c*d; z+=A*k*np.exp(-(u/(.8+.5*d))**2)*np.cos(2.1*u); F+=1.15*np.exp(-d*.55)*np.exp(-((r-c*d*.75)/(1.0+.9*d))**2)*min(1,abs(A)*1.6)
        if hull:   # (cx,cy,rot?,kuvvet)
            hy,hz,k=hull; yy=Y-hy; w=np.where(yy<-.3,np.interp(-yy,[-.3,.4,1.2,2,3,3.9,4.4,4.62,5.2],[1.12,1.2,1.12,.9,.74,.8,.66,.22,0]),np.interp(yy,YB,WB)); dist=np.where((yy>-5.4)&(yy<12.4),np.abs(X)-w,9); F+=k*np.exp(-(np.maximum(dist,0)/.38)**2)
        s.v[:,2]=(z*s.edge).ravel(); s.o.data.vertices.foreach_set('co',s.v.ravel()); s.att.data.foreach_set('value',np.clip(F*s.edge*foam,0,1.05).ravel().astype('float32')); s.o.data.update()
class Spray:
    def __init__(s,n,par,seed=1,name='spr'):
        r=random.Random(seed); m=mat(name,'#d9d2c8',.12,emit='#ffcf9e',es=.28,coat=1); s.o=[(sph((0,0,-99),.01,m,par,seg=10),[r.random() for _ in range(7)]) for _ in range(n)]
    def at(s,t,t0,cy,h=6.5,ln=4.6,w=1.3,size=.085,cx=0):
        for o,q in s.o:
            d=t-t0-.38*q[0]**1.6; a=q[1]*2*pi
            if d<0 or d>2.2: o.location=(0,0,-99); continue
            u=.45+.55*q[2]; vz=h*(.35+.65*q[3]); vr=.5+2.2*q[4]; p=V((cx+math.cos(a)*(w*u+vr*d),cy+math.sin(a)*(ln*u+vr*d*.8),vz*d-4.9*d*d)); 
            if p.z<-.05: o.location=(0,0,-99); continue
            o.location=p; k=size*.44*(.22+.95*q[5]**4)*(1-.25*d); vv=V((math.cos(a)*vr,math.sin(a)*vr,vz-9.8*d)); o.scale=(k,k,k*(1+.34*vv.length)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=vv.to_track_quat('Z','Y')
def mosque(par,loc,s=1,mn=4):
    st=mat('mst','#7d5a4a',.85,haze=True); ld=mat('mlead','#5d5a66',.5,.2,haze=True); g=mat('gold','#d9a441',.35,.9); o=empty('mq',par,loc); o.scale=(s,)*3; box((0,0,5),(26,24,12),st,o); box((0,0,12),(18,18,4),st,o); cyl((0,0,13.5),9,3,st,o,n=30); dome((0,0,16.4),9.2,ld,o,.78,gold=g)
    for a in(0,pi/2,pi,3*pi/2): dome((10.2*math.cos(a),10*math.sin(a),11.5),6.2,ld,o,.7,False)
    for x,y in((-12,-11),(12,-11),(-12,11),(12,11)): dome((x*.85,y*.85,10.6),2.6,ld,o,.75,False)
    for x,y in((-15,-13),(15,-13),(-15,13),(15,13))[:mn]: cyl((x,y,0),1.0,31,st,o,r2=.75,n=12); cyl((x,y,20),1.55,.7,st,o,n=12); cyl((x,y,25.5),1.4,.6,st,o,n=12); mesh('k',*lathe([(1.05,0),(.01,7)],12),ld,o).location=(x,y,31)
def farshore(par,y=185,seed=4):
    r=random.Random(seed); hz=lambda x:15+11*math.sin(x*.021+1.1)+5*math.sin(x*.052); vs=[];n=80;q=10
    for j in range(q+1):
        for i in range(n+1): x=-230+460*i/n; f=j/q; vs.append((x,y+120*f,-1+(hz(x)+1)*ease(f*1.5)+.8*MN.noise(V((x*.08,f*9,0)))))
    mesh('fh',vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(q) for i in range(n)],mat('fhill','#3c3a22',.95,var=.4,vs=.2,haze=True),par)
    wl=[mat('hw%d'%i,c,.85,haze=True) for i,c in enumerate(('#8a5f45','#a57d5c','#6f4a3a','#94735a'))]; rf=mat('hroof','#7a3a26',.85,haze=True); wn=glow('hwin','#ffb055',1.6)
    for i in range(190):
        f=r.random()**1.3; x=r.uniform(-120,120); yy=y+4+66*f; z=-1+(hz(x)+1)*ease(f*.55*1.5+.02); w=r.uniform(4,8); h=r.uniform(4,7.5); box((x,yy,z+h/2-.8),(w,6,h+1.6),r.choice(wl),par); mesh('rf',*rings([[V((a*(w/2+.6),b*3.6,0)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[V((a*w*.28,0,1.7)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]]),rf,par,smooth=False).location=(x,yy,z+h)
        if r.random()<.3: box((x+r.uniform(-w*.3,w*.3),yy-3.05,z+h*.5),(.8,.1,1.2),wn,par)
    mosque(par,(26,y+78,hz(26)-2),1.15); mosque(par,(-44,y+92,hz(-44)-2),1.35); mosque(par,(88,y+80,hz(88)-2),.85,2); mosque(par,(-104,y+76,hz(-104)-2),.8,2)
    for i in range(60): x=r.uniform(-130,130); f=.1+.8*r.random(); cypress(par,(x,y+70*f,-2+(hz(x)+1)*ease(f*.58*1.5)),r.uniform(8,14),r.randrange(99))
def kayik(par,loc,rot,seed=0,L=7,rower=True,col='#7a3a22'):
    r=random.Random(seed); o=empty('kay',par,loc); o.rotation_euler.z=rot; w=mat('stave','#7d4b24',.6,var=.4,vs=5,bump=.5,bs=26); g=mat('trim','#d9a441',.38,.75,bump=.3,bs=90); R=[];I=[];rim=[]
    for i in range(25):
        f=-1+2*i/24; b=.72*(1-abs(f)**2.4)**.8+.015; sh=.42+.5*abs(f)**3; ring=[V((b*math.sin(a),f*L/2,sh-(sh+.28)*math.cos(a)**.8 if math.cos(a)>0 else sh)) for a in [-pi/2+pi*j/14 for j in range(15)]]; R.append(ring); rim.append((ring[0],ring[-1]))
    h=mesh('hull',*rings(R,False,False),w,o); so=h.modifiers.new('s','SOLIDIFY'); so.thickness=.05
    for k in(0,1): mesh('rm',*tube([q[k] for q in rim],.035,8),g,o)
    s=[]
    if rower:
        for y in(-1.2,.7)[:r.choice((1,2))]: p=person(o,(0,y,-.42),pi*(r.random()<.0)+r.uniform(-.15,.15),r.choice(['#3a5f3a','#7a3a22','#2d3f6b','#8a6a2a','#5a2a4a','#2f6a6a']),r.choice(['#efe6d2','#d8d0bd','#b5371f']),1,seed*7+int(y*3)); s.append(p)
        for sx in(-1,1): mesh('oar',*tube([(sx*.25,-1.5,.62),(sx*.75,-1.3,.5),(sx*2.3,-.8,-.12)],[.025,.025,.03],8,8),w,o); mesh('bl',*tube([(sx*2.2,-.84,-.08),(sx*2.75,-.66,-.32)],[.04,.13],6,8,flat=.2),w,o)
    return o
def pennants(par,a,b,n=14,sag=.8,seed=0):
    a,b=V(a),V(b); r=random.Random(seed); P=[a.lerp(b,i/n)-V((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)]; mesh('rope',*tube(P,.012,6),mat('rope','#a88654',.85),par); C=['#b5371f','#e2b13c','#1d6f86','#efe6d2','#2f6b34']; L=[]
    for i in range(n):
        p=(P[i]+P[i+1])/2; d=(P[i+1]-P[i])*.36; o=mesh('pn',[p-d,p+d,p-V((0,0,.55))],[(0,1,2)],mat('pn'+C[i%5],C[i%5],.8,haze=True),par,smooth=False); L.append(o)
    return L
def pier(par,y1=-12.6,z=1.1,x=(-14,14),carpet=None):
    st=stone(); paving(x[0],x[1],y1-16,y1,z,st,par); box((0,y1-.2,z+.08),(x[1]-x[0],.5,.16),st,par)
    if carpet: cx,cy=carpet; box((cx,cy,z+.03),(3.4,3.4,.05),mat('halı','#7d1622',.9,var=.3,vs=5),par); [box((cx+q*1.55,cy,z+.045),(.12,3.4,.05),mat('gold','#d9a441',.35,.9),par) for q in(-1,1)]
def recol(**k):   # aktör renklerini değiştir (yeni adlı malzeme yerine önbelleği tazele)
    D=dict(skin=(.5,.12),kaf=(.75,0),sash=(.7,0),salvar=(.8,0),turb=(.8,0),hair=(.55,0),capm=(.7,0),boot=(.45,0))
    for n,c in k.items(): _M.pop(n,None); mat(n,c,D[n][0],var=.15,vs=8,bump=.7 if n=='hair' else .25,bs=60,sub=D[n][1],sheen=.3 if n in('kaf','sash','turb') else 0)
