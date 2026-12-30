# efekt_yaz.py : plan.json + b.json -> efekt.json (hepsi gerçek kayıt: saat tıkı, kalp, kumaş, sayfa, vapur, martı, kutu)
import json
P=json.load(open('plan.json')); B=json.load(open('b.json')); HD=P['HD']; T=P['TOT']; S={k:HD+a for k,a,d in P['shots']}; D={k:d for k,a,d in P['shots']}; S['s0'],D['s0']=0,HD; r=lambda x:round(x,2)
sat=[.12]+[round(HD+l['start'],3) for l in B]; m=lambda k,f:S[k]+D[k]*f; v=[]
v+=[['kumas',.10,-17],['kilic',.22,-21],['kumas',m('s0',.60),-15]]
v+=[['kumas',m('s1',.42),-22],['sayfa2',m('s1',.56)+.10,-15]]
v+=[['parilti3',S['s3']+.05,-23],['sayfa',S['s3']+.02,-20]]
v+=[['vapur',S['s4']+.05,-25],['marti',m('s4',.35),-24],['kumas',m('s4',.52),-22]]
v+=[['adim%d'%(k%4+1),S['s4']+.436*k,-20] for k in range(1,8) if .436*k<D['s4']*.5-.1]
v+=[['kase',m('s5',.50),-24],['parilti2',m('s5',.50)+.18,-22]]
v+=[['kumas',m('s6',.46),-22],['kilic',m('s6',.83),-20],['kumas',m('s6',.83),-17]]
yatak=[['saattik',0,S['s3'],-31],['kalp',.0,m('s0',.98),-24],['ates',S['s1'],S['s4'],-35],['deniz',S['s4']-.05,S['s5']+.05,-28],['saattik',S['s5'],T,-32],['kalp',m('s6',.62),T,-26]]
json.dump(dict(satir=sat,muzik=-11,yatak=[[x,r(max(0,b)),r(c),*q] for x,b,c,*q in yatak],vurus=[[x,r(max(0,b)),r(c)] for x,b,c in v]),open('/home/user/youtube-agent/episodes/129_paravan/efekt.json','w'),ensure_ascii=False,indent=1); print(sat,T,len(v))
