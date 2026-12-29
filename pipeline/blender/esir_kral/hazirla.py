# hazirla.py : satır sesleri → plan.json (sahne süreleri) + b.json + cap girdi + efekt satırları
import json,math,numpy as np,soundfile as sf
T=[l.strip().partition('|') for l in open('/home/user/youtube-agent/episodes/127_esir_kral/metin.txt') if l.strip()]; SR=24000
import os
def d(i):
    if not os.path.exists(f'v4_lines/{i:03d}.npy'): return 2.5   # henüz yok (geçici)
    w=np.load(f'v4_lines/{i:03d}.npy'); a=np.where(np.abs(w)>.012)[0]; return (a[-1]-a[0])/SR+.05
w=np.load('v4_lines/000.npy'); sf.write('hm.wav',w,SR); HD=math.ceil((.12+d(0)+.45)*30)/30; t=0; L=[]
for i,(x,_,g) in enumerate(T): t+=(float(g or .3) if i else 0); q=d(i+1); L.append(dict(text=x.strip(),start=round(t,3),end=round(t+q,3))); t+=q

json.dump(L,open('b.json','w'),ensure_ascii=False,indent=1); BD=math.ceil((t+.9)*30)/30; f=lambda x:round(round(x*30)/30,4); c=[0]+[f(l['start']-.14) for l in L[1:]]+[BD]
S=[]; q=lambda i,x:round(round(c[i]*30+x*30)/30,4); K=c[:2]+[c[1],q(1,(c[2]-c[1])*.52)]+[c[2],q(2,(c[3]-c[2])*.30)]+c[3:]   # 2. ve 3. satır iki sahne
K=[c[0],c[1],q(1,(c[2]-c[1])*.52),c[2],q(2,(c[3]-c[2])*.30)]+c[3:]; S=[['s%d'%(i+1),K[i],round(K[i+1]-K[i],4)] for i in range(len(K)-1)]; json.dump(dict(HD=round(HD,4),BD=round(BD,4),TOT=round(HD+BD,4),shots=S),open('plan.json','w'),indent=1)
print('HD',HD,'TOT',HD+BD); [print(*s) for s in S]; print([.12]+[round(HD+l['start'],3) for l in L])
