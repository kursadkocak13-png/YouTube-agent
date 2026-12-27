# tara.py v_s1.mp4 ... : tek karelik sıçrama/bozuk kare taraması
import subprocess as sp,sys,numpy as np
for f in sys.argv[1:]:
    a=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-vf','scale=54:96','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,96,54,3).astype(float)
    d=np.abs(np.diff(a,axis=0)).mean((1,2,3)); m=np.median(d); print(f,len(a),'medyan',round(m,2),'maks',round(d.max(),2),[(i+1,round(x,1)) for i,x in enumerate(d) if x>max(4*m,4)])
