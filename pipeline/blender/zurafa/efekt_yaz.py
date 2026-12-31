# efekt_yaz.py : plan.json + b.json -> efekt.json (hepsi gerçek kayıt; efektler görüntüdeki ana denk gelir)
import json
P=json.load(open('plan.json')); B=json.load(open('b.json')); HD=P['HD']; T=P['TOT']; S={k:HD+a for k,a,d in P['shots']}; D={k:d for k,a,d in P['shots']}; S['s0'],D['s0']=0,HD; r=lambda x:round(x,2); e=lambda k:S[k]+D[k]
sat=[.12]+[round(HD+l['start'],3) for l in B]; v=[]
v+=[['gicirti',.0,-17],['kumas',S['s0']+.75,-20],['gicirti',S['s1']+.9,-21],['kumas',S['s1']+1.35,-22]]
v+=[['marti',S['s2']+.35,-21],['marti',S['s2']+2.9,-24],['kumas',S['s2']+1.9,-23]]
t=S['s4']+.2
while t<e('s4')-.3: v.append(['adim3' if int(t*10)%2 else 'adim4',t,-23]); t+=.69
t=S['s5']+.25
while t<e('s5')-.2: v.append(['adim2',t,-24]); t+=.69
v+=[['hisirti',S['s6']+1.0,-20],['kumas',S['s6']+.2,-23]]
yatak=[['tipi',0,e('s0'),-27],['deniz',0,e('s0')+.1,-24],['yagmur',0,e('s0'),-25],['gok',.1,e('s1'),-22],['yagmur',S['s1']-.1,e('s1'),-33],['deniz',S['s1']-.1,e('s1'),-32],
 ['deniz',S['s2']-.15,e('s2')+.1,-28],['kuslar',S['s3']-.1,e('s3'),-30],['topradim',S['s3'],e('s3'),-28],['yagmur',S['s4']-.15,e('s4')+.1,-24],['kalabalik',S['s5']-.2,e('s5')+.15,-22],['kuslar',S['s6']-.1,e('s6'),-29,3],['cirkir',S['s7']-.1,T,-31]]
json.dump(dict(satir=sat,muzik=-11,yatak=[[x,r(max(0,b)),r(min(c,T)),*q] for x,b,c,*q in yatak],vurus=[[x,r(max(0,b)),c] for x,b,c in v]),open('/home/user/youtube-agent/episodes/131_zurafa/efekt.json','w'),ensure_ascii=False,indent=1); print(sat,T,len(v))
