# ses sürelerinden sahne planı: toplam 40,0 sn
import json,soundfile as sf,math
H=sf.info('hm.wav').duration; HD=round(math.ceil((.15+H+.5)*30)/30,4); TOT=40.0; BD=round(TOT-HD,4); L=json.load(open('b.json')); E=L[-1]['end']; print('HD',HD,'BD',BD,'ses sonu',E,'artan',round(BD-E,2))
f=lambda x:round(round(x*30)/30,4)
st=[l['start'] for l in L]; c=[0]+[f(s-.14) for s in st[1:]]+[BD]
fire=c[3]; end=c[4]; mid=f(fire+min(1.75,(end-fire)*.5))
S=[['s1',c[0],c[1]],['s2',c[1],c[2]],['s3',c[2],c[3]],['s4',fire,mid],['s5',mid,end],['s6',c[4],c[5]],['s7',c[5],c[6]],['s8',c[6],c[7]],['s9',c[7],BD]]
S=[[k,a,round(b-a,4)] for k,a,b in S]; json.dump(dict(HD=HD,BD=BD,shots=S),open('plan.json','w'),indent=1); [print(*s) for s in S]
