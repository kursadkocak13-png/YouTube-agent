# lines/*.npy -> hm.wav, b.json, bm.wav, sessiz hsfx/bsfx (gerçek ses gercek_ses.py ile sonradan kurulur)
import numpy as np,soundfile as sf,json
sr=24000; T=[l.strip().partition('|') for l in open('/home/user/youtube-agent/episodes/121_timurun_fili/metin.txt') if l.strip()]
def k(i): w=np.load(f'lines/{i:03d}.npy'); a=np.where(np.abs(w)>.012)[0]; return w[max(0,a[0]-240):a[-1]+240]
sf.write('hm.wav',k(0),sr); t=.1; J=[]
for i,(x,_,g) in enumerate(T):
    if i: t+=float(g or .3)
    w=k(i+1); J.append(dict(text=x,start=round(t,3),end=round(t+len(w)/sr,3))); t+=len(w)/sr
json.dump(J,open('b.json','w'),ensure_ascii=False,indent=1); z=np.zeros(int(48000*(t+3)),'float32')
for f in('bm.wav','bsfx.wav','hsfx.wav'): sf.write(f,np.stack([z,z],1)+1e-7,48000)
