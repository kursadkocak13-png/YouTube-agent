# efekt_yaz.py : plan.json + b.json -> episodes/124_kayip_13_gun/efekt.json (gerçek kayıtlar)
import json
P=json.load(open('plan.json')); B=json.load(open('b.json')); HD=P['HD']; T=P['TOT']; S={k:HD+a for k,a,d in P['shots']}; D={k:d for k,a,d in P['shots']}; r=lambda x:round(x,2)
sat=[.12]+[round(HD+l['start'],3) for l in B]; t2=S['s2']+D['s2']*.42; e2=t2+min(.055,D['s2']*.30/14)*13; t3=S['s3']+D['s3']*.44; t6=S['s6']+D['s6']*.50; t7=S['s7']+D['s7']*.40
yatak=[['saattik',0,S['s2'],-38],['ates',S['s2']-.1,S['s4'],-42],['ates',S['s5']-.1,S['s6']+.1,-39,2.0],['colruzgar',S['s6']-.15,S['s7']+.15,-37],['saattik',S['s7'],T,-39]]
v=[['kagitucus_k',.34,-13],['sayfa',1.25,-20],['horoz_k',HD+.02,-22],['kagitkaris',t2,-14],['parilti2',e2,-22],['muhur1',t3-.02,-8],['kagitucus_k',t3+.06,-16]]
v+=[['tahtadus',S['s4']+.35+.045*q+.45,x] for q,x in((0,-20),(3,-18),(6,-21),(9,-19),(12,-20))]+[['tahtadus',S['s4']+D['s4']*.55,-13]]
v+=[['mumsondur',S['s5']+D['s5']*k-.12,x] for k,x in((.34,-17),(.52,-18))]+[['yirtik',t6-.03,-14],['parilti3',t6+.12,-19],['tahtadus',t7-.02,-14],['parilti2',t7+.05,-22]]
json.dump(dict(satir=sat,muzik=-11,yatak=[[a,r(max(0,b)),r(c),*x] for a,b,c,*x in yatak],vurus=[[a,r(b),c] for a,b,c in v]),open('/home/user/youtube-agent/episodes/124_kayip_13_gun/efekt.json','w'),ensure_ascii=False,indent=1); print(sat,T)
