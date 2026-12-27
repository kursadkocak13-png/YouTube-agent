# efekt_yaz.py : plan.json + b.json -> episodes/123_kasikci_elmasi/efekt.json (gerçek kayıtlar, sahne olaylarına oturur)
import json
P=json.load(open('plan.json')); B=json.load(open('b.json')); HD=P['HD']; T=P['TOT']; S={k:HD+a for k,a,d in P['shots']}; D={k:d for k,a,d in P['shots']}; r=lambda x:round(x,2)
sat=[.12]+[round(HD+l['start'],3) for l in B]
yatak=[['pazar',0,S['s2']+.1,-38],['colruzgar',S['s2']-.1,S['s3']+.1,-40],['ates',S['s3']-.1,S['s6']+.1,-40],['ates',S['s7']-.1,S['s8']+.1,-41,2.0],['pazar',S['s8']-.15,T,-38,2.0]]
v=[['kasik1',.38,-13],['kasik2',.74,-14],['kasik1',1.10,-13],['parilti2',S['s1']+.35,-24],['kazma',S['s2']+.25,-15],['parilti3',S['s2']+min(1.75,D['s2']*.45)+.35,-20]]
for i in range(10): v.append([['akce1','akce2'][i%2] if i==0 else 'akce2',S['s3']+.75+.19*i+.16,[-16,-18,-17,-19][i%4]])
v+=[['kumas2',S['s4']+.25,-19],['kumas2',S['s4']+1.0,-21],['gecis',S['s4']+D['s4']*.60,-19],['kumas2',S['s5']+1.15,-20]]
t=S['s6']+min(1.35,D['s6']*.42); v+=[['tascatla',t,-11],['parilti3',t+.4,-18],['gecis',S['s7']+D['s7']*.52,-22],['parilti2',S['s7']+.3,-24]]
json.dump(dict(satir=sat,muzik=-11,yatak=[[a,r(max(0,b)),r(c),*x] for a,b,c,*x in yatak],vurus=[[a,r(b),c] for a,b,c in v]),open('/home/user/youtube-agent/episodes/123_kasikci_elmasi/efekt.json','w'),ensure_ascii=False,indent=1); print(sat,T)
