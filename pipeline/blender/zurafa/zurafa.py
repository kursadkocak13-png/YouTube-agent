# zurafa.py — zürafa yavrusu: tek deri (voksel heykel) + numpy iskelet + gerçek kıl tüyü + göz kapağı, kulak, dil, yağmurluk
from lib3 import *
from lib3 import _M
CA,CB,CD=[np.array(lin(c)) for c in('#d9a45e','#8a4a1c','#f0dfc0')]   # zemin, leke, göbek/ağız
# iskelet (dinlenme): yüz -Y, omuz (0,-.42,1.95), kafa (0,-.95,3.75)
NK=[V((0,-.36,1.86)),V((0,-.52,2.16)),V((0,-.62,2.46)),V((0,-.70,2.76)),V((0,-.77,3.06)),V((0,-.83,3.36)),V((0,-.88,3.62))]
LEG={k:[V((sx*.17,y,1.52 if f else 1.50)),V((sx*.17,y+(.02 if f else -.06),.86)),V((sx*.17,y+(.03 if f else .07),.40 if f else .46)),V((sx*.17,y,.10))] for k,sx,y,f in(('FL',1,-.38,1),('FR',-1,-.38,1),('BL',1,.42,0),('BR',-1,.42,0))}
def heykel(par,vox,smo,ad):
    o=sculpt(par,None,None,vox,smo,ad); bake(o); me=o.data; v=np.empty(3*len(me.vertices)); me.vertices.foreach_get('co',v); F=[tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(o); return v.reshape(-1,3),F
def zincir(P,R,adim=.05):   # noktalar boyunca elipsoid dizisi
    O=[]
    for (a,ra),(b,rb) in zip(zip(P,R),zip(P[1:],R[1:])):
        a,b=V(a),V(b); n=max(1,int((b-a).length/adim)); O+=[(tuple(a.lerp(b,i/n)),lerp(ra,rb,i/n)) for i in range(n+1)]
    return O
KB=1.22; H0=V((0,-.90,3.76))   # kafa ekseni
def kafa_par():
    h=lambda x,y,z:(x,H0.y+y,H0.z+z)
    P=[(h(0,-.02,.03),(.150,.165,.150)),(h(0,-.15,-.02),(.118,.16,.112)),(h(0,-.29,-.065),(.088,.13,.082)),(h(0,-.40,-.085),(.092,.075,.070)),(h(0,-.42,-.125),(.074,.060,.040)),(h(0,.07,-.06),(.105,.10,.13)),(h(0,-.10,.115),(.075,.09,.045))]
    for s in(-1,1):
        P+=[(h(s*.105,-.105,.045),(.058,.075,.066)),(h(s*.045,-.445,-.070),(.034,.030,.030)),(h(s*.070,-.05,-.055),(.06,.10,.07))]
        P+=[(h(s*(.17+.032*i),.055+.004*i,.075+.012*i),(.036,.018+.016*math.sin(pi*min(1,(i+.6)/7)),.026+.034*math.sin(pi*min(1,(i+.6)/7))),(0,-.36*s,0)) for i in range(7)]
    return P
def govde_par():
    P=[((0,.02,1.70),(.30,.52,.34)),((0,-.24,1.78),(.285,.30,.36)),((0,.30,1.68),(.27,.30,.31)),((0,-.36,1.70),(.23,.20,.34)),((0,.40,1.62),(.25,.22,.28))]
    P+=zincir([(0,-.24,1.86)]+[tuple(p) for p in NK]+[(0,-.86,3.72)],[.27,.235,.19,.160,.142,.130,.122,.118,.112],.055)
    for k,L in LEG.items():
        f=k[0]=='F'; x=L[0].x; P+=[((x*.95,L[0].y,1.56),(.125,.17,.27)),((x*.98,L[0].y+(.01 if f else -.02),1.24),(.098,.115,.24))]
        P+=zincir([tuple(L[1]+V((0,0,.22))),tuple(L[1]),tuple(L[2]),tuple(L[3])],[.083,.076,.054,.056],.05)
        P+=[(tuple(L[1]),(.078,.080,.085)),(tuple(L[2]),(.060,.062,.062))]
    return P
_C={}
def leke(p,s=1.0):   # zürafa deseni: voronoi hücreleri arası açık damar; p (n,3) dinlenme konumu
    r=np.random.default_rng(7)
    if 'S' not in _C:
        S=[]
        for z in np.arange(.55,4.0,.155):
            w=.155*(1.15 if z<2.1 else .92); [S.append((x+r.uniform(-.045,.045),y+r.uniform(-.045,.045),z+r.uniform(-.05,.05))) for y in np.arange(-1.5,1.0,w) for x in(-.30,-.15,0,.15,.30)]
        _C['S']=np.array(S)
    S=_C['S']; g=np.empty(len(p)); q=p+.022*np.sin(p[:,[1,2,0]]*21)+.010*np.sin(p[:,[2,0,1]]*47)
    for a in range(0,len(p),4000):
        d=np.sqrt(((q[a:a+4000,None]-S[None])**2).sum(2)); d.partition(1,1); g[a:a+4000]=d[:,1]-d[:,0]
    k=np.clip((g-.020)/.014,0,1); z=p[:,2]; alt=np.clip((z-.62)/.25,0,1); kf=np.clip(((H0.y-.17)-p[:,1])/.14,0,1)*(z>3.3); k=k*alt*(1-kf)*(1-.6*((z>3.62)))   # bacak altı ve burun açık
    c=CA+(CB-CA)*k[:,None]; c=c*(1+.10*np.sin(p[:,0:1]*31+p[:,2:3]*17))
    ac=np.maximum(np.clip((.72-z)/.35,0,1),kf*.55); gob=np.clip((1.50-z)/.12,0,1)*(z>1.28)*(np.abs(p[:,0])<.2)*(np.abs(p[:,1])<.17); ac=np.maximum(ac,gob*.8); c=c+(CD-c)*ac[:,None]
    ay=np.clip((.13-z)/.03,0,1); c=c+(np.array(lin('#3a2a20'))-c)*ay[:,None]; bu=np.clip(((H0.y-.41*KB)-p[:,1])/.06,0,1)*(z>3.3); c=c+(np.array(lin('#8d6a58'))-c)*(bu*.7)[:,None]; return c
def dik(a,b,p): ab=b-a; t=np.clip(((p-a)@ab)/(ab@ab),0,1); return np.sqrt(((p-a-t[:,None]*ab)**2).sum(1)),t
class Zurafa:
    """at(...) her karede deriyi, tüyü, gözleri yerleştirir. Boyun: hedef noktaya bakan yay."""
    def __init__(s,par=None,tuy=1.0,govde=True,yagmurluk=False,kil=170000,seed=3):
        s.o=empty('zurafa',par); s.yg=None; s.govde=govde; vb,fb=heykel(govde_par(),.019,5,'gov'); vh,fh=heykel(kafa_par(),.0095,5,'kaf_'); vh=(vh-np.array(H0))*KB+np.array(H0)
        keep=np.ones(len(vb),bool) if govde else vb[:,2]>2.0
        if not govde: ix=np.cumsum(keep)-1; fb=[tuple(ix[i] for i in f) for f in fb if all(keep[i] for i in f)]; vb=vb[keep]
        s.nb=len(vb); s.R=np.vstack([vb,vh]); F=fb+[tuple(i+s.nb for i in f) for f in fh]; s.F=F
        s.bones=['root']+['n%d'%i for i in range(6)]+['head','earL','earR']+[k+str(j) for k in LEG for j in(0,1,2)]; W=np.zeros((len(s.R),len(s.bones))); p=s.R; bi={b:i for i,b in enumerate(s.bones)}
        # boyun ağırlığı: zincir parametresi
        N=np.array(NK); T=np.zeros(len(p)); D=np.full(len(p),9.)
        for i in range(6): d,t=dik(N[i],N[i+1],p); m=d<D; D[m]=d[m]; T[m]=(i+t)[m]
        ust=np.clip((p[:,2]-1.80+(-.30-p[:,1])*.55)/.30,0,1); ust[(p[:,1]>.05)&(p[:,2]<2.4)]=0; u=np.clip(T,0,5.999)
        nw=np.zeros((len(p),6)); 
        for i in range(6): nw[:,i]=np.clip(1-np.abs(u-.5-i)/1.0,0,1)
        nw/=nw.sum(1,keepdims=True)
        W[:,0]=1-ust; W[:,1:7]=nw*ust[:,None]
        hh=np.arange(len(p))>=s.nb; W[hh]=0; W[hh,bi['head']]=1
        hk=(~hh)&(p[:,2]>3.42); a=np.clip((p[:,2]-3.42)/.22,0,1); W[hk]*=(1-a[hk])[:,None]; W[hk,bi['head']]+=a[hk]
        for sx,e in((1,'earL'),(-1,'earR')): a=np.clip((sx*p[:,0]-.150*KB)/.05,0,1)*hh*(p[:,1]>H0.y-.05*KB); W[:,bi['head']]-=a*hh; W[:,bi[e]]+=a
        if govde:
            for k,L in LEG.items():
                m=(~hh)&(np.sign(p[:,0])==np.sign(L[0].x))&((p[:,1]<.02) if k[0]=='F' else (p[:,1]>=.02))&(p[:,2]<1.66); z=p[:,2]; g=np.clip((1.62-z)/.36,0,1)*m
                a1=np.clip((L[1].z+.09-z)/.18,0,1); a2=np.clip((L[2].z+.06-z)/.12,0,1); w0=g*(1-a1); w1=g*a1*(1-a2); w2=g*a1*a2
                W*=(1-g)[:,None]; W[:,bi[k+'0']]+=w0; W[:,bi[k+'1']]+=w1; W[:,bi[k+'2']]+=w2
        W[W<0]=0; s.W=W/W.sum(1,keepdims=True); s.bi=bi
        C=leke(s.R); s.C=C; m=bpy.data.materials.new('deri_z'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; at=n.nodes.new('ShaderNodeAttribute'); at.attribute_name='renk'; n.links.new(at.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6; b.inputs['Subsurface Weight'].default_value=.08; b.inputs['Subsurface Radius'].default_value=(.02,.008,.004)
        s.me=mesh('zderi',s.R,F,m,s.o); d=s.me.data; q=d.attributes.new('renk','FLOAT_COLOR','POINT'); q.data.foreach_set('color',np.c_[C*.8,np.ones(len(C))].astype('f').ravel())
        s._tuy(kil,tuy,seed); s._kafa()
    def _tuy(s,n,boy,seed):
        r=np.random.default_rng(seed); T=[]; [T.extend(((f[0],f[1],f[2]),(f[0],f[2],f[3])) if len(f)==4 else (f[:3],)) for f in s.F]; T=np.array(T); P=s.R; a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]]; A=np.linalg.norm(np.cross(b-a,c-a),axis=1); cz=(a[:,2]+b[:,2]+c[:,2])/3
        A=A*np.where(cz>3.45,3.2,np.where(cz>1.9,1.5,.8)); k=r.choice(len(T),n,p=A/A.sum()); u=r.random((n,2)); m=u.sum(1)>1; u[m]=1-u[m]; s.T=T[k]; s.bc=np.c_[1-u.sum(1),u]; root=(P[s.T]*s.bc[:,:,None]).sum(1); s.root=root
        # tüy boyu ve akış yönü (dinlenme uzayında aşağı/geri)
        z=root[:,2]; L=np.full(n,.026); L[z>3.45]=.017; L[z<.95]=.014; bu=(root[:,1]<H0.y-.36*KB)&(z>3.3); L[bu]=.004; L[(z<.13)]=.003; ku=(np.abs(root[:,0])>.17*KB)&(z>3.6); L[ku]=.030; L*=boy*r.uniform(.7,1.25,n)
        fl=np.zeros((n,3)); fl[:]=(0,.25,-1); g=(z<2.1); fl[g]=(0,.9,-.55); k_=(z>3.5)&(root[:,1]<-.80); fl[k_]=(0,1,.12); fl[ku]=np.c_[np.sign(root[ku,0]),np.zeros(ku.sum()),np.full(ku.sum(),.2)]; fl+=r.normal(0,.16,(n,3)); s.fl=fl; s.L=L
        # yele: ense boyunca dik fırça
        ne=(root[:,1]>np.interp(z,[1.9,3.7],[-.27,-.80]))&(z>2.02)&(z<3.86)&(root[:,1]<-.16)&(np.abs(root[:,0])<.024); s.L[ne]=.085*r.uniform(.75,1.1,ne.sum()); s.fl[ne]=(0,.25,.35); s.ne=ne; s.jit=r.normal(0,.10,(n,3))
        C=leke(root)*r.uniform(.86,1.14,(n,1)); C[ne]=np.array(lin('#6b3416'))*r.uniform(.7,1.2,(ne.sum(),1)); me=bpy.data.hair_curves.new('tuy'); me.add_curves([4]*n); s.hc=me; o=bpy.data.objects.new('tuy',me); link(o,s.o)
        rd=np.tile(np.array([1,.85,.55,.08]),n)*np.repeat(np.where(s.L>.06,.0014,np.where(z>3.45,.0006,.0010)),4); q=me.attributes.get('radius') or me.attributes.new('radius','FLOAT','POINT'); q.data.foreach_set('value',rd.astype('f'))
        q=me.attributes.new('renk','FLOAT_COLOR','CURVE'); q.data.foreach_set('color',np.c_[C,np.ones(n)].astype('f').ravel()); m=bpy.data.materials.new('kil'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='renk'; nt.links.new(at.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55; b.inputs['Specular IOR Level'].default_value=.25; b.inputs['Sheen Weight'].default_value=.15; me.materials.append(m); s.kmat=b
    def _kafa(s):
        h=s.h=empty('zkafa',s.o); g=lambda x,y,z:(x,y,z); eye=mat('zgoz','#efe6d6',.10,coat=.8); iris=mat('ziris','#5a2f12',.12,coat=1); pup=mat('zpup','#050303',.05,coat=1); sp=glow('zspec','#fff4e2',2.2); lid=mat('zkapak','#b9824a',.6,var=.15,vs=30,bump=.2,bs=90); ln=mat('zcizgi','#1e120b',.5); s.eyes=[]; s.lids=[]
        n=iris.node_tree; b=n.nodes['Principled BSDF']; tc=n.nodes.new('ShaderNodeTexCoord'); vl=n.nodes.new('ShaderNodeVectorMath'); vl.operation='LENGTH'; sx=n.nodes.new('ShaderNodeVectorMath'); sx.operation='MULTIPLY'; sx.inputs[1].default_value=(1,0,1); n.links.new(tc.outputs['Object'],sx.inputs[0]); n.links.new(sx.outputs[0],vl.inputs[0]); cr=n.nodes.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.35; e[0].color=(*lin('#a05c20'),1); e[1].position=1; e[1].color=(*lin('#2e1407'),1); x=e.new(.75); x.color=(*lin('#7a3e14'),1); n.links.new(vl.outputs['Value'],cr.inputs[0]); n.links.new(cr.outputs[0],b.inputs['Base Color'])
        for sg in(-1,1):
            e=empty('zg',h,(sg*.128,-.135,.050)); e.rotation_euler=(0,0,sg*.62); ic=empty('zi',e); R=.061
            sph((0,0,0),R,eye,e,seg=36); sph((0,-R*.60,0),(R*.80,R*.46,R*.80),iris,ic,seg=36); sph((0,-R*.865,0),(R*.50,R*.22,R*.52),pup,ic,seg=28); sph((-R*.26,-R*1.045,R*.30),(R*.13,R*.04,R*.13),sp,e,seg=14); sph((R*.20,-R*1.06,-R*.20),(R*.05,R*.02,R*.05),sp,e,seg=10); s.eyes.append((e,ic,sg))
            for up in(1,-1):
                r_=R*1.075; Q=[[V((r_*math.cos(a),-r_*math.sin(a)*math.cos(b),up*r_*math.sin(a)*math.sin(b))) for a in[pi*i/26 for i in range(27)]] for b in[pi/2*j/12 for j in range(13)]]; l=mesh('zkp',*rings(Q,False,False),lid,e); l.modifiers.new('s','SOLIDIFY').thickness=.007
                K=[V((r_*1.02*math.cos(a),-r_*1.02*math.sin(a),0)) for a in[pi*i/20 for i in range(21)]]; mesh('zcz',*tube(K,[.002,.0045,.005,.0045,.002],8),ln,l)
                if up>0:
                    vs=[];fs=[]
                    for i in range(22):
                        a=pi*(.10+.80*i/21); p=V((r_*math.cos(a),-r_*math.sin(a),0)); d=V((math.cos(a)*.55,-math.sin(a),.75)).normalized(); L_=.050*(.75+.35*math.sin(a)); v,f=tube([p,p+d*L_*.5,p+d*L_+V((0,0,L_*.35))],[.0024,.0018,.0004],5); b0=len(vs); vs+=v; fs+=[tuple(k+b0 for k in q) for q in f]
                    mesh('zkir',vs,fs,ln,l)
                s.lids.append((l,up))
        hr=mat('zboynuz','#6e4526',.8,var=.4,vs=25,bump=.6,bs=80); tp=mat('zuc','#1c120c',.95,bump=1,bs=90)
        for sg in(-1,1): mesh('byn',*tube([(sg*.055,.0,.12),(sg*.066,.012,.20),(sg*.070,.026,.275)],[.034,.025,.027],18,14),hr,h); sph((sg*.071,.028,.292),(.036,.036,.030),tp,h,seg=20)
        nz=mat('zburun','#24140f',.5); [sph((sg*.047,-.470,-.052),(.013,.009,.0075),nz,h,seg=16,rot=(.2,sg*.5,sg*.55)) for sg in(-1,1)]
        s.agiz=mesh('zagz',*tube([(-.101,-.370,-.092),(-.088,-.425,-.105),(-.050,-.470,-.112),(0,-.482,-.108),(.050,-.470,-.112),(.088,-.425,-.105),(.101,-.370,-.092)],[.0010,.0028,.0036,.0040,.0036,.0028,.0010],8,26),nz,h)
        s.dil=mesh('zdil',*tube([(0,-.44,-.11),(0,-.47,-.115),(0,-.50,-.12)],[.02,.02,.01],12,12,flat=.45),mat('zdilm','#3a2a44',.25,coat=.7),h); s.dil.hide_render=True
        ki=mat('zkulici','#e9c9a0',.8,var=.2,vs=20)
    def at(s,t,loc=(0,0,0),yon=0,hedef=None,boyun=None,bas=(0,0,0),bak=(0,0),kapak=0.0,yuru=None,kulak=(0,0),nefes=1,dil=None,cok=0.0,ruz=0.0):
        """boyun: 6 eklem için (öne eğim, yana eğim) toplamı; bas=(pitch,yaw,roll); yuru: faz (tur) ya da None"""
        s.o.location=(loc[0],loc[1],loc[2]-.045); s.o.rotation_euler=(0,0,yon); E=__import__('mathutils').Euler; B={}
        bz=.010*math.sin(2*pi*t*.32)*nefes+(0 if yuru is None else .022*math.cos(4*pi*yuru)); I=Matrix.Translation((0,0,bz-cok)); B['root']=I
        bf,bs=boyun or (0,0); M=I
        if yuru is not None: bf+=.10*math.sin(4*pi*yuru+.6)
        for i in range(6):
            w=(.24,.20,.17,.15,.13,.11)[i]; c=NK[i]; R=Matrix.Translation(c)@E((bf*w+.012*nefes*math.sin(2*pi*t*.32+.5*i),bs*w*.9+ruz*.02*math.sin(2*pi*t*.5+i),0)).to_matrix().to_4x4()@Matrix.Translation(-c); M=M@R; B['n%d'%i]=M
        c=NK[6]; H=M@Matrix.Translation(c)@E((bas[0],bas[2],bas[1]),'YXZ').to_matrix().to_4x4()@Matrix.Translation(-c); B['head']=H
        for sg,e,k in((1,'earL',kulak[0]),(-1,'earR',kulak[1])): c=V((sg*.15*KB,H0.y+.055*KB,H0.z+.07*KB)); B[e]=H@Matrix.Translation(c)@E((0,-sg*k*.6,-sg*k*.7)).to_matrix().to_4x4()@Matrix.Translation(-c)
        ph=dict(FL=.0,FR=.5,BL=.78,BR=.28)
        for k,L in LEG.items():
            if yuru is None: A=I
            q=0 if yuru is None else (yuru+ph[k])%1; on=k[0]=='F'
            # adım: yerde 0-.62 geri kayar, havada .62-1 öne
            if yuru is None: sw=0;kd=0;bl=0
            elif q<.62: f=q/.62; sw=lerp(.30,-.30,f); kd=0; bl=lerp(-.05,.12,f)
            else: f=(q-.62)/.38; sw=lerp(-.30,.30,ease(f)); kd=math.sin(pi*f); bl=.55*math.sin(pi*f)
            a0=-sw-(0.34*kd if on else .10*kd); a1=(1.0*kd if on else -.55*kd); a2=(.35*bl if on else .75*kd+.1*bl)
            sa=lambda c,a:Matrix.Translation(c)@Matrix.Rotation(a,4,'X')@Matrix.Translation(-c)
            M0=I@sa(L[0],a0); M1=M0@sa(L[1],a1); M2=M1@sa(L[2],a2); B[k+'0'],B[k+'1'],B[k+'2']=M0,M1,M2
        G=np.array([np.array(B[b])[:3] for b in s.bones]); s.B=B; Mv=np.einsum('vb,bij->vij',s.W,G); P=np.einsum('vij,vj->vi',Mv[:,:,:3],s.R)+Mv[:,:,3]
        if s.govde: dz=P[:s.nb,2].min()-.040; P[:,2]-=dz; Mv[:,2,3]-=dz; H=Matrix.Translation((0,0,-dz))@H; T_=Matrix.Translation((0,0,-dz)); B.update({k:T_@v for k,v in B.items()})
        s.P=P; s.Mv=Mv
        d=s.me.data; d.vertices.foreach_set('co',P.astype('f').ravel()); d.update()
        nr=np.empty(3*len(P),'f'); d.vertices.foreach_get('normal',nr); nr=nr.reshape(-1,3); s.N=nr
        r=(P[s.T]*s.bc[:,:,None]).sum(1); n=(nr[s.T]*s.bc[:,:,None]).sum(1); Mr=(Mv[s.T][:,:,:,:3]*s.bc[:,:,None,None]).sum(1); f=np.einsum('vij,vj->vi',Mr,s.fl); f-=n*(f*n).sum(1,keepdims=True); f/=np.linalg.norm(f,axis=1,keepdims=True)+1e-6
        if ruz: f+=ruz*.25*np.sin(t*7+r[:,2:3]*9+r[:,0:1]*5)*np.array([[1,.2,0]])
        L=s.L[:,None]; ne=s.ne[:,None]; ou=np.where(ne,1.0,.42); d1=n*ou+f*np.where(ne,.25,.62)+s.jit*np.where(ne,.6,1); d2=n*np.where(ne,.95,.16)+f*np.where(ne,.4,.95)+s.jit; Q=np.stack([r-n*.002,r+d1*L*.34,r+d1*L*.34+d2*L*.36,r+d1*L*.34+d2*L*.75],1); s.hc.attributes['position'].data.foreach_set('vector',Q.astype('f').ravel()); s.hc.update_tag()
        if s.yg: s._yag(t,yuru,ruz)
        s.h.matrix_basis=H@Matrix.Translation(H0)@Matrix.Scale(KB,4); 
        for (e,ic,sg) in s.eyes: ic.rotation_euler=(bak[1],0,bak[0]-sg*.30)
        for l,up in s.lids: a=(lerp(.70,.0,kapak) if up>0 else lerp(.62,.05,kapak)); l.rotation_euler.x=-a if up>0 else a
        if dil is not None:
            s.dil.hide_render=dil<.02; e=dil; setmesh(s.dil.data,*tube([(0,-.43,-.115),(0,-.47-.01*e,-.118),(0,-.49-.05*e,-.135-.03*e),(0,-.49-.09*e,-.16-.10*e),(0,-.50-.06*e,-.16-.17*e)],[.022,.024,.022,.018,.008],12,20,flat=.42))

    def yagmurluk(s):   # iki parça sarı muşamba: gövde örtüsü + boyunluk (kaynak: iki parçalı, su geçirmez)
        m=mat('musamba','#c98a14',.52,var=.16,vs=4,bump=.25,bs=18,coat=.12); tr=mat('mustrim','#7a3f12',.5,var=.2,vs=9,bump=.3,bs=60); br=mat('musdug','#d9a441',.25,.9); s.yg=dict(m=m)
        s.yg['nu'],s.yg['nv']=64,56; s.yg['g']=mesh('ygov',*s._govde(0,None,0),m,s.o); s.yg['g'].modifiers.new('s','SOLIDIFY').thickness=.014
        s.yg['e']=mesh('yete',*s._kenar(),tr,s.o); s.yg['b']=mesh('yboy',*s._boyun(0,0),m,s.o); s.yg['b'].modifiers.new('s','SOLIDIFY').thickness=.013; s.yg['y']=mesh('yyak',*s._boyun(0,0,yak=1),tr,s.o); s.yg['d']=[sph((0,0,0),(.026,.012,.026),br,s.o,seg=18) for _ in range(5)]
    def _govde(s,t,yuru,ruz):
        nu,nv=64,56; bz=s.B['root'].translation.z if hasattr(s,'B') else 0; vs=np.empty(((nu+1)*(nv+1),3)); k=0; ph=0 if yuru is None else yuru; s.et=[]
        for i in range(nu+1):
            u=-1+2*i/nu; y=.0+.76*math.sin(u*pi/2); w=.43*(max(0,1-abs(math.sin(u*pi/2))**3.2))**.5; top=2.09+.05*max(0,-y)-.10*max(0,y)**1.5*2-.30*(1-min(1,w/.30))**2
            for j in range(nv+1):
                v=-1+2*j/nv; a=abs(v); sg=1 if v>=0 else -1; hem=1.10+.05*math.sin(y*5)
                if a<.45: th=a/.45*pi/2; x=w*math.sin(th); z=top-.36*(1-math.cos(th)); d=0
                else: f=(a-.45)/.55; x=w*(1+.10*f); z=lerp(top-.36,hem,f); d=f
                fo=d*(.026*math.sin(y*19+sg*1.3*min(1,w/.3))+.020*math.sin(y*31+2)); sal=d*(.030*math.sin(2*pi*(ph*2)+y*3+sg*min(1,w/.3))*(yuru is not None)+ruz*.045*math.sin(t*5.5+y*4+sg*min(1,w/.3))); n=1 if w>.3 else w/.3
                vs[k]=(sg*(x+(fo+sal)*n),y+math.copysign(1,y)*(fo+.05*d)*(1-n),z+bz+.006*math.sin(y*23+x*31)); k+=1
        s.hem=(vs[[i*(nv+1) for i in range(nu+1)]],vs[[i*(nv+1)+nv for i in range(nu+1)]],vs[:nv+1],vs[-(nv+1):])
        return vs,[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]
    def _kenar(s):
        vs=[];fs=[]
        for L in s.hem: v,f=tube([V(p) for p in L],.013,8); b=len(vs); vs+=v; fs+=[tuple(k+b for k in q) for q in f]
        return vs,fs
    def _nok(s,p):   # dinlenme noktası -> boyun kemikleriyle konum
        p=np.array(p,float); N=np.array(NK); T=np.zeros(len(p)); D=np.full(len(p),9.)
        for i in range(6): d,t=dik(N[i],N[i+1],p); m=d<D; D[m]=d[m]; T[m]=(i+t)[m]
        G=np.array([np.array(s.B['n%d'%i])[:3] for i in range(6)]); w=np.stack([np.clip(1-np.abs(np.clip(T,0,5.99)-.5-i),0,1) for i in range(6)],1); w/=w.sum(1,keepdims=True); M=np.einsum('vb,bij->vij',w,G); return np.einsum('vij,vj->vi',M[:,:,:3],p)+M[:,:,3]
    def _boyun(s,t,ruz,yak=0):
        P=[V((0,-.30,1.80))]+NK[:]; R=[.335,.282,.236,.205,.186,.176,.172,.170]; C=spline(P,44); r=interp(R,44); A=(0,36) if not yak else (35,37); vs=[]; n=40
        for i in range(A[0],A[1]+1):
            c=C[i]; tn=(C[min(i+1,44)]-C[max(i-1,0)]).normalized(); e1=V((1,0,0)); e2=tn.cross(e1).normalized()
            for j in range(n):
                a=2*pi*j/n; q=r[i]*(1+.022*math.sin(5*a+i*.55)+.016*math.sin(i*1.35+2*math.cos(a)))*(1+((.07+.07*(i-35)) if yak else 0))+.004; vs.append(c+e1*math.cos(a)*q+e2*math.sin(a)*q)
        if not hasattr(s,'B'): return vs,[]
        m=A[1]-A[0]+1; return s._nok(vs),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]
    def _yag(s,t,yuru,ruz):
        setmesh(s.yg['g'].data,*s._govde(t,yuru,ruz)); setmesh(s.yg['e'].data,*s._kenar()); vb=s._boyun(t,ruz); setmesh(s.yg['b'].data,*vb); setmesh(s.yg['y'].data,*s._boyun(t,ruz,1)); n=40; Q=vb[0].reshape(-1,n,3)
        for k,d in enumerate(s.yg['d']):
            i=6+k*6; c=Q[i].mean(0); q=Q[i]; j=int(np.argmin(q[:,1])); p=q[j]; d.location=V(p)+(V(p)-V(c)).normalized()*.012; d.rotation_mode='QUATERNION'; d.rotation_quaternion=(V(p)-V(c)).to_track_quat('-Y','Z')
