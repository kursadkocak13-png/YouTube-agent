# efekt_yaz.py : plan.json + b.json -> efekt.json (gerçek kayıtlar). Nal, kılıç, yürüyüş: gerçek kayıt.
import json,math
P=json.load(open('plan.json')); B=json.load(open('b.json')); HD=P['HD']; T=P['TOT']; S={k:HD+a for k,a,d in P['shots']}; D={k:d for k,a,d in P['shots']}; S['s0'],D['s0']=0,HD; r=lambda x:round(x,2)
sat=[.12]+[round(HD+l['start'],3) for l in B]; v=[]
m=lambda k,f:S[k]+D[k]*f
v+=[['kagitkaris',.02,-17],['kagitkaris',m('s0',.30),-20]]+[['adim%d'%(i%3+2),m('s0',.40)+.42*i,-19] for i in range(4)]+[['kumas',m('s0',.44),-24]]
v+=[['kisneme',m('s1',.60),-15]]
v+=[['sayfa',m('s2',.18),-20]]
v+=[['muhur1',S['s3']+.05,-21]]
v+=[['kilic',m('s5',.53)+.05,-11],['kumas',m('s5',.42),-23]]
v+=[['kagitkaris',S['s8']+.05,-26],['tahtadus',m('s8',.44),-15],['tahtadus',m('s8',.52)+.40,-12],['tahtadus',m('s8',.52)+.57,-21]]
yatak=[['colruzgar',S['s1']-.1,S['s2']+.1,-34],['nal',S['s1'],m('s1',.42),-27],['nal',m('s1',.55),S['s2']+.05,-25],['nal2',S['s2'],S['s3'],-31],['kuslar',S['s2'],S['s3'],-40],['kalem',S['s4'],S['s5'],-31,1.0],['kuslar',S['s5']+.7,S['s6'],-40],['mars',S['s6']-.05,S['s7']+.05,-25],['nal2',S['s6'],S['s7'],-31],['nal',S['s7'],S['s8'],-27],['kuslar',S['s7'],S['s8'],-39,3.0],['ates',S['s8']-.1,T,-41]]
json.dump(dict(satir=sat,muzik=-11,yatak=[[x,r(max(0,b)),r(c),*q] for x,b,c,*q in yatak],vurus=[[x,r(max(0,b)),r(c)] for x,b,c in v]),open('/home/user/youtube-agent/episodes/127_esir_kral/efekt.json','w'),ensure_ascii=False,indent=1); print(sat,T,len(v))
