import json,soundfile as sf,math
H=sf.info('hm.wav').duration; HD=round(math.ceil((.15+H+.45)*30)/30,4); L=json.load(open('b.json')); E=L[-1]['end']; TOT=min(37.0,math.ceil((HD+E+.9)*30)/30); BD=round(TOT-HD,4); print('HD',HD,'BD',BD,'ses sonu',E,'toplam',TOT,'artan',round(BD-E,2))
f=lambda x:round(round(x*30)/30,4); c=[0]+[f(l['start']-.14) for l in L[1:]]+[BD]; m=f(L[0]['start']+(L[0]['end']-L[0]['start'])*.50)
S=[['s1',0,m],['s2',m,c[1]]]+[['s%d'%(i+2),c[i],c[i+1]] for i in range(1,7)]; S=[[k,a,round(b-a,4)] for k,a,b in S]; json.dump(dict(HD=HD,BD=BD,TOT=TOT,shots=S),open('plan.json','w'),indent=1); [print(*s) for s in S]
