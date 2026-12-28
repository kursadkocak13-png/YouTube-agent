# efekt_yaz.py : plan.json + b.json -> efekt.json (gerçek kayıtlar; adımlar koşu döngüsünün yere basış anında)
import json,math
P=json.load(open('plan.json')); B=json.load(open('b.json')); HD=P['HD']; T=P['TOT']; S={k:HD+a for k,a,d in P['shots']}; D={k:d for k,a,d in P['shots']}; S['s0'],D['s0']=0,HD; r=lambda x:round(x,2)
sat=[.12]+[round(HD+l['start'],3) for l in B]; v=[]
def adim(s,a,b,sp,ph,db):   # w+0 ve w+.5 tam sayı olunca ayak basar
    k=math.ceil((a*sp+ph)*2)
    while (t:=(k/2-ph)/sp)<b: v.append([f'adim{k%4+1}',S[s]+t,db+(k%3-1)*1.2]); k+=1
adim('s0',.05,D['s0'],1.75,.1,-17); adim('s0',.05,D['s0'],1.65,.45,-24); adim('s1',0,D['s1'],1.75,.3,-18); adim('s1',0,D['s1'],1.65,.7,-23); adim('s3',D['s3']*.74,D['s3'],2.0,.2,-14); adim('s4',0,D['s4']*.9,1.75,.1,-18); adim('s4',0,D['s4'],1.65,.5,-16)
a,b=S['s2']+D['s2']*.487,S['s2']+D['s2']*.682; c=S['s3']+D['s3']*.46; g=S['s6']+D['s6']*.42
v+=[['kumas',.02,-20],['cin',a+.1,-20],['cin',b+.1,-19],['muhur1',b+.05,-18],['kumas',c,-19],['kase',c+.60,-12],['parilti2',S['s5']+.15,-22],['cin',S['s6']+.35,-22],['cin',g+.2,-20],['muhur1',g+.2,-21]]
yatak=[['kuslar',0,S['s2'],-41],['ates',S['s2']-.1,S['s4'],-43],['deniz',S['s4']-.15,S['s5']+.2,-33],['deniz',S['s5'],S['s6']+.1,-38,4.0],['ates',S['s6']-.1,T,-43,3.0]]
json.dump(dict(satir=sat,muzik=-11,yatak=[[a,r(max(0,b)),r(c),*x] for a,b,c,*x in yatak],vurus=[[a,r(max(0,b)),r(c)] for a,b,c in v]),open('/home/user/youtube-agent/episodes/125_sadrazam_yarisi/efekt.json','w'),ensure_ascii=False,indent=1); print(sat,T,len(v))
