from anim_lib import *
def plan(SEG,total):
    m=[(0,'city',None),(2,'gate',None),(3,'youngThrone','young'),(4,'nizam',None),(5,'throne','sacrifice'),(6,'door',None),(7,'crowd',None),(8,'dungeon','calm'),(9,'ney',None)]
    st=[0 if i==0 else SEG[i]['start']-0.15 for i,_,_ in m]+[total]
    return [dict(start=st[k],end=st[k+1],set=s,mode=mo) for k,(_,s,mo) in enumerate(m)]
NO_CAPTION={0,1}
def overlay(ctx,p,t,d):
    s=p['set']; mo=p.get('mode'); a=ease((t-0.3)/0.5)
    if s=='city':
        a*=1-ease((t-d+0.4)/0.4); text(ctx,"28 TEMMUZ 1808",W/2,470,62,PAL['cream'],serif=True,alpha=a,stroke=5)
        rgb(ctx,PAL['gold'],a); ctx.rectangle(W/2-130*a,500,260*a,4); ctx.fill(); text(ctx,"TOPKAPI SARAYI",W/2,560,36,PAL['gold'],alpha=a,track=6,stroke=3)
    if s=='gate': text(ctx,"ALEMDAR",W/2,220,64,PAL['cream'],serif=True,alpha=a,stroke=5,track=4); text(ctx,"MUSTAFA PAŞA",W/2,280,38,PAL['gold'],alpha=a,stroke=3,track=4)
    if s=='youngThrone': text(ctx,"III. SELİM",W/2,250,68,PAL['gold'],serif=True,alpha=a,stroke=5); text(ctx,"tahttan indirilmiş padişah",W/2,305,30,PAL['cream'],alpha=a,stroke=3)
    if s=='nizam': text(ctx,"NİZAM-I CEDİD",W/2,250,58,PAL['cream'],serif=True,alpha=a,stroke=5); text(ctx,"“yeni düzen” ordusu",W/2,305,30,PAL['gold'],alpha=a,stroke=3)
    if s=='throne': text(ctx,"IV. MUSTAFA",W/2,240,58,PAL['gold'],serif=True,alpha=a,stroke=5)
    if s=='door': text(ctx,"EMİR VERİLDİ",W/2,230,52,PAL['red'],serif=True,alpha=ease((t-d*0.6)/0.4),stroke=5,track=4)
    if s=='dungeon': text(ctx,"ŞEHZADE MAHMUD",W/2,250,50,PAL['cream'],serif=True,alpha=a,stroke=5); text(ctx,"sonra II. Mahmud",W/2,300,30,PAL['gold'],alpha=ease((t-1.2)/0.5),stroke=3)
    if s=='ney': text(ctx,"SUZİDİLARA",W/2,240,62,PAL['gold'],serif=True,alpha=a,stroke=5,track=4); text(ctx,"III. Selim'in makamı",W/2,295,30,PAL['cream'],alpha=a,stroke=3)
    if t<0.2 and p['start']>0: rgb(ctx,(0,0,0),1-ease(t/0.2)); ctx.paint()
    if t>d-0.12: rgb(ctx,(0,0,0),ease((t-(d-0.12))/0.12)); ctx.paint()
