import json,numpy as np,soundfile as sf,re
B=json.load(open('../b.json')); P=json.load(open('../plan.json')); HD=P['HD']; use=[(1,'s2'),(2,'s3'),(3,'s4'),(4,'s5'),(5,'s6'),(7,'sE')]; t=0; L=[]
f=lambda x:round(round(x*30)/30,4)
for n,(i,s) in enumerate(use):
    t+=.3 if n else .04; q=B[i]['end']-B[i]['start']; L.append(dict(text=B[i]['text'],start=round(t,3),end=round(t+q,3))); t+=q
D={k:d for k,a,d in P['shots']}; BD=f(t+.9); c=[0]+[f(l['start']-.14) for l in L[1:]]+[BD]
S=[[use[i][1],c[i],round(c[i+1]-c[i],4)] for i in range(6)]; print(S,[(s,round(D.get(s,4.1)-d,3)) for s,_,d in S])
json.dump(dict(HD=HD,BD=BD,TOT=round(HD+BD,4),shots=S),open('plan.json','w')); json.dump(L,open('b.json','w'),ensure_ascii=False)
for n in ('bm','bsfx'): sf.write(n+'.wav',np.zeros((int(BD*48000),2)),48000)
sf.write('hsfx.wav',np.zeros((48000*6,2)),48000)
