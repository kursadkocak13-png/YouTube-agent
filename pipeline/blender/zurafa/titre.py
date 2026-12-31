# titre.py <video> : sahne içi ani parlaklık değişimi (titreme) — 6x4 ızgarada ikinci fark
import subprocess,sys,numpy as np
for f in sys.argv[1:]:
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=54:96:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,96,54).astype(float)
    g=a.reshape(len(a),8,12,6,9).mean((2,4))      # 8x6 bölge
    d2=np.abs(g[2:]-2*g[1:-1]+g[:-2]); t=np.unravel_index(d2.argmax(),d2.shape)
    print(f,'kare',len(a),'max2fark %.1f'%d2.max(),'kare/bölge',t[0]+1,t[1:],'ort %.2f'%d2.mean(),'bölge ort max %.2f'%d2.mean(0).max())
