from anim_lib import *
def plan(SEG,total):
    m=[(0,'city',None),(2,'youngThrone','young'),(3,'rain',None),(4,'map',None),(5,'kazan',None),(7,'yedikule',None),(8,'dungeon','calm'),(9,'dungeon','struggle'),(10,'youngThrone','final')]
    st=[0 if i==0 else SEG[i]['start']-0.15 for i,_,_ in m]+[total]
    P=[dict(start=st[k],end=st[k+1],set=s,mode=mo) for k,(_,s,mo) in enumerate(m)]
    P[4]['flip']=SEG[6]['start']-P[4]['start']-0.1
    return P
NO_CAPTION={0,1}
def overlay(ctx,p,t,d):
    s=p['set']; mo=p.get('mode'); a=ease((t-0.3)/0.5)
    if s=='city':
        a*=1-ease((t-d+0.4)/0.4); text(ctx,"20 MAYIS 1622",W/2,470,74,PAL['cream'],serif=True,alpha=a,stroke=5)
        rgb(ctx,PAL['gold'],a); ctx.rectangle(W/2-130*a,500,260*a,4); ctx.fill(); text(ctx,"İSTANBUL",W/2,560,38,PAL['gold'],alpha=a,track=8,stroke=3)
    if s=='youngThrone' and mo=='young': text(ctx,"II. OSMAN",W/2,250,68,PAL['gold'],serif=True,alpha=a,stroke=5); text(ctx,"“Genç Osman” · 17 yaşında",W/2,305,30,PAL['cream'],alpha=a,stroke=3)
    if s=='rain': text(ctx,"HOTİN SEFERİ",W/2,250,56,PAL['cream'],serif=True,alpha=a,stroke=5); text(ctx,"1621",W/2,305,32,PAL['gold'],alpha=a,track=6,stroke=3)
    if s=='map': text(ctx,"HAC YOLU",W/2,250,56,PAL['gold'],serif=True,alpha=a,stroke=5)
    if s=='kazan':
        f=ease((t-p['flip'])/0.4)
        text(ctx,"YENİÇERİLER",W/2,250,58,PAL['cream'],serif=True,alpha=a*(1-f),stroke=5)
        text(ctx,"KAZAN KALDIRDILAR",W/2,250,54,PAL['red'],serif=True,alpha=f,stroke=5); text(ctx,"isyanın işareti",W/2,302,30,PAL['cream'],alpha=f,stroke=3)
    if s=='yedikule': text(ctx,"YEDİKULE",W/2,230,66,PAL['cream'],serif=True,alpha=a,stroke=5,track=6)
    if s=='dungeon' and mo=='struggle': text(ctx,"rivayete göre…",W/2,250,36,PAL['cream'],bold=False,alpha=a*0.9,stroke=3)
    if s=='youngThrone' and mo=='final':
        text(ctx,"ÖLDÜRÜLEN",W/2,250,60,PAL['cream'],serif=True,alpha=ease((t-0.9)/0.5),stroke=5); text(ctx,"İLK PADİŞAH",W/2,320,60,PAL['red'],serif=True,alpha=ease((t-1.2)/0.5),stroke=5)
    if t<0.2 and p['start']>0: rgb(ctx,(0,0,0),1-ease(t/0.2)); ctx.paint()
    if t>d-0.12: rgb(ctx,(0,0,0),ease((t-(d-0.12))/0.12)); ctx.paint()
