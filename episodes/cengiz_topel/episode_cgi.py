from anim_lib import *
def plan(SEG,total):
    m=[(0,'air'),(1,'air'),(2,'eren'),(3,'form'),(4,'hit'),(5,'chute'),(6,'ground'),(7,'flag')]
    st=[0 if i==0 else SEG[i]['start']-0.15 for i,_ in m]+[total]
    P=[dict(start=st[k],end=st[k+1],set=s,mode=None) for k,(_,s) in enumerate(m)]
    P[1]['clip_off']=P[1]['start']-P[0]['start']; P[1]['mode']='who'; return P
NO_CAPTION=set()
def overlay(ctx,p,t,d):
    s=p['set']; a=ease((t-0.2)/0.5)
    if s=='air' and p.get('mode')!='who': text(ctx,"GÜNDEMDEKİ İSİM",W/2,250,46,PAL['gold'],serif=True,alpha=a,stroke=6,track=3)
    if p.get('mode')=='who': text(ctx,"CENGİZ TOPEL",W/2,250,68,PAL['cream'],serif=True,alpha=a,stroke=6,track=3); text(ctx,"kimdi?",W/2,305,34,PAL['gold'],alpha=a,stroke=4)
    if s=='eren': text(ctx,"8 AĞUSTOS 1964",W/2,250,62,PAL['cream'],serif=True,alpha=a,stroke=6); text(ctx,"ERENKÖY · KIBRIS",W/2,305,32,PAL['gold'],alpha=a,stroke=4,track=4)
    if s=='form': text(ctx,"F-100 SUPER SABRE",W/2,250,50,PAL['cream'],serif=True,alpha=a,stroke=6)
    if s=='hit': text(ctx,"VURULDU",W/2,250,60,PAL['cream'],serif=True,alpha=ease((t-1.6)/0.4),stroke=6,track=6)
    if s=='ground': text(ctx,"29 YAŞINDA",W/2,250,64,PAL['cream'],serif=True,alpha=ease((t-1.2)/0.5),stroke=6,track=4)
    if s=='flag':
        text(ctx,"ŞEHİT YÜZBAŞI",W/2,230,40,PAL['gold'],serif=True,alpha=a,stroke=5,track=4)
        text(ctx,"CENGİZ TOPEL",W/2,300,72,PAL['cream'],serif=True,alpha=a,stroke=6,track=2)
        text(ctx,"1934 – 1964",W/2,350,32,PAL['gold'],alpha=a,stroke=4,track=6)
        b=ease((t-1.0)/0.6); text(ctx,"Ruhu şad, mekânı cennet olsun",W/2,410,32,PAL['white'],bold=False,alpha=b,stroke=4)
    if p['start']==0 and t<0.4: rgb(ctx,(0,0,0),1-ease(t/0.4)); ctx.paint()
