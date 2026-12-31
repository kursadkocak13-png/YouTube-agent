# pus.py : puslu/pussuz ornekten sahne basina isik pusu haritasi (yumusak, 3. derece yuzey) -> pus_sN.png + pus.json
import numpy as np,json
from PIL import Image
L=lambda p:np.asarray(Image.open(p).convert('RGB')).astype(float)
out={}; S=[]
for n in('s1','s2','s3','s4','s5'):
    a=L(f'bn/{n}_a.png'); b=L(f'bn/{n}_c.png'); H,W=a.shape[:2]; y,x=np.mgrid[0:H,0:W]; x=x/W*2-1; y=y/H*2-1
    T=np.stack([x**i*y**j for i in range(4) for j in range(4-i)],-1).reshape(-1,10); k=slice(None,None,17); g=[]; m=np.zeros((1920,1080,3)); Y,X=np.mgrid[0:1920,0:1080]; TT=np.stack([(X/1080*2-1)**i*(Y/1920*2-1)**j for i in range(4) for j in range(4-i)],-1)
    r=np.zeros_like(a)
    for c in range(3):
        A=np.c_[b[...,c].ravel()[k],T[k]]; s=np.linalg.lstsq(A,a[...,c].ravel()[k],rcond=None)[0]; g.append(round(float(s[0]),3)); m[...,c]=TT@s[1:]; r[...,c]=b[...,c]*s[0]+(T@s[1:]).reshape(H,W)
    m=np.clip(m+np.random.default_rng(1).uniform(-.5,.5,m.shape),0,255); Image.fromarray(m.round().astype('uint8')).save(f'pus_{n}.png'); out[n]=g; r=np.clip(r,0,255); print(n,g,'pus',m.mean((0,1)).round(1),'max',m.max(),'fark',abs(r-a).mean().round(2)); S.append(np.hstack([a,b,r]).astype('uint8'))
json.dump(out,open('pus.json','w'))
o=np.hstack([np.vstack([s[:,i*W:(i+1)*W] for i in range(3)]) for s in S]); Image.fromarray(o).resize((o.shape[1]*6//10,o.shape[0]*6//10)).save('bn/pus.png')
def tit(F): 
    F=[L(f).mean(2) for f in F]; d2=[abs(F[i-1]-2*F[i]+F[i+1]) for i in range(1,len(F)-1)]; q=np.mean(d2,0); return q.mean().round(3),np.percentile(q,99).round(2),q.max().round(1)
print('titreme s2 yeni',tit([f'bn/s2_t{i}.png' for i in range(5)])); print('titreme s0 eski',tit([f'fr/s0/{i:04d}.png' for i in range(60,65)])); print('titreme s6 eski',tit([f'fr/s6/{i:04d}.png' for i in range(30,35)]))
