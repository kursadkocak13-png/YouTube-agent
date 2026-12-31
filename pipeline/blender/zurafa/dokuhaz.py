# Poly Haven (CC0) haritalarından tek paket: R=renk oynaması, G=pürüzlülük, B=yükseklik (normalden integral)
import numpy as np,os
from PIL import Image
S='/home/user/animasyon/doku/'
def nrm(a,k): a=a-a.mean(); a=a/(a.std()+1e-6)*k+.5; return np.clip(a,0,1)
for t in('old_planks_02','cobblestone_floor_04','dirt_floor','brown_mud_dry','weathered_brown_planks','white_sandstone_blocks_02','forrest_ground_01'):
    L=lambda s,m: np.asarray(Image.open(S+f'{t}_{s}.jpg').convert(m).resize((1024,1024),Image.LANCZOS)).astype(float)/255
    d=L('d','L'); r=L('r','L'); n=L('n','RGB'); gx=-(n[...,0]*2-1); gy=(n[...,1]*2-1)
    fx=np.fft.fftfreq(1024)[None]*2*np.pi; fy=np.fft.fftfreq(1024)[:,None]*2*np.pi; q=fx**2+fy**2; q[0,0]=1
    H=(-1j*fx*np.fft.fft2(gx)-1j*fy*np.fft.fft2(gy))/q; H[0,0]=0; H[q<(2*np.pi/300)**2]=0; h=np.real(np.fft.ifft2(H))
    Image.fromarray((np.dstack([nrm(d,.13),nrm(r,.14),nrm(h,.17)])*255).astype(np.uint8)).save(f'{S}{t}_p.png'); print(t)
