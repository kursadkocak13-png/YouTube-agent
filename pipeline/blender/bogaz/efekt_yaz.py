# efekt_yaz.py : plan.json + b.json -> efekt.json (hepsi gerçek kayıt: karda adım, buz, tipi, martı, kalabalık, gıcırtı)
import json
P=json.load(open('plan.json')); B=json.load(open('b.json')); HD=P['HD']; T=P['TOT']; S={k:HD+a for k,a,d in P['shots']}; D={k:d for k,a,d in P['shots']}; S['s0'],D['s0']=0,HD; r=lambda x:round(x,2)
sat=[.12]+[round(HD+l['start'],3) for l in B]; m=lambda k,f:S[k]+D[k]*f; v=[]
v+=[['buzkir',m('s0',.50)-.02,-13],['buzcatla',m('s0',.50)+.10,-10]]
v+=[['marti',S['s1']+.5,-27]]
for i,ph in enumerate((.15,.65)):   # tayfanın vuruşları: up() içindeki döngüyle aynı (1.45 vuruş/sn, f=.68)
    k=(.68-ph)/1.45
    while k<D['s3']-.1:
        if k>0: v.append(['buzkir',S['s3']+k,-19 if i else -17])
        k+=1/1.45
v+=[['kumas',m('s4',.12),-24]]
v+=[['buzcatla',m('s5',.12),-12],['marti',m('s5',.55),-22]]
v+=[['kumas',m('s6',.14),-24],['buzkir',m('s6',.68)-.02,-12],['buzcatla',m('s6',.68)+.10,-11]]
yatak=[['tipi',0,S['s4'],-33],['karadim2',0,m('s0',.50),-19],['karadim2',S['s1'],S['s2'],-31],['kalabalik',S['s1'],S['s3'],-34],['karadim2',S['s2'],S['s3'],-23],['gicirti',S['s3'],S['s4'],-27],['kalabalik',S['s4']-.05,S['s5']+.05,-25],['ates',S['s4'],S['s5'],-31],['tipi',S['s5'],T,-35]]
json.dump(dict(satir=sat,muzik=-11,yatak=[[x,r(max(0,b)),r(c),*q] for x,b,c,*q in yatak],vurus=[[x,r(max(0,b)),r(c)] for x,b,c in v]),open('/home/user/youtube-agent/episodes/128_bogaz_dondu/efekt.json','w'),ensure_ascii=False,indent=1); print(sat,T,len(v))
