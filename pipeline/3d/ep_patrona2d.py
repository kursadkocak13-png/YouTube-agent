import sys, json, math, random, cairo
sys.path.insert(0, __file__.rsplit('/',1)[0])
from anim_lib import *
SEG=json.load(open(sys.argv[1]))
def S(i): return SEG[i]['start']

def sc_city(ctx,t,d):          # 0-1: Istanbul dusk + title
    z=1+0.04*t/d; ctx.translate(W/2,H/2); ctx.scale(z,z); ctx.translate(-W/2,-H/2)
    vgrad(ctx,[(0,PAL['dusk1']),(0.55,PAL['dusk2']),(0.8,PAL['dusk3'])])
    glow(ctx,W*0.62,820,260,PAL['gold'],0.5); rgb(ctx,PAL['gold']); ctx.arc(W*0.62,820,70,0,2*math.pi); ctx.fill()
    for i in range(6): rgb(ctx,PAL['ink']); bird(ctx,(120+i*70+t*40)%(W+80)-40,300+math.sin(i*2)*60+i*12,1.2,t+i)
    skyline(ctx,960,C('3a2a55'),off=t*6,seed=3)
    mosque(ctx,250,1000,1.25,C('241a3d')); mosque(ctx,560,1010,0.9,C('241a3d'))
    vgrad_sea(ctx,t)
    a=ease((t-0.3)/0.6)*(1-ease((t-d+0.4)/0.4))
    text(ctx,"28 EYLÜL 1730",W/2,470,74,PAL['cream'],serif=True,alpha=a,stroke=4)
    rgb(ctx,PAL['gold'],a); ctx.rectangle(W/2-130*a,500,260*a,4); ctx.fill()
    text(ctx,"İSTANBUL",W/2,560,38,PAL['gold'],alpha=a*ease((t-1.2)/0.5),track=8)
def vgrad_sea(ctx,t):
    g=cairo.LinearGradient(0,1000,0,H); g.add_color_stop_rgb(0,*C('3b2c5a')); g.add_color_stop_rgb(1,*PAL['night'])
    ctx.set_source(g); ctx.rectangle(-100,1000,W+200,400); ctx.fill()
    ctx.set_line_width(3)
    for i in range(14):
        y=1020+i*18; rgb(ctx,PAL['dusk3'],0.25*(1-i/14)); x=(i*53+t*30)%W
        ctx.move_to(x-60,y); ctx.line_to(x+60,y); ctx.stroke(); ctx.move_to(x-60-W/2,y); ctx.line_to(x+60-W/2,y); ctx.stroke()

def bazaar_bg(ctx,t,closing):
    vgrad(ctx,[(0,C('e7c79a')),(1,C('c99a68'))])
    rgb(ctx,C('8a5a3c')); ctx.rectangle(-100,1040,W+200,300); ctx.fill()
    for k in range(4):
        x=-40+k*200; rgb(ctx,C('a8714c')); ctx.rectangle(x,520,180,520); ctx.fill()
        rgb(ctx,C('6e3f2a')); ctx.arc(x+90,620,90,math.pi,0); ctx.rectangle(x+0,620,180,420); ctx.fill()
        rgb(ctx,PAL['red'] if k%2 else PAL['teal']); ctx.move_to(x-10,560); ctx.line_to(x+190,560); ctx.line_to(x+170,500); ctx.line_to(x+10,500); ctx.fill()
        for j in range(5): rgb(ctx,PAL['cream'],0.8); ctx.rectangle(x+10+j*36,500,18,60); ctx.fill()
        rgb(ctx,PAL['gold']); 
        for j in range(3): ctx.arc(x+50+j*40,880,22,0,2*math.pi); ctx.fill()   # goods
        p=ease(closing(k))
        rgb(ctx,C('4a3326')); ctx.rectangle(x,620-90,180,90+420*p); ctx.fill()
        rgb(ctx,C('2e1f17')); ctx.set_line_width(3)
        for j in range(int(420*p/30)): ctx.move_to(x,560+j*30); ctx.line_to(x+180,560+j*30); ctx.stroke()
    rgb(ctx,C('6e3f2a')); ctx.rectangle(-100,440,W+200,70); ctx.fill()
    text(ctx,"BEYAZIT ÇARŞISI",W/2,488,34,PAL['cream'],serif=True,track=4)
def sc_bazaar(ctx,t,d):          # 2
    bazaar_bg(ctx,t,lambda k: (t-0.6-k*0.9)/0.8)
    x=lerp(-80,520,t/d)
    for i,(o,c,h) in enumerate(((-150,C('6b4b8a'),'bork'),(-260,PAL['blue'],'sarik'),(-370,C('7a4d2c'),'bork'))):
        person(ctx,x+o,1130,1.05,body=c,hat=h,hatc=C('d9d0c0'),phase=t*7+i,face=1)
    person(ctx,x,1150,1.2,body=PAL['red'],hat='sarik',hatc=PAL['cream'],sash=PAL['gold'],phase=t*7,arm=0.5+0.5*math.sin(t*3)**2,face=1)
    vignette(ctx,0.45)
def sc_name(ctx,t,d):            # 3
    vgrad(ctx,[(0,C('3a1420')),(1,C('120812'))])
    for i in range(12):
        a=i/12*2*math.pi+t*0.15; rgb(ctx,PAL['red'],0.12); ctx.move_to(W/2,780)
        ctx.line_to(W/2+math.cos(a)*1400,780+math.sin(a)*1400); ctx.line_to(W/2+math.cos(a+0.18)*1400,780+math.sin(a+0.18)*1400); ctx.fill()
    s=lerp(2.1,2.3,t/d); person(ctx,W/2-10,1280+40,s*1.25,body=PAL['red'],hat='sarik',hatc=PAL['cream'],sash=PAL['gold'],beard=True,arm=ease(t/0.6))
    a=ease((t-0.2)/0.4); text(ctx,"PATRONA HALİL",W/2,300,70,PAL['gold'],serif=True,alpha=a,stroke=5)
    text(ctx,"hamam tellağı",W/2,355,32,PAL['cream'],bold=False,alpha=a)
    vignette(ctx,0.5)
def sc_tulip(ctx,t,d):           # 4: palace party top / hungry people bottom
    split=ease((t-1.4)/0.7)
    ctx.save(); ctx.rectangle(0,0,W,H-lerp(0,560,split)); ctx.clip()
    vgrad(ctx,[(0,C('1d2752')),(1,C('39457a'))])
    rgb(ctx,C('e8dcc0')); ctx.rectangle(80,330,560,300); ctx.fill()
    for k in range(5): rgb(ctx,C('c9b48a')); ctx.arc(140+k*110,430,40,math.pi,0); ctx.rectangle(100+k*110,430,80,200); ctx.fill()
    rgb(ctx,C('8c2f39')); ctx.move_to(50,340); ctx.line_to(W/2,220); ctx.line_to(670,340); ctx.fill()
    for k in range(6): lantern(ctx,60+k*120,0,180+(k%2)*60,t,k)
    rnd=random.Random(4)
    for k in range(22): tulip(ctx,20+k*33,720+rnd.randint(0,40),rnd.randint(70,130),t,k,[PAL['red'],PAL['gold'],C('e86a92')][k%3])
    for k in range(3): person(ctx,200+k*160,700,0.75,body=[C('8b5fbf'),PAL['teal'],PAL['gold']][k],hat='kavuk' if k==1 else 'sarik',hatc=PAL['white'],arm=0.4+0.4*math.sin(t*4+k))
    ctx.restore()
    if split>0:
        y0=H-560*split; ctx.save(); ctx.rectangle(0,y0,W,H); ctx.clip()
        vgrad(ctx,[(0,C('2b2b33')),(1,C('101014'))],y0,H)
        for k in range(7): silhouette(ctx,60+k*100,y0+520,0.9,C('050507'),k+20,t*0.3)
        text(ctx,"PAHALILIK",W/2,y0+120,52,PAL['red'],serif=True,alpha=split,track=6)
        rgb(ctx,PAL['gold']); ctx.rectangle(0,y0-3,W,6); ctx.fill(); ctx.restore()
    vignette(ctx,0.4)
def sc_crowd(ctx,t,d):           # 5: crowd swells
    vgrad(ctx,[(0,PAL['night']),(1,C('3c1b2a'))])
    skyline(ctx,820,C('1a1430'),seed=5); mosque(ctx,W/2,840,1.0,C('120e24'))
    n=int(lerp(4,40,ease(t/d)))
    rnd=random.Random(9); pts=[(rnd.uniform(-20,W+20),rnd.uniform(0,1)) for _ in range(40)]
    pts=sorted(pts[:n],key=lambda p:p[1])
    for i,(x,r) in enumerate(pts):
        y=900+r*380; silhouette(ctx,x,y,0.55+r*0.6,C('07060c'),i,t,torch_=(i%3==0))
    k=int(lerp(7,5000,ease(t/d)**2)); text(ctx,f"{k:,}".replace(',','.')+" kişi",W/2,330,64,PAL['gold'],serif=True,stroke=5)
    text(ctx,"3 GÜN",W/2,390,32,PAL['cream'],track=6)
    vignette(ctx,0.5)
def gate(ctx,c):
    rgb(ctx,c); ctx.rectangle(80,300,560,760); ctx.fill()
    for x in (60,600): rgb(ctx,C('2a2140')); ctx.rectangle(x,240,60,820); ctx.fill(); ctx.move_to(x-10,240); ctx.line_to(x+30,170); ctx.line_to(x+70,240); ctx.fill()
    rgb(ctx,C('0b0914')); ctx.arc(W/2,700,150,math.pi,0); ctx.rectangle(W/2-150,700,300,360); ctx.fill()
    rgb(ctx,PAL['gold']); ctx.set_line_width(6); ctx.arc(W/2,700,170,math.pi,0); ctx.stroke()
def sc_gate(ctx,t,d):            # 6
    z=1+0.06*t/d; ctx.translate(W/2,H*0.55); ctx.scale(z,z); ctx.translate(-W/2,-H*0.55)
    vgrad(ctx,[(0,C('120b24')),(1,C('3c1520'))]); gate(ctx,C('3a3052'))
    text(ctx,"SARAY KAPISI",W/2,380,30,PAL['gold'],track=6)
    rnd=random.Random(2)
    for i in range(26):
        x=rnd.uniform(-20,W+20); r=rnd.uniform(0,1); silhouette(ctx,x,1080+r*230,0.6+r*0.5,C('07060c'),i,t*1.5,torch_=(i%2==0))
    a=ease((t-0.4)/0.4)
    rgb(ctx,C('000000'),0.55*a); rrect(ctx,70,150,580,150,20); ctx.fill()
    text(ctx,"“İBRAHİM PAŞA'YI",W/2,215,44,PAL['cream'],serif=True,alpha=a)
    text(ctx,"İSTİYORUZ!”",W/2,272,44,PAL['red'],serif=True,alpha=a)
    vignette(ctx,0.5)
def throne_room(ctx,t,light=1):
    vgrad(ctx,[(0,C('2b0f1a')),(1,C('120609'))])
    for k in range(4): rgb(ctx,C('3d1624')); ctx.arc(90+k*180,420,70,math.pi,0); ctx.rectangle(20+k*180,420,140,640); ctx.fill()
    glow(ctx,W/2,720,lerp(120,420,light),PAL['gold'],0.45*light)
    rgb(ctx,C('5a2433')); ctx.rectangle(-100,1060,W+200,300); ctx.fill()
    rgb(ctx,PAL['red']); ctx.move_to(W/2-170,1060); ctx.line_to(W/2+170,1060); ctx.line_to(W/2+300,H); ctx.line_to(W/2-300,H); ctx.fill()
def sc_sultan(ctx,t,d):          # 7: sultan sacrifices pasha
    throne_room(ctx,t); throne(ctx,W/2+80,1060,1.1)
    person(ctx,W/2+80,1030,1.4,body=PAL['gold'],hat='kavuk',sash=PAL['red'],beard=True,face=-1,arm=ease((t-0.8)/0.5)*0.8)
    fade=1-ease((t-1.2)/1.2)
    person(ctx,170,1120,1.25,body=PAL['teal'],hat='kavuk',hatc=PAL['white'],sash=PAL['gold'],beard=True,alpha=max(0.05,fade))
    text(ctx,"III. AHMED",W/2+80,300,46,PAL['gold'],serif=True,stroke=4)
    text(ctx,"Nevşehirli İbrahim Paşa",170,1180,24,PAL['cream'],alpha=max(0,fade))
    vignette(ctx,0.5)
def sc_abdicate(ctx,t,d):        # 8-9: sultan leaves the throne
    light=1-0.75*ease(t/d); throne_room(ctx,t,light); throne(ctx,W/2,1060,1.1)
    w=ease((t-0.8)/(d-1.0)); x=lerp(W/2,W+120,w)
    person(ctx,x,1030+w*40,1.4,body=PAL['gold'],hat='kavuk',sash=PAL['red'],beard=True,face=1,phase=(t*6 if w>0 else None))
    if t>d*0.55: text(ctx,"TAHT BOŞ",W/2,330,60,PAL['cream'],serif=True,alpha=ease((t-d*0.55)/0.5),stroke=4,track=6)
    vignette(ctx,0.6)
def sc_end_tulip(ctx,t,d):       # 10
    vgrad(ctx,[(0,C('2a2533')),(1,C('0e0c12'))])
    w=ease(t/d); rnd=random.Random(4)
    for k in range(18): tulip(ctx,30+k*38,1100+rnd.randint(0,50),rnd.randint(150,260),t*0.4,k,[PAL['red'],PAL['gold'],C('e86a92')][k%3],wilt=w)
    rnd=random.Random(7)
    for k in range(30):
        px=rnd.uniform(0,W)+math.sin(t*2+k)*30; py=(rnd.uniform(-400,900)+t*240*rnd.uniform(0.6,1.2))%1300
        ctx.save(); ctx.translate(px,py); ctx.rotate(t*2+k); rgb(ctx,[PAL['red'],C('e86a92')][k%2],0.85)
        ctx.scale(1,0.5); ctx.arc(0,0,12,0,2*math.pi); ctx.fill(); ctx.restore()
    text(ctx,"LALE DEVRİ",W/2,380,72,PAL['gold'],serif=True,stroke=5); text(ctx,"1718 - 1730",W/2,440,34,PAL['cream'],track=6)
    vignette(ctx,0.5)
def sc_final(ctx,t,d):           # 11: invited to palace, door closes
    vgrad(ctx,[(0,C('1a0b10')),(1,C('050204'))])
    rgb(ctx,C('ffd27a')); ctx.rectangle(160,330,400,730); ctx.fill(); glow(ctx,W/2,700,360,PAL['gold'],0.5)
    wlk=ease(t/(d*0.45)); person(ctx,lerp(200,W/2,wlk),1060,1.1,body=PAL['red'],hat='sarik',hatc=PAL['cream'],sash=PAL['gold'],beard=True,face=1,phase=(t*7 if wlk<1 else None))
    c=ease((t-d*0.62)/(d*0.2))
    rgb(ctx,C('3b1d14')); ctx.rectangle(160,330,200*c,730); ctx.fill(); ctx.rectangle(560-200*c,330,200*c,730); ctx.fill()
    rgb(ctx,C('1f0f0a')); ctx.set_line_width(4)
    for k in range(6): ctx.move_to(160,380+k*120); ctx.line_to(160+200*c,380+k*120); ctx.stroke(); ctx.move_to(560,380+k*120); ctx.line_to(560-200*c,380+k*120); ctx.stroke()
    rgb(ctx,C('2a1b33')); ctx.rectangle(80,250,80,810); ctx.rectangle(560,250,80,810); ctx.rectangle(80,250,560,80); ctx.fill()
    if c>=1:
        r=ease((t-d*0.83)/0.4); rgb(ctx,PAL['red'],0.35*r); ctx.paint()
    a=ease((t-d*0.85)/0.4); text(ctx,"25 KASIM 1730",W/2,200,56,PAL['cream'],serif=True,alpha=a,stroke=4)
    vignette(ctx,0.6)

SCENES=[(0,sc_city),(2,sc_bazaar),(3,sc_name),(4,sc_tulip),(5,sc_crowd),(6,sc_gate),(7,sc_sultan),(8,sc_abdicate),(10,sc_end_tulip),(11,sc_final)]

NO_CAPTION={0,1}   # title card already shows the date
