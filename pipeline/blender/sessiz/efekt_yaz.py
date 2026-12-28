# efekt_yaz.py : plan.json + b.json -> efekt.json (gerçek kayıtlar). Bölüm "sessizlik" üstüne: efekt az ve yumuşak.
import json,math
P=json.load(open('plan.json')); B=json.load(open('b.json')); HD=P['HD']; T=P['TOT']; S={k:HD+a for k,a,d in P['shots']}; D={k:d for k,a,d in P['shots']}; S['s0'],D['s0']=0,HD; r=lambda x:round(x,2)
sat=[.12]+[round(HD+l['start'],3) for l in B]; v=[]
for k in range(9):   # elçinin ayak sesi: s0'da t*1.9 döngüsü, durana kadar
    t=k/3.8+.05
    if t<HD*.46: v.append([f'adim{k%3+2}',t,-21+(k%2)])
v+=[['kumas',HD*.60,-20],['kumas',S['s1']+.05,-27],['kumas',S['s1']+D['s1']*.5,-28]]
a=S['s2']+D['s2']*.36; v+=[['cin',a+.02,-17],['cin',a+.24,-20],['cin',S['s2']+D['s2']*.70,-19]]
v+=[['kumas',S['s3']+D['s3']*k,-28] for k in(.10,.40,.70)]+[['sayfa',S['s4']+.05,-22],['parilti2',S['s5']+.2,-23],['parilti3',S['s5']+D['s5']*.42,-19],['kumas',S['s6']+D['s6']*.47,-26]]
yatak=[['kuslar',S['s1']-.1,S['s2']+.1,-41],['ates',S['s4']-.1,S['s6'],-42],['kuslar',S['s6']-.1,T,-42,3.0]]
json.dump(dict(satir=sat,muzik=-11,yatak=[[x,r(max(0,b)),r(c),*q] for x,b,c,*q in yatak],vurus=[[x,r(max(0,b)),r(c)] for x,b,c in v]),open('/home/user/youtube-agent/episodes/126_sessiz_saray/efekt.json','w'),ensure_ascii=False,indent=1); print(sat,T,len(v))
