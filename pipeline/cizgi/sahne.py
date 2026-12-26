# sahne.py — 121 "Timur'un fili" çizgi filmi: arka planlar + 9 sahne. python3 sahne.py <iş klasörü> [s0 s1 ...] | kare <s> <u> <png>
import sys, os, json, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cizgi import *
FPS = 30; GEN = sys.argv[2:3] == ['yatay']      # GEN: 1920x1080 film (arka planlar iki yana uzar, kamera plan plan ayarlı)
KADRAJ = [1, 0]      # yatayda: (yakınlık, dikey kayma)
def kam(c, x=540, y=960, z=1, r=0): g, dy = KADRAJ if GEN else (1, 0); c.translate(960 if GEN else 540, 540 if GEN else 960); c.rotate(r); c.scale(z * g, z * g); c.translate(-x, -y - dy)
def sar(a, m, k): return (a % (m + 1100) - k - 550) if GEN else a % m - k      # yatayda daha geniş dolaşım
def cok(L, *E): return tuple(L) + (E if GEN else ())
def grad(c, a, b, y0=0, y1=1920, m=None):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *col(a)); g.add_color_stop_rgb(1, *col(b)); m and g.add_color_stop_rgb(.55, *col(m)); c.set_source(g); c.paint()
def bulut(c, x, y, s, a=1): [disc(c, x + dx * s, y + dy * s, r * s, '#fff8e6', a) for dx, dy, r in ((-70, 8, 42), (-20, -16, 58), (44, -4, 50), (96, 14, 34))]; c.rectangle(x - 104 * s, y + 8 * s, 230 * s, 40 * s); c.set_source_rgba(1, .973, .9, a); c.fill()
def gok(c, t, x=0, gun=1):
    grad(c, '#58b7c4', '#fbe9b8', 0, 1300, '#a9dcd0')
    if gun: disc(c, 850 - x * .02, 330, 150, '#fff3c4', .35); disc(c, 850 - x * .02, 330, 96, '#ffe08a')
    for i, (a, y, s) in enumerate(cok(((60, 290, 1.2), (420, 560, .9), (1180, 190, 1.1), (1500, 430, 1)), (1950, 600, 1.1), (2400, 520, .9))): bulut(c, sar(a - x * .06 + t * 9, 1700, 250), y, s, .95)
def daglar(c, x=0, y=0):
    r = [(-1300, 1400), (-1300, 700), (-1020, 830), (-760, 640), (-560, 760)] * GEN + [(-400, 900), (-120, 700), (60, 780), (260, 590), (470, 740), (640, 640), (880, 800), (1090, 650), (1330, 780), (1560, 620), (1800, 760), (2100, 660), (2500, 850), (2500, 1400)] + [(-400, 1400)] * (not GEN)
    poly(c, [(a - x * .12, b + y) for a, b in r]); c.set_source_rgb(*col('#7fa9b8')); c.fill()
    for a, b in cok(((260, 590), (1090, 650), (1560, 620)), (-760, 640)): poly(c, [(a - x * .12, b + y), (a - 62 - x * .12, b + 54 + y), (a - 26 - x * .12, b + 44 + y), (a - x * .12, b + 66 + y), (a + 26 - x * .12, b + 42 + y), (a + 66 - x * .12, b + 54 + y)]); c.set_source_rgb(*col('#f7f3e6')); c.fill()
def tepe(c, x, y0, a, f, fill, k=.35, dx=0): P = [(i * 60 - 60, y0 + a * sin((i * 60 + x * k + dx) * f) + a * .5 * sin((i * 60 + x * k + dx) * f * 2.3)) for i in (range(-20, 40) if GEN else range(-2, 24))]; flat(c, P + ([(2400, 2100), (-1400, 2100)] if GEN else [(1500, 2100), (-300, 2100)]), fill, path=poly)
def kavak(c, x, y, s, e=0): limb(c, [(x, y), (x, y - 70 * s)], [9 * s, 7 * s], '#7a5233', lw=4, shade=0); shape(c, [(x - 40 * s, y - 60 * s), (x - 50 * s, y - 170 * s), (x - 26 * s + e, y - 300 * s), (x + 2 * e, y - 385 * s), (x + 28 * s + e, y - 290 * s), (x + 50 * s, y - 165 * s), (x + 36 * s, y - 58 * s)], '#4f8a4a', lw=5, line='#2d5a34', sd=(-14 * s, -10 * s))
def agac(c, x, y, s): limb(c, [(x, y), (x + 4, y - 120 * s)], [17 * s, 12 * s], '#7a5233', lw=5, shade=.1); shape(c, [(x - 110 * s, y - 130 * s), (x - 118 * s, y - 220 * s), (x - 60 * s, y - 290 * s), (x + 20 * s, y - 310 * s), (x + 96 * s, y - 262 * s), (x + 122 * s, y - 180 * s), (x + 80 * s, y - 112 * s), (x, y - 100 * s)], '#6ba04c', lw=6, line='#35602f', sd=(-26 * s, -20 * s)); [disc(c, x + a * s, y + b * s, 11 * s, '#e2553d') for a, b in ((-60, -180), (0, -250), (60, -200), (20, -150), (-20, -210))]
def ev(c, x, y, s, dam=1, renk='#e7c595', kapi=1, ot=0):
    """kerpiç ev; ot=1: saman damlı (dam=0: damı yok)"""
    q = lambda P: [(x + a * s, y + b * s) for a, b in P]; ln = '#6b4326'
    shape(c, q([(-150, 0), (-146, -210), (146, -210), (150, 0)]), renk, lw=6, line=ln, path=poly, sd=(-34 * s, -10))
    if ot:
        if dam: samandam(c, x, y - 200 * s, s)
    elif dam: shape(c, q([(-172, -206), (-172, -236), (172, -236), (172, -206)]), '#b98a58', lw=6, line=ln, path=poly, shade=.1); [ell(c, x + k * s, y - 196 * s, 9 * s, 9 * s, '#8a5c34', lw=4, line=ln, shade=0) for k in range(-130, 140, 52)]
    if kapi: shape(c, q([(-24, 0), (-24, -104), (4, -128), (34, -104), (34, 0)]), '#7a4a2a', lw=5, line=ln, shade=.12); disc(c, x + 22 * s, y - 52 * s, 5 * s, '#e9c46a')
    for k in (-92, 90): shape(c, q([(k - 24, -104), (k - 24, -156), (k + 24, -156), (k + 24, -104)]), '#4a3a44', lw=5, line=ln, path=poly, shade=0); c.set_source_rgb(*col('#c99a5e')); [(c.rectangle(x + (k + j) * s - 2, y - 156 * s, 5, 52 * s), c.fill()) for j in (-9, 8)]
def samandam(c, x, y, s, r=0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); shape(c, [(-184, 14), (-120, -90), (-40, -132), (40, -132), (120, -90), (184, 14), (120, 22), (60, 12), (0, 24), (-60, 12), (-120, 24)], '#e8bd4f', lw=6, line='#7d5a1f', sd=(-20, -20)); [curve(c, [(k, -108 + abs(k) * .35), (k * 1.25, 4)], 4, '#a97b28') for k in (-110, -70, -30, 12, 52, 96)]; c.restore()
def cit(c, y, x0=0, x1=1080, s=1, x=0): x0 -= 800 * GEN * (x0 <= 0); x1 += 800 * GEN * (x1 >= 1080); [shape(c, [(a - 13 * s, y), (a - 12 * s, y - 100 * s), (a, y - 122 * s), (a + 12 * s, y - 100 * s), (a + 13 * s, y)], '#b07c48', lw=5, line='#5d3a1e', path=poly, shade=.1, sd=(-6, 0)) for a in np.arange(x0 - (x % (74 * s)), x1 + 80, 74 * s)]; [shape(c, [(x0 - 90, y - k * s), (x1 + 90, y - k * s + 4), (x1 + 90, y - k * s + 20 * s), (x0 - 90, y - k * s + 18 * s)], '#c08c54', lw=5, line='#5d3a1e', path=poly, shade=0) for k in (86, 42)]
def yol(c, y=1250, x=0):
    A, B, n = (-1200, 2300, 40) if GEN else (-200, 1300, 18)
    flat(c, [(A, y), (B, y), (B, 2400), (A, 2400)], '#e3c186', path=poly); flat(c, [(A, y + 6 * sin(i * 1.7)) if i < 0 else (i * 90 + A, y + 9 * sin(i * 1.7 + (x // 90) * 1.7)) for i in range(n)] + [(B + 100, y - 40), (A, y - 40)], '#8bb257', path=poly)
    r = np.random.default_rng(3); M = 1500 + 1100 * GEN
    for i in range(26 + 20 * GEN): a, b = r.uniform(0, M), r.uniform(y + 60, 1900); disc(c, sar(a - x, 1500, 150), b, r.uniform(6, 15), '#c79f63', 1, r.uniform(3, 7))
    for i in range(14 + 10 * GEN): a = sar(i * 137 - x, 1500, 150); b = y + 8 + 20 * (i % 3); [curve(c, [(a + k * 7, b), (a + k * 13, b - 26 - 7 * (i % 2))], 5, '#4f7a35') for k in (-1, 0, 1)]
def cadir(c, x, y, s, t=0, kapi=1):
    """Timur'un otağı: açık renk keçe, kırmızı kuşak, üç halka damgası"""
    c.save(); c.translate(x, y); c.scale(s, s); ln = '#4a2a24'
    curve(c, [(0, -560), (0, -720)], 11, '#6b4326'); w = 10 * sin(t * 5); shape(c, [(4, -716), (70, -706 + w), (150, -716 - w), (142, -676 - w), (150, -634 - w), (70, -628 + w), (4, -636)], '#b3262f', lw=6, line=ln); [ell(c, 62 + a, -670 + b + w * .4, 10, 10, None, lw=5, line='#ffe08a') for a, b in ((0, -14), (-13, 9), (13, 9))]
    shape(c, [(-420, 0), (-410, -270), (-330, -400), (-170, -510), (0, -560), (170, -510), (330, -400), (410, -270), (420, 0)], '#f3e6c8', lw=9, line=ln, sd=(-60, -40)); shape(c, [(-414, -262), (0, -300), (414, -262), (418, -190), (0, -226), (-418, -190)], '#b3262f', lw=7, line=ln)
    for k in range(-340, 341, 113): [ell(c, k + a, -238 - 26 * (1 - abs(k) / 400) + b, 10, 10, None, lw=5, line='#ffe08a') for a, b in ((0, -13), (-13, 9), (13, 9))]
    [curve(c, [(0, -552), (k * .55, -430), (k, -284)], 5, '#b99a6a') for k in (-300, -150, 0, 150, 300)]
    if kapi: shape(c, [(-96, 0), (-100, -180), (0, -250), (100, -180), (96, 0)], '#3a1a22', lw=8, line=ln, shade=0); shape(c, [(-104, -190), (0, -262), (-20, -170), (-70, -90), (-120, -20)], '#8d1f2d', lw=7, line=ln)
    c.restore()
def otag(c, t, kara=0):
    """otağın içi"""
    grad(c, '#5b1626', '#8f2a2e', 0, 1250)
    for i in (range(-9, 19) if GEN else range(-1, 10)): x = i * 130 + 10; flat(c, [(x, -10), (x + 64, -10), (x + 64, 1260), (x, 1260)], '#a8363a' if i % 2 else '#74202c', .75, path=poly)
    for j in range(4):
        for i in (range(-9, 18) if GEN else range(-1, 9)): [ell(c, i * 130 + 105 + a, 250 + j * 250 + 60 * (i % 2) + b, 11, 11, None, lw=4.5, line='#d9a441', j=.4) for a, b in ((0, -14), (-14, 10), (14, 10))]
    if GEN: c.save(); perde = 330
    else: perde = 0
    for sx in (-1, 1): c.save(); c.translate(sx * perde, 0); shape(c, [(540 + sx * (640 + 700 * GEN), -30), (540 + sx * 210, -30), (540 + sx * 330, 130), (540 + sx * 440, 420), (540 + sx * 470, 800), (540 + sx * (640 + 700 * GEN), 860)], '#d8a13a', lw=8, line='#5a3216', sd=(-20, -30)); shape(c, [(540 + sx * 640, 700), (540 + sx * 452, 690), (540 + sx * 458, 760), (540 + sx * 640, 775)], '#8d1f2d', lw=7); c.restore()
    if GEN: c.restore()
    flat(c, [(-60 - 1100 * GEN, 1210), (1140 + 1100 * GEN, 1210), (1140 + 1100 * GEN, 2000), (-60 - 1100 * GEN, 2000)], '#33507c', path=poly); flat(c, [(150, 1210), (930, 1210), (1260, 2000), (-180, 2000)], '#a32b33', path=poly)
    for k in range(6): y = 1250 + 24 * k * (k + 4) * .55; h = 5 + 2.4 * k; flat(c, [(540 - (390 + (y - 1210) * .42) * .93, y), (540 + (390 + (y - 1210) * .42) * .93, y), (540 + (390 + (y - 1210) * .42) * .94, y + h), (540 - (390 + (y - 1210) * .42) * .94, y + h)], '#e0a93a', path=poly)
    for sx in (-1, 1):
        x = 540 + sx * (440 + 230 * GEN); limb(c, [(x, 1290), (x, 1010)], [9, 9], '#7a4a2a', lw=6); shape(c, [(x - 58, 1010), (x + 58, 1010), (x + 34, 1066), (x - 34, 1066)], '#d8a13a', lw=7)
        for k in range(3): f = sin(t * 11 + k * 2 + sx); flat(c, [(x - 34 + 12 * k, 1008), (x - 36 + 14 * k, 962 - 10 * f), (x - 6 + 6 * k + 8 * f, 890 + 26 * k - 16 * f), (x + 20 + 6 * k, 960 + 8 * f), (x + 34, 1008)], ('#e8552b', '#f59b2e', '#ffe08a')[k])
        disc(c, x, 950, 190, '#ffb347', .12 + .02 * sin(t * 13))
def taht(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(-300, 130), (-290, 30), (290, 30), (300, 130)], '#b98232', path=poly, sd=(-30, -10)); shape(c, [(-190, 30), (-196, -200), (-204, -480), (-150, -640), (0, -700), (150, -640), (204, -480), (196, -200), (190, 30), (60, 34), (-60, 34)], '#d8a13a', sd=(-30, -30)); shape(c, [(-150, 10), (-155, -200), (-160, -470), (-110, -590), (0, -636), (110, -590), (160, -470), (155, -200), (150, 10), (50, 14), (-50, 14)], '#33507c', lw=6); [(ell(c, sx * 204, -500, 28, 28, '#b3262f'), limb(c, [(sx * 214, -20), (sx * 214, -230)], [22, 22], '#d8a13a'), limb(c, [(sx * 170, -230), (sx * 246, -230)], [26, 28], '#b3262f', acik=False)) for sx in (-1, 1)]; c.restore()
def mizrakci(c, x, y, s, t, flip=1): D = dict(TIMUR, robe='#46566b', ic='#8d1f2d', w=1.05, beard=None, biyik='ince', burma=0, kurk=None, bw=9); human(c, x, y, s, D, dict(turn=.4, look=(.6, .2), brow=-.3, lid=.35, t=t, bob=2 * sin(t * 3 + x), el=(None, (118, -330, 'yumruk', 0)), smile=-.3), flip); xx = x + flip * 122 * s; limb(c, [(xx, y), (xx, y - 820 * s)], [7 * s + 2, 7 * s + 2], '#7a4a2a', lw=6, acik=False); shape(c, [(xx - 20 * s, y - 815 * s), (xx, y - 910 * s), (xx + 20 * s, y - 815 * s)], '#cfd6dc', lw=6, path=poly); ell(c, xx, y - 335 * s, 26 * s, 24 * s, D['skin'], lw=6)
def kalp(c, x, y, s, fill='#e8434f', a=0): c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); shape(c, [(0, 40), (-44, 0), (-46, -30), (-24, -44), (0, -24), (24, -44), (46, -30), (44, 0)], fill, lw=6, sd=(-8, -8)); c.restore()
goz = lambda t, k=0: (t + k) % 2.7 < .12            # göz kırpma
def govde(t, m): return -.012 * m + .006 * sin(t * 3.2)
# ================================================================= SAHNELER  f(c, t, d, m, W_) : m = o anki ağız açıklığı
def s0(c, t, d, m):
    z = lerp(2.05, 1.0, ease((t - .25) / 1.15)) + .03 * t / d; y = lerp(560, 960, ease((t - .25) / 1.15)); x = lerp(690, 540, ease((t - .25) / 1.15)); sars = 9 * max(0, 1 - t * 2.6); kam(c, x + sars * sin(t * 70), y + sars * cos(t * 61), z)
    otag(c, t); mizrakci(c, 120, 1190, .82, t); taht(c, 700, 1120, 1.12); e = .03 * ease(t / 2)
    human(c, 700, 1150, 1.16, TIMUR, dict(oturur=1, t=t, turn=lerp(0, -.6, ease((t - .5) / .6)), look=(-.55 * ease((t - .4) / .4), .75 * ease((t - .4) / .4)), brow=-1, lid=.34, blink=goz(t, .9), smile=-.8, egil=-e, bas=(-10 * ease(t), 6, -.05 * ease((t - .4) / .6)), el=((-196, -226 - 22 * abs(sin(t * 7)) * (t < 1.2), 'yumruk', 0), (196, -226, 'yumruk', 0))))
    don = ease((t - 1.75) / .22) - ease((t - 2.95) / .22); tit = 3 * sin(t * 46) * (t > 1.2)
    human(c, 292 + tit, 1640, 1.02, HOCA, dict(turn=lerp(.75, -1, don), look=(lerp(.5, -.8, don), lerp(-.8, .1, don)), brow=.9, wide=1.2, lid=0, blink=goz(t, 1.6), smile=-.7, m=.22 * don, mw=0, ter=t * 1.3, yay=.05 * abs(sin(t * 6)) * (t > 3), el=((-60, -250, 'yumruk', 0), (62, -250, 'yumruk', 0))))
    g = cairo.RadialGradient(292, 1200, 260, 470, 900, 1150); g.add_color_stop_rgba(0, .08, 0, .1, 0); g.add_color_stop_rgba(1, .08, 0, .1, .5); c.set_source(g); c.paint()
def koyde(c, t, x): gok(c, t, x); daglar(c, x); tepe(c, x, 1010, 46, .0042, '#a9c36a', .3); [kavak(c, sar(a - x * .45, 1700, 250), 1110, .8, 6 * sin(t * 1.6 + a)) for a in cok((80, 170, 820, 1300), 1900, 2440)]; tepe(c, x, 1120, 30, .005, '#8bb257', .5, 300); [ev(c, sar(a - x * .62, 2100, 350), 1215, .92, renk=r) for a, r in cok(((180, '#e7c595'), (760, '#f0d7ae'), (1420, '#dfb583')), (2050, '#e7c595'), (2700, '#f0d7ae'))]; yol(c, 1230, x)
def s1(c, t, d, m):
    x = t * 330; kam(c, 540 - 26 * cos(t), 1015, 1.03 + .04 * t / d); koyde(c, t, x); f = t * 9.5
    for i, (k, xx, yy, s) in enumerate(((3, 60, 1290, .78), (4, 260, 1285, .8), (2, 440, 1290, .78), (1, -20, 1400, .92), (0, 200, 1405, .92), (4, 410, 1400, .9))):
        D = dict(KOY[k]); 
        if i == 0: D['robe'] = '#7b6f9c'
        if i == 5: D.update(robe='#d08a3a', hatc='#7b3f8c')
        u = f + i * 1.3; kal = abs(sin(u * .5)); human(c, xx + 6 * sin(t + i), yy, s, D, dict(yuru=u, turn=.75, look=(.7, 0), brow=-.4, smile=1, m=.55 * (sin(u) > .2), mw=.8, blink=goz(t, i), el=(None, (132, -430 - 60 * kal, 'yumruk', 0))))
    human(c, 780, 1410, .98, HOCA, dict(yuru=f, turn=.8, look=(.6, -.1), brow=.3, smile=1, egil=-.03, blink=goz(t), bas=(0, 0, .04 * sin(f)), el=((-128 + 24 * sin(f), -250, 'yumruk', 0), (150, -440 - 20 * abs(sin(f)), 'isaret', .15)))); [toz(c, 120 + i * 170, 1420, (t * 1.7 + i * .37) % 1, .5, 3, i) for i in range(5)]
def s2(c, t, d, m):
    a = d * .46; kam(c, lerp(430, 600, ease((t - a + .5) / .7)), 1055 - 20 * ease((t - a) / 1), lerp(1.12, 1.0, ease((t - a + .5) / .7))); gok(c, t); daglar(c); tepe(c, 0, 1010, 46, .0042, '#a9c36a'); [kavak(c, x, 1110, .8, 6 * sin(t * 1.6 + x)) for x in (40, 120, 620)]; tepe(c, 0, 1120, 30, .005, '#8bb257'); ev(c, 330, 1200, .7, renk='#f0d7ae'); yol(c, 1230)
    L = (t > a) * ease((t - a - .35) / .5); yen = ease((t - a - 1.25) / .35); ev(c, 900, 1330, 1.15, dam=0, ot=1, renk='#e7c595')
    if L < .02: samandam(c, 900, 1330 - 230, 1.15)
    else:
        u = ease((t - a - .7) / .25); c.save(); c.rectangle(500, 300, 900, 796); c.clip(); human(c, 900, 1420 - 70 * u, .82, KOY[1], dict(turn=lerp(0, -.8, u), look=(-.7, -.6), wide=1.4, brow=1, lid=0, m=.8 * u, mw=.1, el=((-120, -560 * 1, 'acik', -.3), (120, -560, 'acik', .3)))); c.restore()
    if t < a:      # lahanaları süpürür
        k = (t % .62) / .62; n = int(t / .62); [shape(c, [(560 + i * 74 + 34 * cos(q), 1392 - 26 + 30 * sin(q)) for q in np.arange(0, 6.2, .7)], '#7fb04a', lw=6, line='#35602f') or curve(c, [(545 + i * 74, 1380), (560 + i * 74, 1350), (578 + i * 74, 1378)], 4, '#c9e08a') for i in range(4) if i > n or (i == n and k < .45)]
        g = ease(k / .45) - ease((k - .45) / .4); H_ = [(96, 40), (lerp(120, 170, g), lerp(120, 170, g)), (lerp(90, 165, g), lerp(170, 300, g)), (lerp(58, 150 + n * 40, g), lerp(110, 372, g))]; mm = .9 * (k > .55); bs = 0
        if k >= .45 and n < 4: hx, hy = 330 + 250 * .92 + H_[3][0] * .92, 1400 - 430 * .92 + H_[3][1] * .92; ell(c, hx, hy, 32, 30, '#7fb04a', lw=6, line='#35602f')
    else:
        g = L; H_ = [(96, 30), (lerp(150, 190, g), lerp(110, -70, g)), (lerp(150, 290, g), lerp(210, -150 - 60 * g, g)), (lerp(170, 345, g), lerp(270, -110 - 70 * g, g))]; H_ = [(lerp(p[0], q[0], yen), lerp(p[1], q[1], yen)) for p, q in zip(H_, [(96, 40), (150, 90), (130, 150), (70, 110)])]; mm = max(L * .3, abs(sin(t * 15)) * yen); bs = -14 * L * (1 - yen)
    fil(c, 330, 1400, .92, dict(t=t, hortum=H_, kulak=.16 * sin(t * 6), m=mm, sis=ease(t / d) * 1.1, bob=5 * sin(t * 8), lid=.25 if t < a + 1.2 else .55, look=(.7, .5 if t < a else -.4 + yen), basy=bs, brow=.6, blink=goz(t)))
    if t > a and L >= .02 and yen < 1: hx, hy = 330 + 250 * .92 + H_[3][0] * .92, 1400 - 430 * .92 + H_[3][1] * .92; samandam(c, lerp(900, hx + 30, L), lerp(1100, hy - 6, L) + 60 * yen, 1.15 * (1 - .75 * yen), -.25 * L)
    if yen > 0: [curve(c, [(600 + 46 * i + 26 * sin(t * 9 + i), 1080 + 190 * ((t * 1.3 + i * .23) % 1)), (616 + 46 * i + 26 * sin(t * 9 + i), 1092 + 190 * ((t * 1.3 + i * .23) % 1))], 7, '#e8bd4f') for i in range(5)]
def s3(c, t, d, m):
    kam(c, 540, 960, 1 + .05 * ease(t / d)); c.save(); c.translate(540, 960); c.scale(1.35, 1.35); c.translate(-560, -1010); koyde(c, t, 420); c.restore(); q = abs(sin(t * 6.5))
    human(c, 120, 1690, 1.32, KOY[3], dict(turn=.7, look=(.6, .2), smile=1, brow=.3, bas=(0, 8 * q, 0), blink=goz(t, .5))); human(c, 1040, 1690, 1.32, KOY[4], dict(turn=-.7, look=(-.7, .1), smile=1, brow=.2, bas=(0, 9 * abs(sin(t * 6.5 + 1)), 0), blink=goz(t, 1.4), el=((-150, -470 - 30 * q, 'yumruk', 0), None)))
    human(c, 930, 1790, 1.25, KOY[2], dict(turn=-.6, look=(-.6, 0), smile=1, brow=.5, bas=(0, 7 * abs(sin(t * 6.5 + 2)), 0), blink=goz(t, 2.1), el=((-100, -390, 'yumruk', 0), (100, -390, 'yumruk', 0))))
    don = ease((t - d * .55) / .3); human(c, 660, 1800, 1.42, HOCA, dict(turn=lerp(-.7, .5, don), look=(lerp(-.7, .6, don), 0), brow=lerp(.7, .2, don), tek=0, smile=lerp(-.1, 1, ease((t - d * .7) / .3)), blink=goz(t, .3), egil=.02 * sin(t * 2), bas=(0, -6 * ease((t - d * .7) / .2), 0)))
    human(c, 215, 1840, 1.4, KOY[0], dict(turn=.8, look=(.7, 0), m=m, mw=.7, brow=.5 + .4 * m, egil=.05 + .02 * m, blink=goz(t, .8), bas=(4 * m, -5 * m, .03 * sin(t * 9) * m), elonde=1, el=((-120, -290 - 50 * m, 'acik', -.2), (206, -318 + 10 * sin(t * 13) * (t < .7), 'acik', .9))))
def s4(c, t, d, m):
    x = t * 300; kam(c, 540, 1010, 1.02); gok(c, t, x); daglar(c, x); tepe(c, x, 1010, 46, .0042, '#c3bd72', .3); tepe(c, x, 1120, 30, .005, '#a8ab5c', .5, 300)
    yol(c, 1230, x); cx = 1560 - 1.0 * x * (900 / (300 * d)) ; cadir(c, max(cx, 850), 1300, 1.22, t); f = t * 8.5; T = [d * k for k in (.2, .36, .52, .68)]
    for i, (k, xx) in enumerate(((3, 40), (2, 180), (4, 320), (0, 450))):
        u = t - T[i]; y = 1395 + 14 * (i % 2)
        if u < 0: human(c, xx, y, .86, KOY[k], dict(yuru=f + i, turn=.75, look=(.7, -.2), brow=lerp(.2, 1, cl(1 + u * 1.2)), wide=.8 * (u > -.5), smile=-.4 if u > -.7 else .5, ter=t + i * .3 if u > -.8 else 0, blink=goz(t, i)))
        elif u < .26: z = sin(pi * u / .26); human(c, xx, y - 60 * z, .86, KOY[k], dict(turn=.3, look=(.6, -.4), wide=1.6, lid=0, brow=1.2, m=.8, mw=.1, yay=-.12 * z, el=((-140, -540, 'acik', -.4), (140, -540, 'acik', .4))))
        elif u < 1.0: v = u - .26; human(c, xx - 1500 * v * v - 420 * v, y, .86, KOY[k], dict(yuru=t * 34, turn=.9, look=(.8, 0), wide=1.2, lid=0, brow=1, m=.7, mw=.3, egil=.16, el=((-150, -470, 'acik', -.6), (160, -450, 'acik', .7))), -1)
        if u > .26: toz(c, xx + 20, y, (u - .26) / .7, 1.0, 7, i)
    human(c, 640, 1420, .98, HOCA, dict(yuru=f, turn=.8, look=(.6, -.1), brow=.2, smile=1, egil=-.03, blink=goz(t), el=((-130 + 24 * sin(f), -250, 'yumruk', 0), (146, -430 - 18 * abs(sin(f)), 'isaret', .15))))
def s5(c, t, d, m):
    k = 1 + .10 * ease(t / d); kam(c, 540, lerp(960, 900, ease(t / d)), k); c.save(); c.translate(540, 700); c.scale(1.5, 1.5); c.translate(-540, -640); otag(c, t); c.restore(); taht(c, 540, 1800, 1.95)
    vur = max(0, 1 - abs(t - .28) * 7); el = 1 if t < d * .42 else 0; human(c, 540, 1840, 1.98, TIMUR, dict(oturur=1, t=t, turn=-.35 + .1 * sin(t * 2), look=(-.5, .55), m=m, mw=.6, brow=-.9 + .5 * (1 - el) * m, tek=0 if el else -1, lid=.32, blink=goz(t, .7), smile=-.5, egil=.012 * sin(t * 3), bas=(-6 * m, 12 * vur - 6 * m, -.03 + .02 * sin(t * 5) * m), el=((-196, -226, 'yumruk', 0), (190, -330 - 70 * m, 'isaret', -.5 + .1 * sin(t * 6)) if el else (196, -226, 'yumruk', 0))))
def s6(c, t, d, m):
    kam(c, 540, 960, 1 + .05 * ease(t / d)); c.save(); c.translate(540, 960); c.scale(-1.35, 1.35); c.translate(-540, -930); otag(c, t); c.restore()
    b0 = .30; don = ease(t / .14) - ease((t - .5) / .16); b = back((t - d * .42) / .3) if t > d * .42 else 0; sin_ = ease((t - .62) / .3)
    human(c, 540, 1960, 1.78, HOCA, dict(turn=lerp(.45, -1, don), look=(lerp(.45, -.8, don), lerp(-.35, 0, don)), wide=1 - sin_, brow=lerp(1, .5, sin_), tek=1 if sin_ > .5 and m < .2 else 0, lid=.22 * sin_, m=m, mw=.8, smile=lerp(-.6, 1, sin_), ter=t * 1.2 if t < 1 else 0, blink=goz(t, .4), egil=govde(t, m) + .015 * sin(t * 4), bas=(5 * m, -7 * m, .035 * sin(t * 5.5) * (.3 + m)), el=((-205, -400 - 50 * m, 'acik', -.35), (158, -395 - 45 * m - 30 * b, 'isaret', .12 + .06 * sin(t * 7)))))
    if b > 0:
        [ell(c, 860 - 26 * i, 720 - 62 * i, (15 + 9 * i) * min(1, b), (13 + 8 * i) * min(1, b), '#fffaf0', lw=6, shade=0) for i in range(3)]; c.save(); c.translate(560, 350); c.scale(.05 + .95 * b, .05 + .95 * b); shape(c, [(-430, 20), (-400, -130), (-270, -190), (-120, -240), (60, -228), (220, -238), (370, -160), (440, -30), (410, 120), (270, 190), (90, 215), (-90, 210), (-270, 196), (-390, 130)], '#fffaf0', lw=9, shade=.07)
        w = sin(t * 5); fil(c, -190, 165, .5, dict(t=t, kulak=.14 * w, look=(.8, 0), lid=.2, hortum=[(96, 30), (170, 60), (214, 0), (196, -70)], bob=6 * abs(w))); fil(c, 215, 165, .47, dict(t=t, kulak=-.14 * w, look=(.8, 0), lid=.35, hortum=[(96, 30), (170, 60), (214, 0), (196, -70)], bob=6 * abs(w + .4)), -1, True); kalp(c, 10, -150 + 8 * w, 1.0 + .16 * abs(sin(t * 7))); c.restore()
def tas(c, x, y, s, yil): shape(c, [(x - 100 * s, y), (x - 104 * s, y - 210 * s), (x - 60 * s, y - 272 * s), (x + 60 * s, y - 272 * s), (x + 104 * s, y - 210 * s), (x + 100 * s, y)], '#d9d2c3', lw=8, line='#4a4038', sd=(-20, -16)); text(c, yil, x, y - 130 * s, 78 * s, '#b3262f', 0)
def s7(c, t, d, m):
    p = ease((t - d * .40) / (d * .36)); X = 1750 * p; kam(c, 540, 1000, 1.02); gok(c, t, X); daglar(c, X); tepe(c, X, 1010, 46, .0042, '#a9c36a', .3); [kavak(c, a - X * .55, 1120, .8, 6 * sin(t * 1.6 + a)) for a in (60, 380, 900, 1250, 1900)]; tepe(c, X, 1130, 30, .005, '#8bb257', .5, 300); yol(c, 1230, X); c.save(); c.translate(-X, 0)
    tas(c, 860, 1350, 1.1, '1284'); hx = 470 - 24 * t; esek(c, hx, 1420, 1.12, dict(yuru=t * 6, blink=goz(t, 1)), -1); human(c, hx + 6, 1290 - 8 * abs(sin(t * 6)), .86, HOCA, dict(oturur=1, turn=.85, look=(.7, 0), smile=1, brow=.5, blink=goz(t), bas=(0, 0, .03 * sin(t * 6)), el=(None, (150, -520 + 0 * t, 'acik', .3 + .4 * sin(t * 10)))))
    [ (disc(c, 1140 + i * 130, 1330, 9, '#a97b48')) for i in range(6)]; tas(c, 1750 + 230, 1350, 1.1, '1402'); u = t - d * .70; bk = sin(max(0, u) * 4.2); human(c, 1750 + 640, 1420, 1.0, TIMUR, dict(t=t, turn=bk * .9, look=(bk * .8, 0), brow=.7, lid=.05, wide=.5, smile=-.5, m=.25, mw=0, el=((-150, -240, 'yumruk', 0), (86, -610, 'acik', -1.2)), elonde=1)); u > .25 and text(c, '?', 1750 + 860, 720 - 14 * sin(t * 6), 170 * back((u - .25) / .25), '#ffe08a', 16); c.restore()
    if p > .01: yil = int(round(lerp(1284, 1402, p))); shape(c, [(330, 300), (750, 300), (770, 400), (750, 498), (330, 498), (310, 400)], '#8d1f2d', lw=9); text(c, str(yil), 540, 440, 118, '#ffe08a', 0)
def s8(c, t, d, m):
    kam(c, 540, 960, lerp(1.1, 1.0, ease(t / 1.2))); gok(c, t); c.save(); c.translate(0, -120); daglar(c); tepe(c, 0, 1010, 46, .0042, '#a9c36a'); [kavak(c, x, 1100, .8, 6 * sin(t * 1.6 + x)) for x in (30, 1040)]; tepe(c, 0, 1100, 24, .005, '#8bb257'); ev(c, 170, 1180, .8, dam=0, ot=1); ev(c, 920, 1185, .8, dam=0, ot=1, renk='#f0d7ae'); yol(c, 1190); flat(c, [(-200, 1960), (1400, 1960), (1400, 2100), (-200, 2100)], '#e3c186', path=poly); w = sin(t * 5)
    for i, (k, x) in enumerate(((3, 60), (1, 1010), (2, 900))): human(c, x, 1235, .56, KOY[k], dict(turn=(.6, -.6, -.4)[i], look=((.7, -.7, -.6)[i], .2), wide=1, lid=0, brow=1, m=.35 + .3 * abs(sin(t * 7 + i)), mw=.1, bob=3 * w, el=((-88, -600, 'acik', .5), (88, -600, 'acik', -.5)), elonde=0))
    k1, k2 = abs(sin(t * 6)), abs(sin(t * 6 + 1)); fil(c, 300, 1300, .68, dict(t=t, kulak=.15 * w, look=(.8, .1), lid=.35, sis=.9, m=.6 * k1, bob=5 * k1, hortum=[(96, 40), (170, 80), (205, 20), (180, -60 - 10 * w)], blink=goz(t))); fil(c, 790, 1300, .64, dict(t=t, kulak=-.15 * w, look=(.8, .1), lid=.4, sis=.5, m=.6 * k2, bob=5 * k2, hortum=[(96, 40), (170, 80), (205, 20), (180, -60 + 10 * w)], blink=goz(t, 1)), -1, True)
    [kalp(c, 545 + 40 * sin(t * 2 + i * 2), 900 - 260 * ((t * .45 + i / 3) % 1), .5 + .5 * sin(pi * ((t * .45 + i / 3) % 1)), a=.2 * sin(t * 3 + i)) for i in range(3)]
    c.restore(); hx = lerp(-260, 600, back(t / .9, .8)); y = 1790; esek(c, hx, y, 1.05, dict(yuru=t * 7 if t < .9 else 0, blink=goz(t, 1.2)), -1); el = ease((t - 1) / .3); human(c, hx + 8, y - 122, .9, HOCA, dict(oturur=1, turn=.15 + .3 * sin(t * 1.4), look=(0, 0), smile=1, brow=.9, tek=1, blink=d - .95 < t < d - .55, bas=(0, -5 * abs(sin(t * 3)), .06 * sin(t * 2.2)), el=((-168, lerp(-238, -400, el), 'acik', -.55), (168, lerp(-238, -400, el), 'acik', .55))))
SAH = dict(s0=s0, s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7, s8=s8); KONUSAN = {'s3': 3, 's5': 5, 's6': 6}
def doku():
    r = np.random.default_rng(1); O = []
    for k in range(3):
        g = r.normal(0, 1, (H // 2, W // 2)); g = np.repeat(np.repeat(g, 2, 0), 2, 1) * .5 + r.normal(0, 1, (H, W)) * .5; yy, xx = np.mgrid[0:H, 0:W]; v = np.clip(((xx - 540) / 760) ** 2 + ((yy - 960) / 1330) ** 2 - .55, 0, 1) * 60; a = np.clip(9 + g * 9 + v, 0, 90).astype(np.uint32); O.append((np.ascontiguousarray((a << 24) | ((a * 40 // 255) << 16) | ((a * 16 // 255) << 8) | (a * 30 // 255)).astype(np.uint32)))
    return O
def kare(n, t, d, m, tex):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_GOOD); tt = int(t * 15 + 1e-6) / 15 if n not in ('s5',) else t; frame(t); c.save(); SAH[n](c, t, d, m); c.restore(); k = tex[int(t * 8) % 3]; c.set_source_surface(cairo.ImageSurface.create_for_data(memoryview(k), cairo.FORMAT_ARGB32, W, H, W * 4)); c.paint(); return s
def agiz(ip, i, ofs, d):
    """satır i sesinden 30 kare/sn ağız açıklığı"""
    n = int(round(d * FPS)); o = np.zeros(n + 2); f = f'{ip}/lines/{i:03d}.npy'
    if os.path.exists(f):
        w = np.load(f); a = np.where(np.abs(w) > .012)[0]; w = w[max(0, a[0] - 240):a[-1] + 3600]; h = 800; e = np.array([np.sqrt((w[k:k + h] ** 2).mean()) for k in range(0, len(w) - h, h)]); e = np.clip((e / np.percentile(e, 92)) ** .8, 0, 1.1); e[e < .16] = 0
        for k, v in enumerate(e):
            j = int(round(ofs * FPS)) + k - 1
            if 0 <= j < n: o[j] = v
        o = np.convolve(o, [.2, .6, .2], 'same')
    return o
def main():
    ip = sys.argv[1]; P = json.load(open(ip + '/plan.json')); D = {'s0': P['HD'], **{k: b for k, a, b in P['shots']}}; tex = doku(); L = json.load(open(ip + '/b.json'))
    if sys.argv[2] == 'kare':
        n, u, out = sys.argv[3], float(sys.argv[4]), sys.argv[5]; d = D[n]; t = u * d; m = 0
        if n in KONUSAN: i = KONUSAN[n]; m = agiz(ip, i, L[i - 1]['start'] - P['shots'][i - 1][1], d)[int(t * FPS)]
        kare(n, t, d, m, tex).write_to_png(out); return
    for n in sys.argv[2:]:
        d = D[n]; N = int(round(d * FPS)); m = np.zeros(N + 2)
        if n in KONUSAN: i = KONUSAN[n]; m = agiz(ip, i, L[i - 1]['start'] - P['shots'][i - 1][1], d)
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr0', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '9', '-preset', 'fast', '-threads', '1', '-pix_fmt', 'yuv420p', f'{ip}/v_{n}.mp4'], stdin=subprocess.PIPE)
        for i in range(N): ff.stdin.write(bytes(kare(n, i / FPS, d, m[i], tex).get_data()))
        ff.stdin.close(); ff.wait(); print(n, N, flush=True)
if __name__ == '__main__': main()
