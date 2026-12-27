# strip.py <cikti.png> <adım> s0 s1 .. : sahne şeritleri + siyah alan taraması
import subprocess as sp,sys,numpy as np
from PIL import Image
o,k=sys.argv[1],int(sys.argv[2]); R=[]
for s in sys.argv[3:]:
    a=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f'v_{s}.mp4','-vf','scale=180:320','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,320,180,3)
    b=(a.max(3)<8).mean((1,2)); m=np.median(b); print(s,len(a),'siyah şüphesi',[int(i) for i in np.where(b>m+.015)[0]]); R.append(np.concatenate(list(a[::k]),1))
W=max(r.shape[1] for r in R); C=np.zeros((320*len(R),W,3),np.uint8)
for i,r in enumerate(R): C[320*i:320*i+320,:r.shape[1]]=r
Image.fromarray(C).save(o)
