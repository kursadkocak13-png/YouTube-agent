# efekt_yaz.py : plan.json + b.json -> efekt.json (hepsi gerçek kayıt)
import json
P=json.load(open('plan.json')); B=json.load(open('b.json')); HD=P['HD']; T=P['TOT']; S={k:HD+a for k,a,d in P['shots']}; D={k:d for k,a,d in P['shots']}; S['s0'],D['s0']=0,HD; r=lambda x:round(x,2); X=json.load(open('vur.json'))
sat=[.12]+[round(HD+l['start'],3) for l in B]; m=lambda k,f:S[k]+D[k]*f; v=[]
v+=[['kumas',.08,-18],['tahtadus',.34,-11],['altin1',.40,-19],['kumas',.95,-20]]
t=S['s1']+.42
while t<m('s1',.46)-.1: v.append(['cekic',t,-19]); t+=.42
v+=[['kumas',m('s1',.46)+.1,-17],['parilti3',m('s1',.46)+.42,-22]]
v+=[['altin2',S['s2']+.35,-15],['altin1',S['s2']+1.5,-17]]
v+=[['kumas',m('s3',.42),-21],['altin3',m('s3',.47),-16]]
t=S['s4']+.05
while t<S['s5']-.4: v.append(['tel',t,-21]); t+=.62
v+=[['parilti2',m('s4',.55),-22]]
for q in X['vur']: v+=[['kumas',S['s5']+q-.16,-19],['demet',S['s5']+q,-13],['parilti2',S['s5']+q+.04,-21]]
v+=[['altin1',m('s6',.13),-20],['kumas',m('s6',.50),-20],['kumas',m('s6',.90),-17]]
yatak=[['kalp',.4,m('s0',.98),-25],['ates',0,T,-34]]
json.dump(dict(satir=sat,muzik=-11,yatak=[[x,r(max(0,b)),r(c),*q] for x,b,c,*q in yatak],vurus=[[x,r(max(0,b)),r(c)] for x,b,c in v]),open('/home/user/youtube-agent/episodes/130_kuyumcu_ciragi/efekt.json','w'),ensure_ascii=False,indent=1); print(sat,T,len(v))
