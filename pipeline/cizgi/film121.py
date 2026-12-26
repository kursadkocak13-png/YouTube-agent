# film121.py — "Timur'un fili": anlatıcısız gerçek çizgi film (karakterler konuşur, hikâye oyunla geçer).
# python3 film121.py <iş> <kisa|uzun> plan | kare <plan> <sn> <png> | render <plan...> | efekt
import sys, os, json, subprocess, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sahne import *
IP, TUR = sys.argv[1], sys.argv[2]; UZ = TUR == 'uzun'; SR = 24000; YOK = 1e9; UZ = UZ or GEN
DY = {a[0]: a for a in (l.strip().split('|') for l in open(f'{IP}/diyalog.txt') if l.strip())}
KEL = dict(KOY[1], hat='kel', lid=.05); KOYLU2, KADIN, DEDE, SISKO = KOY[0], KOY[2], KOY[3], KOY[4]
def ses(a):
    w = np.load(f'{IP}/lines/{a}.npy'); q = np.where(np.abs(w) > .004)[0]; return w[max(0, q[0] - 480):q[-1] + 720]
# ---------------------------------------------------------------- PLANLAR: sayı = sessiz oyun, ad = konuşma ( ad@ : yalnız uzunda )
PL = [('dam', [.3, 'kanca', (1.3, 1.5)]), ('kovala', [(1.25, 1.7)]), ('kis@', [.5, 'kis', 1.6]), ('meydan', [(1.45, 2.3), 'ama', (.3, .4)]), ('bahce', [.12, 'bahce', (.4, .7)]), ('kapi@', [.2, 'kapi', 1.4]),
 ('soz', [.12, 'arkanda', (.55, .5), 'sozver@', '.35@', 'soz@', '.7@']), ('yuru', [(.5, .7), 'onden@', '.7@', 'corba', (.5, .6), 'karis', (.75, .6), 'esegim@', '.85@']), ('sessiz@', [.5, 'sessiz', .6]),
 ('geldik', [.25, 'geldik', (1.9, 2.4), 'gitmis', (.85, 1.0)]), ('corbabasi@', [.7, 'yazik', .5, 'tuz', 1.1]), ('timur', [.45, 'konus', (.3, .4), 'vay@', '.45@']), ('yutkun', [(1.6, 2.2)]), ('yok', [.12, 'yok', (.4, .45), 'agliyor@', '.55@']),
 ('soru@', [.3, 'yemek', .25]), ('comert@', [.35, 'comert', .6]), ('gul', [(1.3, 1.8), 'tez', (.4, .5)]), ('alay@', [3.7]),
 ('mujde', [(.4, .8), 'mujde', (1.2, 1.5)]), ('cift', [(1.0, 1.5), 'neyaptin', (.45, .5)]), ('arkamda', [.15, 'arkamda', (.5, .45), 'bakiyor@', '.35@', 'sever@', '1.4@']), ('ders', [.2, 'ders', (1.1, 1.3)]), ('yalvar@', [.75, 'kacmayiz', .3, 'besle', 1.6]),
 ('dur', [(.65, .8), 'dur', .3, 'dogru@', '.4@', 'fikra', (.75, 1.1)]), ('son', [.2, 'son', (1.35, 1.6)])]
if GEN: W, H = 1920, 1080
YK = dict(dam=(1.05, 80), kovala=(1.25, 60), kis=(1.12, 60), meydan=(1.03, -10), bahce=(1.05, 190), kapi=(1.02, 160), soz=(.97, 80), yuru=(1.12, 40), sessiz=(.93, 170), geldik=(.93, -5), corbabasi=(1.1, 60), timur=(.8, -160), yutkun=(.78, -200), yok=(.86, -10), soru=(.8, -150), comert=(.98, 120), gul=(.8, -130), alay=(1.1, 20), mujde=(1.08, 15), cift=(1.12, 10), arkamda=(1.05, 160), ders=(1.0, 150), yalvar=(1.05, 160), dur=(.86, -135), son=(.93, 190))      # yatay kadraj: plan -> (yakınlık, dikey kayma)
def planla():
    O, T = [], 0.
    for ad, it in PL:
        if ad.endswith('@') and not UZ: continue
        t = 0.; s = {}
        for x in it:
            if isinstance(x, tuple): x = x[UZ]
            if isinstance(x, str) and x.endswith('@'):
                if not UZ: continue
                x = x[:-1]; x = float(x) if x[0] in '.0123456789' else x
            if isinstance(x, str): L = len(ses(x)) / SR; s[x] = (round(t, 3), round(t + L, 3)); t += L
            else: t += x
        d = round(np.ceil(t * FPS - 1e-6) / FPS, 4); O.append(dict(ad=ad.strip('@'), bas=round(T, 4), d=d, s=s)); T += d
    return O, T
class Oyun:
    """bir plandaki konuşmaların yerel zamanı + ağız"""
    def __init__(s, p):
        s.p, s.d, s.L = p, p['d'], p['s']; s.A = {}
        for a, (b, e) in s.L.items():
            w = ses(a); h = SR // FPS; n = len(w) // h; F = w[:n * h].reshape(n, h); r = np.sqrt((F ** 2).mean(1)); r = np.clip((r / np.percentile(r, 90)) ** .8, 0, 1.08); r[r < .15] = 0; z = (np.abs(np.diff(np.sign(F), axis=1)) > 0).mean(1); z = np.clip((z - .04) / .16, 0, 1); s.A[a] = (b, np.convolve(r, [.2, .6, .2], 'same'), np.convolve(z, [.3, .4, .3], 'same'))
    def b(s, a): return s.L[a][0] if a in s.L else YOK
    def e(s, a): return s.L[a][1] if a in s.L else YOK
    def agiz(s, kim, t):
        for a, (b, r, z) in s.A.items():
            i = int((t - b) * FPS + .5)
            if DY[a][2] == kim and 0 <= i < len(r): return float(r[i]), float(z[i])
        return 0., .5
def yuz(K, kim, t, faz=0, /, **P):
    P.setdefault('t', t)
    m, z = K.agiz(kim, t); P.setdefault('blink', goz(t, faz)); P.setdefault('smile', .4); b = P.pop('bas', (0, 0, 0)); P['m'] = max(m, P.get('m', 0)); P['mw'] = .1 + z; P['brow'] = P.get('brow', 0) + .35 * m; P['bas'] = (b[0] + 3 * sin(t * 7 + faz) * m, b[1] - 9 * m, b[2] + .045 * sin(t * 8.3 + faz) * m); P['yay'] = P.get('yay', 0) - .025 * m + .008 * sin(t * 3 + faz); return P
def zip_(t, t0, h=150, d=.42):
    """tek zıplama: (yükseklik, ezilme)"""
    u = (t - t0) / d
    if -.25 < u < 0: return 0, .10 * (1 + u / .25)
    if 0 <= u < 1: return h * 4 * u * (1 - u), -.09 * cos(pi * u) ** 2
    if 1 <= u < 1.35: return 0, .12 * (1 - (u - 1) / .35)
    return 0, 0
def sicra(t, hiz, h, faz=0): a = abs(sin(t * hiz + faz)); return dict(zipla=h * a, yay=.10 * max(0, 1 - a * 4) - .04 * a)
def irkil(t, t0):
    """çizgi film irkilmesi: ezil -> uza -> otur; (yay, gözler)"""
    u = t - t0
    if u < 0: return 0, 0
    if u < .1: return .16 * u / .1, 0
    if u < .5: return lerp(.16, -.13, back((u - .1) / .14)) * (1 - ease((u - .32) / .18)), 1.8
    return 0, 1.8 * (1 - ease((u - .5) / .5)) + .3
def kacis(c, x, y, s, D, t, t0, P, yon=-1, seed=0):
    """t0'da geri yaslanır, sonra toz bulutu bırakıp fırlar. döner: hâlâ sahnede mi"""
    u = t - t0
    if u < 0: human(c, x, y, s, D, P); return
    if u < .24: v = ease(u / .24); human(c, x - yon * 34 * v, y, s, D, dict(P, turn=yon * .8, look=(yon * .8, 0), egil=-yon * .2 * v, yay=.12 * v, wide=1.4, lid=0, brow=1, m=max(.4, P.get('m', 0)), el=((-150, -430, 'acik', -.7), (150, -430, 'acik', .7)))); return
    v = u - .24; X = x + yon * (600 * v + 3400 * v * v)
    if -300 - 600 * GEN < X < 1400 + 600 * GEN: human(c, X, y, s, D, dict(P, yuru=t * 40, turn=.9, look=(.8, 0), egil=.24, wide=1.2, lid=0, brow=1, m=.7, mw=.3, yay=-.05, el=((-170, -480, 'acik', -.9), (175, -450, 'acik', .9))), yon)
    toz(c, x, y, v / .75, 1.15, 8, seed)
def jest(t, m, k=0, a=-330, g=150): return (g + 16 * sin(t * 5 + k), a - 70 * m - 10 * sin(t * 6 + k), 'acik', .35 + .25 * sin(t * 7 + k) * m)
SOL = lambda x=-112, y=-238, tur='yumruk', r=0: (x, y, tur, r)
SAG = lambda x=112, y=-238, tur='yumruk', r=0: (x, y, tur, r)
def yildiz(c, x, y, r, a=0, fill='#ffe08a'): shape(c, [(x + (r if i % 2 == 0 else r * .45) * sin(a + i * pi / 5), y - (r if i % 2 == 0 else r * .45) * cos(a + i * pi / 5)) for i in range(10)], fill, lw=5, path=poly, shade=0)
def patla(c, x, y, u, n=7, r=170, fill='#ffe08a', k=26):
    if 0 < u < 1: [yildiz(c, x + cos(a) * r * ease(u ** .6), y + sin(a) * r * ease(u ** .6) + 90 * u * u, k * (1 - u) + 4, a + 5 * u, fill) for a in np.arange(0, 2 * pi, 2 * pi / n)]
def hiz(c, t, n=9, renk='#fff8e6', a=.5):
    r = np.random.default_rng(int(t * 15))
    for i in range(n): y, x, l = r.uniform(300 + 250 * GEN, 1350), r.uniform(-100 - 400 * GEN, 1000 + 300 * GEN), r.uniform(120, 420); c.set_source_rgba(*col(renk), a); c.set_line_width(r.uniform(4, 10)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x, y); c.line_to(x + l, y); c.stroke()
def dilek(c, x, y, r, a):      # yuvarlanan çalı: dağınık kıvrımlar (yıldıza benzeyen düz çizgi yok)
    c.save(); c.translate(x, y); c.rotate(a); r_ = np.random.default_rng(5)
    for k in range(9):
        q = k * .698; w = [(r * (.86 + .1 * sin(k * 2.3 + j * 1.7)) * (1 - .07 * (k % 4)) * cos(q + j * .52), r * (.8 + .1 * sin(k + j * 2.1)) * (1 - .07 * (k % 4)) * sin(q + j * .52)) for j in range(7)]; curve(c, w, 8, '#5a3c1c' if k % 2 else '#8a6232')
    for k in range(5): z = r_.uniform(0, 6.28); u = r * r_.uniform(.15, .45); curve(c, [(u * cos(z + j * .9) * (1 - .12 * j), u * sin(z + j * .9)) for j in range(5)], 6, '#a87c42')
    for k in range(7): z = k * .9 + .2; curve(c, [(r * .8 * cos(z), r * .8 * sin(z)), (r * 1.02 * cos(z + .1), r * 1.02 * sin(z + .1)), (r * 1.16 * cos(z + .02), r * 1.16 * sin(z + .02))], 6, '#5a3c1c')
    c.restore()
def levha(c, x, y, s, yil, r=0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.translate(0, -440); limb(c, [(0, 520), (0, -150)], [10, 9], '#7a4a2a', lw=6, shade=0); shape(c, [(-128, -300), (128, -308), (134, -150), (-130, -142)], '#f3e2bd', lw=8, path=poly, sd=(-14, -12)); text(c, yil, 0, -196, 96, '#a32b33', 0); c.restore()
def kazan(c, x, y, s, t, dolu=1):
    c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(-96, -120), (96, -120), (112, -60), (80, 0), (-80, 0), (-112, -60)], '#c06a35', lw=8, sd=(-20, -12)); ell(c, 0, -122, 100, 22, '#7a3a1c', lw=7, shade=0); dolu and ell(c, 0, -120, 82, 14, '#e3a13a', lw=0, shade=0)
    if dolu: [curve(c, [(k * 34 + 10 * sin(t * 4 + k), -150), (k * 34 - 10 * sin(t * 4 + k), -190), (k * 34 + 10 * sin(t * 4 + k), -230)], 7, '#fff8e6') for k in (-1, 0, 1)]
    c.restore()
def fon(c, t, x=0): koyde(c, t, x)
def yakin_fon(c, t, x=420, z=1.35): c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-560, -1010); koyde(c, t, x); c.restore()
def kirik_ev(c, x, y, s, renk='#e7c595'): ev(c, x, y, s, dam=0, ot=1, renk=renk); [curve(c, [(x + k * s, y - 206 * s), (x + (k + 8) * s, y - 232 * s)], 5, '#c99a3a') for k in (-120, -70, 60, 118)]
def hortum(a, b, u): return [(lerp(p[0], q[0], u), lerp(p[1], q[1], u)) for p, q in zip(a, b)]
DUZ = [(96, 40), (150, 130), (140, 230), (176, 300)]; AGIZ = [(96, 40), (150, 90), (130, 150), (70, 110)]
# ================================================================= SAHNELER f(c, t, d, K)
def dam(c, t, d, K):
    p0 = .3; son = K.e('kanca'); h0 = son - .15; sars = 12 * max(0, 1 - abs(t - p0) * 5); z = lerp(1.16, 1.0, ease((t - .1) / .7)) + .10 * ease((t - h0) / .5); kam(c, 560 + sars * sin(t * 80) + 90 * ease((t - h0) / .5), lerp(1050, 1000, ease(t)) + sars * cos(t * 67), z)
    gok(c, t); daglar(c); tepe(c, 0, 1010, 46, .0042, '#a9c36a'); [kavak(c, x, 1110, .8, 6 * sin(t * 1.6 + x)) for x in cok((40, 130, 640), -300, 1330)]; tepe(c, 0, 1120, 30, .005, '#8bb257'); ev(c, 420, 1200, .7, renk='#f0d7ae'); yol(c, 1230)
    L = ease((t - p0) / .4); yen = ease((t - p0 - .75) / .4); al = ease((t - h0) / .22); tak = ease((t - h0 - .3) / .3); ex, ey = 880, 1320
    tit = 10 * sin(t * 60) * (t < p0); evx = ex + tit * .3; ev(c, evx, ey, 1.15, dam=0, ot=1, renk='#e7c595')
    TU = [(96, 30), (190, -70), (290, -210), (345, -180)]; TE = [(96, 30), (176, 60), (250, 50), (300 + 4 * sin(t * 50), 0)]; H_ = hortum(TE, TU, L); H_ = hortum(H_, AGIZ, yen); KAP = [(96, 20), (210, -90), (320, -150), (392, -118)]; BAS = [(80, 0), (130, -90), (90, -190), (20, -190)]
    if t > h0 - .25: H_ = hortum(AGIZ, KAP, ease((t - h0 + .25) / .25)); H_ = hortum(H_, BAS, tak)
    ux = lambda q: (300 + (250 + q[0]) * .92, 1370 + (-430 + q[1]) * .92)
    if t < p0: samandam(c, ex + tit, ey - 230 - 10 * abs(sin(t * 40)), 1.15, .05 * sin(t * 55))
    else:
        u = back((t - p0 - .02) / .25, 2.6); c.save(); c.rectangle(500, 200, 900, 886); c.clip(); m = K.agiz('koylu', t); ch = max(0, sin((t - h0 - .3) * 9)) * (t > h0 + .3); D = KOY[1] if t < h0 else KEL
        human(c, ex, ey + 90 - 95 * u - 14 * m[0], .84, D, yuz(K, 'koylu', t, turn=lerp(-.7, .25, ease((t - p0 - .35) / .2)) if t < h0 else -.3, look=(-.6 if t < p0 + .4 else .3, -.2) if t < h0 else (-.4, -.95), wide=1.5, lid=0, brow=1, mw=.2, golge=0, el=((-150, -560 - 30 * sin(t * 17), 'acik', -.4), (150, -560 + 30 * sin(t * 17), 'acik', .4)) if t < h0 + .2 else ((-104, -650 + 16 * ch, 'acik', .9), (104, -650 - 16 * ch, 'acik', -.9)), elonde=t > h0 + .2)); c.restore()
    mm = abs(sin(t * 15)) * yen * (t < h0 - .3) + .5 * L * (1 - yen); fil(c, 300, 1370, .92, dict(t=t, hortum=H_, kulak=.18 * sin(t * 6) + .3 * al * (1 - tak), m=mm, sis=.3 + .4 * yen, bob=6 * abs(sin(t * 7)), lid=.2 if t < p0 + .7 else .5, look=(.8, -.4), basy=-14 * L * (1 - yen), brow=.6, blink=goz(t, 1.1), sapka=tak > .9, basr=.05 * sin(t * 6) * (tak > .9)))
    hx, hy = ux(H_[3])
    if t >= p0 and yen < 1: samandam(c, hx + 30, hy - 6 + 60 * yen, 1.15 * (1 - .75 * yen), -.25 * L); [curve(c, [(700 + 50 * i, 1050 + 260 * u_), (716 + 50 * i, 1064 + 260 * u_)], 7, '#e8bd4f', j=.3) for i in range(7) for u_ in ((t * 1.6 + i * .23) % 1,) if t < p0 + .9]
    if al > .1 and tak <= .9: c.save(); c.translate(hx + 10, hy + 20); c.rotate(-.5 * tak); c.scale(.78, .78); shape(c, [(-96, 0), (-90, -58), (-46, -94), (0, -102), (48, -94), (92, -58), (98, 0), (0, -14)], '#a33c2c'); curve(c, [(-94, -26), (0, -44), (96, -26)], 5, '#f0d9a0'); c.restore()
    patla(c, ex, ey - 300, (t - p0) / .5, 8, 300); patla(c, ex, 760, (t - h0) / .4, 5, 130)
def kovala(c, t, d, K):
    x = 700 + t * 900; kam(c, 540, 1000 + 8 * sin(t * 20), 1.04); fon(c, t, x); hiz(c, t); f = t * 15; X = lerp(620, 800, t / d)
    fil(c, X - 480, 1350, .78, dict(t=t, yuru=f * .8, kulak=.35 * sin(f), m=.6, look=(.8, 0), lid=.15, sapka=1, brow=.7, hortum=[(96, 20), (200, 10), (300, -30 + 30 * sin(f)), (380, -60 + 40 * sin(f))])); [toz(c, X - 640 + 40 * i, 1360, (t * 2 + i * .33) % 1, .9, 5, i) for i in range(3)]
    human(c, X, 1370, .84, KEL, dict(yuru=t * 24, turn=.8 if (t % .9) < .55 else -.6, look=(.7, 0) if (t % .9) < .55 else (-.9, 0), wide=1.5, lid=0, brow=1, m=.8, mw=.3, egil=.2, ter=t * 2, el=((-150, -580 + 40 * sin(t * 30), 'acik', -.5), (150, -580 - 40 * sin(t * 30), 'acik', .5)))); [toz(c, X - 70 - 50 * i, 1375, (t * 2.4 + i * .5) % 1, .6, 4, i + 5) for i in range(2)]
def kalabalik_diz(c, t, K, G, gel=None):
    """G: (D, kim, x, y, s, ek)"""
    for i, (D, kim, x, y, s, ek) in enumerate(G):
        dx = 0; P = dict(turn=.6 if x < 600 else -.6, look=(.6 if x < 600 else -.6, 0), brow=.4); P.update(ek)
        if gel is not None:
            u = (t - gel - .05 * i) / .45; yon = -1 if x < 600 else 1
            if u < 0: continue
            if u < 1: dx = yon * (700 + 600 * GEN) * (1 - u) ** 1.6; P.update(yuru=t * 30, egil=(.22 if yon < 0 else -.22) * (1 if u < .7 else -1))
            else: P['egil'] = -yon * -.12 * max(0, 1 - (u - 1) * 3); toz(c, x - yon * -50, y, (u - 1) / 1.3, .7, 5, i)
        human(c, x + dx, y, s, D, yuz(K, kim, t, i * .7, **P))
def meydan(c, t, d, K):
    g0 = K.b('ama') - .95; ir, w = irkil(t, g0 + .3); z = 1.0 + .22 * ease((t - K.b('ama')) / .4); kam(c, 550, lerp(1010, 1040, ease((t - g0) / .4)), z); fon(c, t, 900); agac(c, 860, 1270, 1.75); say = 1 if t < g0 + .3 else 0
    kalabalik_diz(c, t, K, [(DEDE, '-', 90, 1330, .78, dict(m=.3)), (SISKO, '-', 1010, 1335, .78, dict(m=.3)), (KADIN, 'kadin', 250, 1350, .82, dict(el=(SOL(-90, -400), SOL(90, -400)))), (KEL, 'koylu', 120, 1420, .86, dict(wide=1, lid=0, brow=1)), (KOYLU2, 'koylu2', 930, 1420, .86, dict(brow=.8))], g0)
    if say:        # ağaç altında horlar
        n = .5 + .5 * sin(t * 4.2); human(c, 560, 1400, 1.02, HOCA, dict(oturur=1, blink=1, turn=.35, brow=0, m=.35 * n, mw=0, smile=.5, bas=(6, 10 + 10 * n, .10 + .03 * n), yay=-.02 * n, el=((-70, -250, 'yumruk', 0), (74, -250, 'yumruk', 0))))
        for i in range(3): u = (t * .55 + i / 3) % 1; text(c, 'z', 690 + 60 * u + 20 * sin(u * 7), 900 - 260 * u, 50 + 60 * u, '#fff8e6', 9)
    else:
        m, _ = K.agiz('hoca', t); h, q = zip_(t, g0 + .38, 130, .36); hay = sin((t - K.b('ama')) * 13) * (K.b('ama') + .1 < t < K.e('ama')); tit = 4 * sin(t * 50) * (t > K.b('ama'))
        human(c, 560 + tit, 1410, 1.02, HOCA, yuz(K, 'hoca', t, turn=.12 + .5 * hay * .8, look=(.2 + .3 * hay, 0), wide=w, lid=0, brow=1, smile=-.7, zipla=h, yay=ir + q, ter=t if t > K.b('ama') else 0, el=((-165, -430 + 26 * hay, 'acik', -.25 + .2 * hay), (165, -430 - 26 * hay, 'acik', .25 + .2 * hay))))
    if 0 < t - g0 - .3 < .5: text(c, '!', 560, 560 - 30 * back((t - g0 - .3) / .15), 210, '#ffe08a', 16)
def bahce(c, t, d, K):
    kam(c, 540, 960, 1 + .06 * ease(t / d)); yakin_fon(c, t, 260); s = sin(t * 11); m, _ = K.agiz('kadin', t); human(c, 110, 1700, 1.25, DEDE, yuz(K, '-', t, 1, turn=.7, look=(.7, .1), brow=.6, smile=-.5)); human(c, 1000, 1700, 1.22, SISKO, yuz(K, '-', t, 2, turn=-.7, look=(-.7, .1), brow=.6, smile=-.6))
    human(c, 540, 1810, 1.6, KADIN, yuz(K, 'kadin', t, turn=.15 + .15 * sin(t * 4), look=(0, 0) if m > .1 else (.3, .5), brow=-.4, wide=.5, lid=.05, smile=-.9, egil=.03 * s * m, el=((-150, -430 + 14 * s, 'yumruk', 0), (150, -430 - 14 * s, 'yumruk', 0))))
    # ısırılmış çamaşır
    y = 1120; W2 = [(320, y + 14 * s), (430, y + 24), (540, y + 30), (650, y + 24), (770, y - 14 * s), (762, y + 190), (770 + 6 * s, y + 330)]; ALT = [(690, y + 340), (660, y + 260), (610, y + 215), (560, y + 230), (540, y + 180), (490, y + 190), (470, y + 260), (420, y + 280), (400, y + 345), (322, y + 330), (330, y + 170)]
    shape(c, W2 + ALT, '#fbf6ea', lw=8, sd=(-22, -18)); [curve(c, [(k, y + 40), (k + 6 * s, y + 160)], 5, '#d9cdb8') for k in (400, 690)]; [ell(c, a, y + b, 13, 13, '#d9534a', lw=0, shade=0) for a, b in ((380, 90), (720, 110), (450, 120), (640, 100))]
    [ell(c, x, y + 8 + sg * 14 * s, 40, 36, KADIN['skin'], lw=7) for x, sg in ((330, 1), (762, -1))]
def kapi(c, t, d, K):
    kam(c, 540, 960, 1 + .05 * ease(t / d)); yakin_fon(c, t, 640); e = K.e('kapi'); g = ease((t - e - .15) / .3); cek = ease((t - e - .55) / .3); m, _ = K.agiz('koylu2', t); vur = abs(sin(t * 10)) * (t < e); kx = 640 + 900 * cek
    human(c, 380, 1830, 1.5, KOYLU2, yuz(K, 'koylu2', t, turn=.55, look=(.6, .1) if g < .5 else (.9, 0), brow=.7, wide=.3 + 1.4 * g, lid=.1 * (1 - g), smile=-.9, m=.5 * (cek > .5), el=(SOL(), (236 - 90 * ease((t - e - .85) / .2), -440 + 20 * vur, 'yumruk', 0)), elonde=0))
    c.save(); c.translate(kx, 1690); c.rotate(.06 * sin(t * 6) + .25 * cek); q = [(-150, 0), (-150, -560), (0, -640), (150, -560), (150, 0)]; shape(c, q, '#8a5630', lw=10, path=poly, sd=(-34, -10)); [curve(c, [(k, -10), (k, -600 + abs(k) * .5)], 6, '#5d3a1e') for k in (-75, 0, 75)]; [shape(c, [(-148, a), (148, a), (148, a + 34), (-148, a + 34)], '#4a4552', lw=6, path=poly, shade=0) for a in (-470, -150)]; ell(c, 100, -300, 20, 20, '#e9c46a', lw=6); c.restore()
    if t < e + .8: ell(c, 520, 1240, 42, 40, KOYLU2['skin'], lw=7)
    if g > 0:      # sağdan hortum gelir, kapıyı alır
        a = 1250 - 480 * g + 900 * cek; boru(c, [(2300 + 900 * cek, 700)] * GEN + [(1500 + 900 * cek, 980), (1250 + 700 * cek, 900 + 20 * sin(t * 20)), (a + 60, 1060), (a, 1180)], [150] * GEN + [120, 100, 78, 60], '#8f98a8', 9); [curve(c, [(a + 20 + 50 * i, 1130 - 54 * i - 46), (a + 66 + 50 * i, 1130 - 54 * i)], 5, '#6f7788') for i in range(5)]
def supurge(c, x, y, r, s=1): c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); limb(c, [(0, 120), (0, -250)], [9, 9], '#9a6a3a', lw=6, shade=0); shape(c, [(-26, -240), (26, -240), (70, -400), (36, -388), (0, -410), (-36, -388), (-70, -400)], '#e8bd4f', lw=7, line='#7d5a1f'); curve(c, [(-34, -276), (0, -268), (34, -276)], 8, '#a33c2c'); c.restore()
def kis(c, t, d, K):
    b, e = K.b('kis'), K.e('kis'); al = ease((t - e - .1) / .22); sav = ease((t - e - .62) / .16); kam(c, 540, 1000, 1 + .05 * ease(t / d)); fon(c, t, 1500); m, _ = K.agiz('koylu2', t); sal = sin(t * 15) * (b - .1 < t < e); X = lerp(1350 + 400 * GEN, 800, ease(t / .35)); u = t - e - .70
    TU = hortum(DUZ, [(96, 20), (190, -40), (260, -90), (300, -60)], al); TU = hortum(TU, [(96, 30), (180, 60), (240, 90), (330, 40)], sav); sp_ = 2.0 * sav - .6 * al; fil(c, 290, 1370, .92, dict(t=t, sapka=1, kulak=.12 * sin(t * 6) + .25 * al, look=(.8, .1), lid=.5 if al < .5 else .15, tek=1, hortum=TU, sis=.4, brow=.2 if not al else -.5, bob=4 * sin(t * 4), blink=goz(t, .5)))
    hx, hy = 290 + (250 + TU[3][0]) * .92, 1370 + (-430 + TU[3][1]) * .92; P = yuz(K, 'koylu2', t, turn=-.7, look=(-.7, -.2), brow=-.8 if t < e else 1, wide=1.5 * (t > e), lid=.05, smile=-.6, yuru=t * 24 if t < .35 else None, egil=-.05 * sal, el=(SOL(-150, -420 + 30 * sal), (100, -400 + 30 * sal, 'yumruk', 0)) if al < .5 else (SOL(-130, -480, 'acik', -.4), (130, -480, 'acik', .4)))
    if u < 0: human(c, X, 1400, .9, KOYLU2, P)
    elif u < .8: c.save(); c.translate(X + 1500 * u * (1 + u), 1400 - 280 - 900 * u + 700 * u * u); c.rotate(u * 14); human(c, 0, 280, .9, KOYLU2, dict(P, golge=0, wide=1.6, brow=1, m=.8, mw=.1)); c.restore()
    if al < .5: supurge(c, X - 140, 1400 - 390 + 30 * sal, -.7 + .55 * sal, .95)
    else: supurge(c, hx, hy, -.9 + 2.6 * sav, .95)
    patla(c, 830, 1080, u / .45, 8, 230); [curve(c, [(hx - 120, hy - 260), (hx + 60, hy - 200), (hx + 170, hy - 40)], 9, '#fff8e6')] if 0 < t - e - .62 < .22 else 0
def corbabasi(c, t, d, K):
    e2 = K.e('tuz'); ic = ease((t - e2 - .2) / .2); hup = abs(sin((t - e2 - .3) * 9)) * ic * (t < e2 + 1.05); kam(c, 540, 975, 1.0 + .07 * ease(t / d)); koyfon(c, t); a = t * 3; m1, _ = K.agiz('koylu2', t); m2, _ = K.agiz('kadin', t)
    kase = lambda x, y, s, r=0: (c.save(), c.translate(x, y), c.rotate(r), shape(c, [(-46 * s, -14 * s), (46 * s, -14 * s), (30 * s, 26 * s), (-30 * s, 26 * s)], '#e7c595', lw=6, line='#6b4326', sd=(-10, -6)), c.restore())
    for i, (D, x, y, s, f) in enumerate(((DEDE, 100, 1270, .8, 1), (SISKO, 1000, 1270, .8, -1))): by = lerp(-280, -445, ic); human(c, x, y, s, D, yuz(K, '-', t, i, oturur=1, turn=.6 * f, look=(.5 * f, .3), smile=1, blink=ic > .5, bas=(0, -10 * ic + 6 * hup, -.05 * ic * f), el=((-40, by, 'acik', .6), (40, by, 'acik', -.6)))); kase(x, y + (by - 20 - 6 * hup) * s, 1.1)
    for k in range(5): f = sin(t * 11 + k * 2); flat(c, [(420 + 55 * k, 1420), (424 + 55 * k, 1370 - 14 * f), (446 + 55 * k + 8 * f, 1310 - 24 * f), (474 + 55 * k, 1372 + 10 * f), (482 + 55 * k, 1420)], ('#e8552b', '#f59b2e', '#ffe08a', '#f59b2e', '#e8552b')[k])
    [limb(c, [(400 + 70 * k, 1432), (480 + 70 * k, 1410)], [14, 13], '#7a4a2a', lw=6) for k in range(4)]; kazan(c, 550, 1370, 1.5, t); kasik = (550 + 60 * cos(a), 1185 + 12 * sin(a))
    human(c, 290, 1480, 1.0, KOYLU2, yuz(K, 'koylu2', t, .4, turn=.6 if m1 < .05 else .15, look=(.5, .3) if m1 < .05 else (.2, -.7), brow=.9 if t < K.e('yazik') + .1 else .3, smile=-.5 if t < K.e('yazik') + .1 else 1, blink=ic > .5 or goz(t, .4), bas=(0, -10 * ic, 0), el=(SOL(), ((kasik[0] - 290) - 40, -400 + 10 * sin(a), 'yumruk', 0)))); limb(c, [(430 + 50 * cos(a), 1080), kasik], [9, 8], '#9a6a3a', lw=6)
    by = lerp(-290, -430, ease((t - K.b('tuz') + 1.1) / .2)) if t < K.b('tuz') - .5 else lerp(-430, -290, ease((t - K.b('tuz') + .15) / .15)) if ic == 0 else lerp(-290, -430, ic); human(c, 830, 1480, 1.0, KADIN, yuz(K, 'kadin', t, 1, turn=-.5 if m2 < .05 else -.1, look=(-.5, .2) if m2 < .05 else (0, 0), brow=.2, tek=1 if m2 > .05 else 0, lid=.35, smile=.2 if ic == 0 else 1, blink=ic > .5 or goz(t, 1), bas=(0, -10 * ic, 0), el=((-50, by, 'acik', .6), (50, by, 'acik', -.6) if m2 < .05 else (170, -430 - 40 * m2, 'acik', .5)))); kase(826, 1480 + by - 20 - 6 * hup, 1.25)
def alay(c, t, d, K):
    x = t * 230; h = t * 7.2; kam(c, 540, 1000, lerp(1.12, 1.0, ease(t / 1.2))); gok(c, t, x); daglar(c, x); tepe(c, x, 1010, 46, .0042, '#a9c36a', .3); [kavak(c, sar(a - x * .45, 1700, 250), 1110, .8, 6 * sin(t * 1.6 + a)) for a in cok((80, 170, 820, 1300), 1900, 2440)]; tepe(c, x, 1120, 30, .005, '#8bb257', .5, 300); yol(c, 1230, x); fx = lerp(-420 - 600 * GEN, 330, ease(t / 1.5))
    fil(c, fx, 1360, .95, dict(t=t, yuru=h, kulak=.18 * sin(h), look=(.6, -.1), lid=.4, hortum=[(96, 20), (180, -20), (230, -110), (290 + 20 * sin(h), -170)]), 1, True); [kalp(c, fx + 330 + 30 * sin(t * 3 + i), 760 - 240 * ((t * .5 + i / 3) % 1), .5 + .4 * sin(pi * ((t * .5 + i / 3) % 1)), a=.2 * sin(t * 3 + i)) for i in range(3)]
    esek(c, 730, 1420, .86, dict(yuru=h * 1.3, blink=goz(t, 1.2))); human(c, 722, 1318 - 7 * abs(sin(h * 1.3)), .76, HOCA, yuz(K, 'hoca', t, golge=0, oturur=1, turn=.2, look=(.1, 0), lid=.3, smile=1, brow=.6, tek=1, bas=(0, 0, .05 * sin(h)), el=((-60, -250, 'yumruk', 0), (150, -470 + 20 * sin(h), 'acik', .3 + .2 * sin(h)))))
    vur = max(0, sin(h * 2)); X = 1000; human(c, X, 1400, .84, dict(TIMUR, robe='#46566b', ic='#8d1f2d', w=1.05, beard=None, biyik='ince', burma=0, kurk=None, bw=9), dict(t=t, yuru=h * 1.3, turn=-.2, look=(-.2, .2), smile=1, brow=.4, blink=goz(t, .4), el=((-140, -330 - 60 * vur, 'yumruk', 0), (120, -320, 'yumruk', 0)))); c.save(); c.translate(X + 6, 1130 - 10 * abs(sin(h * 1.3))); shape(c, [(-88, -80), (88, -80), (96, 0), (88, 80), (-88, 80), (-96, 0)], '#b3262f', lw=8); [curve(c, [(-84 + 42 * k, -78), (-63 + 42 * k, 78), (-42 + 42 * k, -78)], 5, '#f3e2bd') for k in range(4)]; ell(c, -96, 0, 26, 86, '#f3e2bd', lw=7); c.restore(); limb(c, [(X - 122, 1110 - 50 * vur), (X - 96 - 20 * (1 - vur), 1130 - 90 * vur)], [8, 15], '#7a4a2a', lw=6)
def soz(c, t, d, K):
    e0 = K.b('arkanda'); hep = K.e('arkanda') - .75; kam(c, 540, 960, 1 + .05 * ease(t / d)); yakin_fon(c, t, 420); q = sicra(t, 8, 60) if hep < t < K.e('arkanda') + .35 or t > K.b('soz') + .5 else {}; up = ease((t - hep) / .15) - ease((t - K.e('arkanda') - .35) / .2) + ease((t - K.b('soz') - .5) / .15); mk, _ = K.agiz('koylu', t); mh, _ = K.agiz('hoca', t); mw_, _ = K.agiz('kadin', t)
    fist = lambda x, k: (x, lerp(-250, -640 - 30 * sin(t * 13 + k), max(0, up)), 'yumruk', 0)
    human(c, 110, 1680, 1.3, DEDE, yuz(K, '-', t, .5, turn=.7, look=(.6, .2), smile=1, brow=.3, m=.5 * max(0, up), el=(fist(-130, 0), None), **q)); human(c, 1010, 1690, 1.3, SISKO, yuz(K, '-', t, 1.4, turn=-.7, look=(-.7, .1), smile=1, brow=.2, m=.5 * max(0, up), el=(None, fist(140, 1)), **sicra(t, 8, 60, .8) if q else {})); human(c, 890, 1790, 1.3, KADIN, yuz(K, 'kadin', t, 2.1, turn=-.55, look=(-.6, 0), smile=1, brow=.5, el=(((-60, -390, 'acik', .5) if t > K.b('soz') - .1 else SOL(-100, -390)), fist(110, 2)), **sicra(t, 8, 60, 1.5) if q else {}))
    kork = max(0, up) * (t < K.e('arkanda') + .4); sv = K.b('sozver') < t < K.e('sozver') + .1
    human(c, 590, 1800, 1.42, HOCA, yuz(K, 'hoca', t, .3, turn=-.6 if t < K.e('arkanda') else .15 + .5 * sin((t - K.e('arkanda')) * 1.7), look=((-.7, 0) if t < K.e('arkanda') else (.3 * sin(t * 2), 0)), brow=.8 if not sv else -.2, wide=.5, lid=.05, smile=-.5 if t < K.e('arkanda') + .3 else .3, yay=.10 * kork, el=(SOL(), jest(t, mh, 0, -430) if not sv else (165, -470 - 30 * mh, 'isaret', .15 + .14 * sin(t * 9))), elonde=1))
    vv = max(0, sin((t - e0) * 9)) * (t < K.e('arkanda')); human(c, 215, 1840, 1.42, KEL, yuz(K, 'koylu', t, .8, turn=.8 if t < hep else .3, look=(.7, 0), brow=.5, wide=.4, lid=.03, elonde=1, el=((-120, -290 - 50 * mk, 'acik', -.2), (232, -345 + 34 * vv, 'acik', 1.1) if up < .3 or t > K.e('arkanda') + .5 else fist(140, 3)), **(q if q else {})))
def yuru(c, t, d, K):
    V = 210; x = t * V; kam(c, 540, 1000, 1.03); gok(c, t, x); daglar(c, x); tepe(c, x, 1010, 46, .0042, '#c3bd72', .3); tepe(c, x, 1120, 30, .005, '#a8ab5c', .5, 300); yol(c, 1230, x); cadir(c, max(1750 - x * (900 / (V * d)) * 1.0, 860), 1290, 1.15, t); f = t * 8.5
    E1 = K.e('corba') + .08; E2 = K.e('karis') + .08; E3 = K.e('esegim') + .08; G = [(DEDE, '-', 30, 1330, .8, E2 + .12), (SISKO, '-', 150, 1335, .8, E2 + .24), (KEL, 'koylu', 300, 1385, .86, min(E3, YOK) if UZ else E2 + .34), (KADIN, 'kadin', 425, 1360, .84, E2), (KOYLU2, 'koylu2', 545, 1390, .86, E1)]
    for i, (D, kim, xx, y, s, t0) in enumerate(G):
        m, _ = K.agiz(kim, t); ko = m > .05 or any(K.b(a) - .15 < t < K.e(a) + .15 for a in K.L if DY[a][2] == kim); kor = ease((t - t0 + 1.4) / .8)
        kacis(c, xx, y, s, D, t, t0, yuz(K, kim, t, i, yuru=f + i * 1.3, turn=.75 if not ko else .1, look=(.7, -.2 * kor) if not ko else (.5 * sin(t * 6), 0), brow=lerp(.2, 1, kor), wide=.8 * kor, lid=.12 * (1 - kor), smile=lerp(.6, -.7, kor), ter=t + i * .3 if kor > .2 else 0, el=((-104, -560, 'acik', .5), (108, -560, 'acik', -.5)) if ko and kim == 'koylu2' else (SOL(), jest(t, m, i, -380)) if ko else (SOL(-112 + 26 * sin(f + i)), SOL(112 + 26 * sin(f + i)))), -1, i)
    mh, _ = K.agiz('hoca', t); human(c, 760, 1400, .98, HOCA, yuz(K, 'hoca', t, turn=.8 if mh < .05 else .5, yuru=f, look=(.6, -.1), brow=.2, smile=1, egil=-.03, el=(SOL(-130 + 24 * sin(f), -250), (146, -430 - 18 * abs(sin(f)), 'isaret', .15))))
def sessiz(c, t, d, K):
    x = 800 + t * 200; kam(c, 540, 960, 1.02); c.save(); c.translate(540, 960); c.scale(1.3, 1.3); c.translate(-540, -1000); gok(c, t, x); daglar(c, x); tepe(c, x, 1010, 46, .0042, '#c3bd72', .3); tepe(c, x, 1120, 30, .005, '#a8ab5c', .5, 300); yol(c, 1230, x); c.restore(); f = t * 8.5
    dilek(c, lerp(-120 - 450 * GEN, 420, t / d), 1500 - 90 * abs(sin(t * 5)), 66, t * 7); bx = 120 + 30 * sin(t); human(c, 640, 1790, 1.5, HOCA, yuz(K, 'hoca', t, yuru=f, turn=.7, look=(.5, -.1), blink=1 if K.b('sessiz') - .1 < t < K.e('sessiz') else goz(t), brow=.8, smile=1, egil=-.04, el=(SOL(-130 + 24 * sin(f), -250), (160, -430 - 18 * abs(sin(f)), 'isaret', .15))))
def geldik(c, t, d, K):
    e1 = K.e('geldik'); g1 = K.b('gitmis') if K.b('gitmis') < YOK else d; e2 = K.e('gitmis'); don = ease((t - e1 - .12) / .18); ka = ease((t - g1 + .25) / .25); u = (t - e2 - .22); z = lerp(1.32, .92, back((t - e1 - .3) / .3, 1.2)) if t < g1 - .3 else lerp(.92, 1.3, ka)
    kam(c, lerp(640, 470, ease((t - e1 - .3) / .3)) if t < g1 - .3 else lerp(470, 640, ka), lerp(1060, 960, ease((t - e1 - .3) / .3)) if t < g1 - .3 else lerp(960, 1060, ka), z)
    gok(c, t, 0); daglar(c); tepe(c, 0, 1010, 46, .0042, '#c3bd72'); tepe(c, 0, 1120, 30, .005, '#a8ab5c'); yol(c, 1230); [toz(c, 40 + 90 * i, 1370, (t - .1 * i) / 1.6, .8, 5, i) for i in range(4)]; cadir(c, 1010, 1300, 1.2, t)
    if t > e1 + .3: dilek(c, lerp(-150 - 500 * GEN, 1500, (t - e1 - .3) / 2.6), 1450 - 80 * abs(sin(t * 5)), 58, t * 7); [curve(c, [(a + 260 * ((t * .9 + i * .3) % 1), y), (a + 90 + 260 * ((t * .9 + i * .3) % 1), y - 16), (a + 190 + 260 * ((t * .9 + i * .3) % 1), y + 4)], 6, '#fff8e6') for i, (a, y) in enumerate(((-40, 1080), (120, 1180), (-20, 1290)))]
    m, _ = K.agiz('hoca', t); ir, w = irkil(t, e1 + .34); hx = 640; P = yuz(K, 'hoca', t, turn=lerp(.4, -1, don), look=(lerp(.2, -.8, don), 0), wide=w, lid=.05, brow=.6 + .4 * don, smile=1 - 1.7 * don, yay=ir, blink=1 if t < e1 and m > .02 else (e1 + 1.0 < t < e1 + 1.1 or e1 + 1.22 < t < e1 + 1.32), el=(lerp_el((-112, -238), (-210, -420 - 20 * m), ease((t - K.b('geldik') - .3) / .3), 'acik', -.8), SOL(112, -238)))
    if ka > 0: P.update(turn=lerp(-1, .05, ka), look=(0, 0), lid=.42, brow=-.1, tek=1, wide=0, smile=-.4, blink=goz(t), el=(SOL(-150, -330, 'acik', -.6), (150, -330, 'acik', .6)) if t < e2 + .2 else (SOL(-150, -560, 'acik', -.6), (150, -560, 'acik', .6)), ter=0)
    if u > 0:      # çadırdan çıkan el Hoca'yı içeri çeker
        g = ease(u / .16); ck = ease((t - e2 - .46) / .2); bx = 1010; ax = lerp(bx, hx + 90, g) if ck == 0 else lerp(hx + 90, bx + 20, ck); hx = lerp(hx, bx, ck); P.update(wide=1.6, lid=0, brow=1, m=.7, mw=0, look=(.8, 0)); boru(c, [(bx + 30, 1180), ((bx + ax) / 2, 1120 + 10 * sin(t * 30)), (ax, 1150)], [34, 34, 32], '#46566b', 8); ell(c, ax - 10, 1152, 40, 36, TIMUR['skin'], lw=7)
        if ck < .97: c.save(); c.translate(hx, 1400); c.scale(1 + .5 * ck * (1 - ck) * 4 * .4 - .5 * ck, 1 - .5 * ck); c.translate(-hx, -1400); human(c, hx, 1400, 1.0, HOCA, P); c.restore()
        patla(c, bx, 1130, (t - e2 - .62) / .35, 7, 190)
    else: human(c, hx, 1400, 1.0, HOCA, P)
def lerp_el(a, b, u, tur, r): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u), tur, r * u)
def timur(c, t, d, K):
    b0, e0, b1 = K.b('konus'), K.e('konus'), K.b('vay'); vur = max(0, 1 - abs(t - .3) * 8); sars = 16 * vur; z = lerp(1.45, 1.0, ease((t - .02) / .28)) + .05 * t / d + (.42 * ease((t - b1 + .15) / .25) if b1 < YOK else 0); kam(c, 540 + sars * sin(t * 90), lerp(lerp(820, 960, ease(t / .28)), 860, ease((t - b1 + .15) / .25) if b1 < YOK else 0) + sars * cos(t * 80), z)
    c.save(); c.translate(540, 700); c.scale(1.5, 1.5); c.translate(-540, -640); otag(c, t); c.restore(); taht(c, 540, 1800, 1.95); m, _ = K.agiz('timur', t); par = b0 + .0 < t < e0 - .9
    human(c, 540, 1840, 1.98, TIMUR, yuz(K, 'timur', t, .7, oturur=1, t=t, turn=-.35 + .12 * sin(t * 2), look=(-.5, .55) if t < b1 - .2 else (0, 0), brow=-1.1, lid=.32, smile=-.6, egil=.02 * sin(t * 3) + .04 * m, bas=(0, 16 * vur + 10 * ease((t - b1) / .3), -.04), el=(SOL(-196, -226), (190, -350 - 60 * m, 'isaret', -.5 + .12 * sin(t * 8)) if par else (196, lerp(-420, -226, ease((t - .16) / .12)), 'yumruk', 0))))
    if t > b1: g = cairo.RadialGradient(540, 800, 250, 540, 900, 900); g.add_color_stop_rgba(0, .2, 0, 0, 0); g.add_color_stop_rgba(1, .1, 0, .05, .75 * ease((t - b1) / .3)); c.set_source(g); c.paint()
def yutkun(c, t, d, K):
    a = .35; don = ease((t - a) / .16) - ease((t - d + .62) / .16); fk = ease((t - d + .42) / .12); kam(c, lerp(540, 380, ease(t / d)), lerp(985, 1130, ease(t / d)), lerp(1, 1.42, ease(t / d))); otag(c, t); mizrakci(c, 90, 1190, .82, t); taht(c, 720, 1120, 1.12); human(c, 720, 1150, 1.16, TIMUR, dict(oturur=1, t=t, turn=-.6, look=(-.6, .75), brow=-1, lid=.34, blink=goz(t, .9), smile=-.8, el=((-196, -226 - 24 * abs(sin(t * 9)), 'yumruk', 0), SOL(196, -226))))
    tit = 5 * sin(t * 55) * (1 - fk); yut = max(0, sin((t - d + .95) * 14)) * (d - .95 < t < d - .72); human(c, 300 + tit, 1410, .98, HOCA, dict(turn=lerp(.6, -1, don), look=(lerp(.5, -.8, don), lerp(-.7, 0, don)) if fk < .1 else (.2, -.2), wide=1.4, lid=0, brow=1, smile=lerp(-.8, 1, fk), ter=t * 1.4 if fk < .1 else 0, yay=.07 * yut + .03 * sin(t * 40) * (1 - fk) - .06 * fk, bas=(0, 14 * yut, 0), blink=d - .72 < t < d - .60, el=((-60, -250, 'yumruk', 0), lerp_el((62, -250), (150, -480), fk, 'isaret' if fk > .3 else 'yumruk', .1))))
    if fk > .1: k = back(fk, 2.5); c.save(); c.translate(300, 505); c.scale(k, k); [flat(c, [(cos(q) * 74, sin(q) * 74 - 10), (cos(q + .09) * 118, sin(q + .09) * 118 - 10), (cos(q - .09) * 118, sin(q - .09) * 118 - 10)], '#ffe08a', path=poly) for q in np.arange(0, 6.2, .785)]; text(c, '!', 0, 42, 150, '#ffe08a', 14); c.restore()
def balon(c, b, ic):
    [ell(c, 800 + 46 * i if GEN else 860 - 26 * i, 860 - 52 * i if GEN else 720 - 62 * i, (15 + 9 * i) * min(1, b), (13 + 8 * i) * min(1, b), '#fffaf0', lw=6, shade=0) for i in range(3)]; c.save(); c.translate(1330 if GEN else 560, 640 if GEN else 350); c.scale(.05 + .95 * b, .05 + .95 * b); P = [(-430, 20), (-400, -130), (-270, -190), (-120, -240), (60, -228), (220, -238), (370, -160), (440, -30), (410, 120), (270, 190), (90, 215), (-90, 210), (-270, 196), (-390, 130)]; shape(c, P, '#fffaf0', lw=9, shade=.07); ic(); c.restore()
def yok(c, t, d, K):
    by, ey, ba = K.b('yok'), K.e('yok'), K.b('agliyor'); L = ey - by; b1 = by + L * .28; b2 = by + L * .62; kam(c, 860 if GEN else 540, 960, 1 + .05 * ease(t / d)); c.save(); c.translate(540, 960); c.scale(-1.35, 1.35); c.translate(-540, -930); otag(c, t); c.restore(); m, _ = K.agiz('hoca', t); w = sin(t * 5); s_ = .02 * sin(t * 4); uz_ = t > ba
    hay = sin((t - by) * 15) * (t < by + .55); human(c, 540, 1960, 1.78, HOCA, yuz(K, 'hoca', t, .4, turn=.35 + .35 * hay if not uz_ else -.2, look=(.45 + .3 * hay, -.4) if not uz_ else (0, -.8), brow=.8 if t < b2 else .4, tek=1 if t > b2 and m < .15 else 0, lid=.05 if not uz_ else .4, smile=.8 if not uz_ else -.8, egil=s_, el=((-205, -400 - 50 * m, 'acik', -.35), (165, -395 - 45 * m, 'isaret' if b1 < t < ba else 'acik', .12 + .1 * sin(t * 7))) if not uz_ else ((-60, -400 - 12 * m, 'acik', .5), (150, -430 - 40 * m, 'acik', .3 + .2 * sin(t * 5)))))
    if t > b1:
        def ic():
            if uz_:
                c.save(); cr(c, [(-420, 20), (-392, -124), (-262, -182), (-116, -231), (60, -219), (216, -229), (361, -153), (430, -28), (400, 114), (263, 181), (88, 206), (-88, 201), (-262, 187), (-380, 124)]); c.clip(); c.set_source_rgb(*col('#2d3e66')); c.paint(); disc(c, 270, -120, 48, '#fff3c4'); disc(c, 250, -130, 44, '#2d3e66'); [yildiz(c, a, b, 9 + 3 * sin(t * 6 + a), 0) for a, b in ((-250, -120), (-60, -170), (120, -140), (-330, -30))]; flat(c, [(-460, 130), (460, 130), (460, 240), (-460, 240)], '#5f7f4a', path=poly); fil(c, -110, 165, .52, dict(t=t, sapka=1, kulak=.05 * w, yas=t, lid=.55, look=(.3, .6), brow=1, basr=.14, m=.4 * abs(sin(t * 6)), hortum=[(80, 60), (120, 160), (110, 250), (150, 300)])); ev(c, 270, 165, .62, renk='#8f86a0'); human(c, 270, 172, .3, KEL, dict(golge=0, turn=-.5, look=(-.6, 0), lid=.5, brow=-.6, wide=.6, smile=-1, el=((-100, -560, 'acik', .6), (100, -560, 'acik', -.6)), elonde=1)); c.restore(); return
            u = back((t - b2) / .3) if t > b2 else 0; fil(c, -190 * u - 10 * (1 - u), 165, .5, dict(t=t, sapka=1, kulak=.14 * w * u, look=(.8, 0), lid=.2 if u else .5, brow=1 if not u else .4, yas=0 if u else t, basr=.12 * (1 - u), hortum=[(96, 30), (170, 60), (214, 0), (196, -70)] if u else [(80, 60), (120, 160), (110, 250), (150, 300)], bob=6 * abs(w) * bool(u)))
            if u: fil(c, 215 + 500 * (1 - u), 165, .47, dict(t=t, kulak=-.14 * w, look=(.8, 0), lid=.35, hortum=[(96, 30), (170, 60), (214, 0), (196, -70)], bob=6 * abs(w + .4)), -1, True); kalp(c, 10, -150 + 8 * w, max(.05, u) * (1 + .16 * abs(sin(t * 7))))
        balon(c, back((t - b1) / .3), ic)
def soru(c, t, d, K):
    b, e = K.b('yemek'), K.e('yemek'); m, _ = K.agiz('timur', t); kam(c, 540, 930, 1.05 + .08 * ease(t / d)); c.save(); c.translate(540, 700); c.scale(1.5, 1.5); c.translate(-540, -640); otag(c, t); c.restore(); taht(c, 540, 1800, 1.95)
    human(c, 540, 1840, 1.98, TIMUR, yuz(K, 'timur', t, .3, oturur=1, turn=-.3 + .08 * sin(t * 2), look=(-.5, .4), brow=-.2, tek=1, lid=.38, smile=-.3, egil=.03 * m - .02, el=(SOL(-196, -226), (150 + 10 * sin(t * 4), -470 - 20 * m, 'acik', -.3))))
def comert(c, t, d, K):
    b, e = K.b('comert'), K.e('comert'); m, _ = K.agiz('hoca', t); kam(c, 540, 960, 1 + .06 * ease(t / d)); c.save(); c.translate(540, 960); c.scale(-1.35, 1.35); c.translate(-540, -930); otag(c, t); c.restore(); hin = ease((t - e + .1) / .2); h, q = zip_(t, b - .28, 60, .3)
    human(c, 540, 1960, 1.78, HOCA, yuz(K, 'hoca', t, .4, turn=.3 - .3 * hin, look=(.4 - .9 * hin, -.3 * (1 - hin)), brow=.6 - .5 * hin, tek=1 if hin > .5 else 0, lid=.05 + .4 * hin, smile=1, zipla=h, yay=q, egil=-.03 * hin, el=(((-60, -330, 'acik', .7), (150, -430 - 40 * m, 'acik', .3 + .2 * sin(t * 6))) if t < e else ((-34 + 16 * sin(t * 16), -330, 'acik', .7), (34 - 16 * sin(t * 16), -330, 'acik', -.7)))))
def yalvar(c, t, d, K):
    b, e, b2, e2 = K.b('kacmayiz'), K.e('kacmayiz'), K.b('besle'), K.e('besle'); m, _ = K.agiz('hoca', t); mk, _ = K.agiz('koylu2', t); kam(c, 540, 965, 1 + .03 * t / d); yakin_fon(c, t, 1300); al = ease((t - e2 - .2) / .3); cek = ease((t - e2 - .65) / .25); sap = cek > .15
    human(c, 830, 1800, 1.42, HOCA, yuz(K, 'hoca', t, turn=-.6, look=(-.6, .3), brow=.5, tek=1 if t > e2 else 0, smile=1, lid=.15, el=(SOL(), (170, -450 - 40 * m, 'isaret', .1 + .12 * sin(t * 7))) if b2 - .2 < t < e2 + .3 else (SOL(-60, -290), SAG(60, -290))))
    for i, (D, kim, x, y, s, f) in enumerate(((SISKO, '-', 90, 1760, 1.05, 0), (KEL, 'koylu', 560, 1770, 1.05, .1), (KADIN, 'kadin', 420, 1800, 1.1, .2), (KOYLU2, 'koylu2', 235, 1850, 1.25, .05))):
        u = back((t - .1 - f) / .3); yy = y + 900 * (1 - u); DD = dict(D, hat='kel') if sap and i in (0, 3) else D; human(c, x, yy, s, DD, yuz(K, kim, t, i, golge=0, turn=.7, look=(.7, -.4) if t < e2 + .3 else ((-.1, -.95) if i in (0, 3) else (-.6, -.3)), wide=.6 + al, lid=.03, brow=1, smile=-.7 if t < b2 else .4 - 1.3 * al, m=.6 * (sap and i in (0, 3)), egil=.06 * sin(t * 8 + i) * (t < e + .1), el=((-30, -360 - 14 * mk, 'acik', .25), (34, -360 - 14 * mk, 'acik', -.25)) if t < e2 + .4 or i not in (0, 3) else ((-104, -640, 'acik', .9), (104, -640, 'acik', -.9)), elonde=1))
    [yildiz(c, 90 + 160 * k + 26 * cos(t * 6 + k), 1010 + 14 * sin(t * 6 + k * 2), 17, t * 3 + k) for k in range(4) if t < b2]
    if al > 0:      # iki hortum yukarıdan iner, takkeleri alır
        for sx, hx, hy, D, g in ((-1, 90, 990, SISKO, '#8f98a8'), (1, 235, 930, KOYLU2, '#a9a6b8')):
            ty = lerp(-250, hy, al) - 1300 * cek; bx = hx + (-240 if sx < 0 else 330); sap and (c.save(), c.translate(hx, ty + 60), c.scale(1.1, 1.1), shape(c, [(-96, 20), (-90, -50), (-46, -86), (0, -94), (48, -86), (92, -50), (98, 20), (0, 6)], D['hatc'], lw=7), c.restore()); boru(c, [(bx, -300 - 1300 * cek), (bx * .5 + hx * .5, ty - 420), (hx + sx * 30, ty - 160), (hx, ty)], [96, 78, 62, 48], g, 9)
def gul(c, t, d, K):
    b, e = K.b('tez'), K.e('tez'); pat = b - .95 if not UZ else b - 1.3; g = ease((t - pat) / .12) * (1 - ease((t - b + .05) / .1)); ha = abs(sin((t - pat) * 15)) * g; kam(c, 540, 930, 1.0 + .04 * t / d); c.save(); c.translate(540, 700); c.scale(1.5, 1.5); c.translate(-540, -640); otag(c, t); c.restore(); taht(c, 540, 1800, 1.95); m, _ = K.agiz('timur', t); sis = ease(t / max(.1, pat)) * (t < pat)
    human(c, 540, 1840, 1.98, TIMUR, yuz(K, 'timur', t, .7, oturur=1, t=t, turn=-.3 + .25 * g, look=(-.4, .5) if t < pat else (0, -.3), brow=.1 if t < pat else 1, tek=1 if t < pat else 0, lid=.3 if t < pat else .1, blink=g > .3, m=.55 * g + .5 * ha, mw=.7, smile=lerp(-.4, 1, ease((t - pat) / .1)), yay=.05 * ha - .03 * sis, egil=-.05 * g + .012 * sin(t * 30) * g, bas=(0, -16 * g + 22 * ha, -.08 * g), el=(((-120, -250 + 14 * ha, 'acik', .7), (120, -250 - 14 * ha, 'acik', -.7)) if g > .3 else (SOL(-196, -226), (214, -400 - 50 * m, 'isaret', .5)) if t > b - .1 else (SOL(-196, -226), (60, -470, 'yumruk', 0))), elonde=t < pat))
    if g > .3: [flat(c, [(540 + sx * (190 + 90 * u), 760 + 140 * u * u - 40 * u), (550 + sx * (190 + 90 * u), 785 + 140 * u * u - 40 * u), (540 + sx * (190 + 90 * u), 800 + 140 * u * u - 40 * u), (530 + sx * (190 + 90 * u), 785 + 140 * u * u - 40 * u)], '#7fd0ee', 1 - u) for sx in (-1, 1) for u in ((t * 2.2 + (sx > 0) * .5) % 1,)]
def koyfon(c, t, kirik=0, dy=-120): 
    gok(c, t); c.save(); c.translate(0, dy); daglar(c); tepe(c, 0, 1010, 46, .0042, '#a9c36a'); [kavak(c, x, 1100, .8, 6 * sin(t * 1.6 + x)) for x in cok((30, 1040), -330, 1430)]; tepe(c, 0, 1100, 24, .005, '#8bb257')
    (kirik_ev if kirik else lambda *a, **k: ev(*a, ot=1, **k))(c, 150, 1180, .8); (kirik_ev if kirik else lambda *a, **k: ev(*a, ot=1, **k))(c, 930, 1185, .8, renk='#f0d7ae'); [ev(c, x, 1182, .8, renk=q) for x, q in cok((), (-230, '#dfb583'), (1330, '#e7c595'))]; yol(c, 1190); flat(c, [(-200 - 1000 * GEN, 1900), (1400 + 900 * GEN, 1900), (1400 + 900 * GEN, 2300), (-200 - 1000 * GEN, 2300)], '#e3c186', path=poly); c.restore()
def mujde(c, t, d, K):
    e = K.e('mujde'); n = 3 if UZ else 2; ad = [e + .22 + (d - e - .3) / n * i for i in range(n)]; st = next((max(0, 1 - (t - a) * 4) for a in ad[::-1] if t >= a), 0); don = t > ad[0] - .02; kam(c, 540 + 14 * st * sin(t * 80), 985 + 26 * st * cos(t * 60), 1.04 + .06 * ease(t / d)); koyfon(c, t); G = [(DEDE, '-', 130, 1310, .8, 0), (SISKO, '-', 960, 1310, .8, 1.1), (KADIN, 'kadin', 320, 1370, .86, 2), (KOYLU2, 'koylu2', 790, 1375, .88, .6), (KEL, 'koylu', 550, 1410, .96, 0)]
    for i, (D, kim, x, y, s, f) in enumerate(G):
        if not don: a = sin(t * 9 + f); P = dict(turn=.6 * sin(t * 4.5 + f), look=(.3, -.2), brow=.8, smile=1, m=.5, mw=.9, el=((-140, -600 + 40 * a, 'acik', -.3), (140, -600 - 40 * a, 'acik', .3)), **sicra(t, 9, 120, f))
        else: P = dict(turn=.85, look=(.9, -.5), wide=1.6, lid=0, brow=1, smile=-.9, m=.25, mw=0, zipla=70 * st * (1 - st) * 4 * .8, yay=.08 * st, ter=t, el=((-90, -430, 'yumruk', 0), (90, -430, 'yumruk', 0)))
        human(c, x, y, s, D, yuz(K, kim, t, i * .6, **P))
    if not don: [disc(c, sar(i * 97 + 40 * sin(t * 3 + i), 1080, 0), (i * 211 + t * 420) % 1250, 9, ('#e2553d', '#ffe08a', '#7fd0ee', '#f27aa0')[i % 4]) for i in range(26)]
    else: k = ease((t - ad[0]) / .8); c.push_group(); fil(c, 1750 - 1050 * k, 1560, 1.5, dict(t=t, golge=0, kulak=.1 * sin(t * 5), hortum=[(96, 20), (190, -40), (260, -140), (300, -230)]), -1); g_ = c.pop_group(); c.set_source_rgba(.14, .07, .16, .5); c.mask(g_)
def cift(c, t, d, K):
    g = ease(t / .5); kam(c, 540, 985, lerp(1.25, 1.0, ease(t / .6))); koyfon(c, t, 1); w = sin(t * 5); b = K.b('neyaptin'); k1, k2 = abs(sin(t * 7)), abs(sin(t * 7 + 1)); c.save(); c.translate(0, -70)
    yu = ease((t - .5) / .4); T1 = hortum([(96, 20), (190, -80), (280, -200), (330, -170)], AGIZ, yu); fil(c, lerp(-200, 290, g), 1290, .72, dict(t=t, sapka=1, yuru=t * 12 if t < .5 else None, kulak=.2 * w, look=(.8, .1), lid=.35, sis=.9, m=.7 * k1 * yu, bob=7 * k1, hortum=T1, blink=goz(t))); fil(c, lerp(1290, 800, g), 1290, .68, dict(t=t, yuru=t * 12 if t < .5 else None, kulak=-.2 * w, look=(.8, .1), lid=.4, sis=.5, m=.7 * k2 * yu, bob=7 * k2, hortum=T1, blink=goz(t, 1)), -1, True)
    for sx, X, s in ((1, 290, .72), (-1, 800, .68)):
        if yu < .98 and t > .3: samandam(c, X + sx * (250 + T1[3][0]) * s, 1290 + (-430 + T1[3][1]) * s, .8 * (1 - .8 * yu), -.2 * sx)
    [kalp(c, 545 + 40 * sin(t * 2 + i * 2), 860 - 260 * ((t * .45 + i / 3) % 1), .5 + .5 * sin(pi * ((t * .45 + i / 3) % 1)), a=.2 * sin(t * 3 + i)) for i in range(3)]; c.restore()
    for i, (D, f) in enumerate(((KADIN, 0), (DEDE, 2.1), (SISKO, 4.2))): a = t * 3.4 + f; X = 540 + 620 * sin(a); yo = 1 if cos(a) > 0 else -1; human(c, X, 1345 + 30 * cos(a), .52, D, dict(yuru=t * 26, turn=.8, look=(.6, -.3), wide=1.4, lid=0, brow=1, m=.7, mw=.2, egil=.14, el=((-120, -620, 'acik', -.4), (120, -620, 'acik', .4))), yo)
    hx = lerp(1300, 925, back((t - .25) / .5, .7)); esek(c, hx, 1450, .72, dict(yuru=t * 9 if t < .75 else 0, blink=goz(t, 1.2))); human(c, hx - 6, 1368, .66, HOCA, yuz(K, 'hoca', t, golge=0, oturur=1, turn=-.5, look=(-.6, .1), smile=1, brow=.7, tek=1, el=(SOL(-80, -250), SOL(80, -250)))); m, _ = K.agiz('koylu', t); kx = lerp(-250, 190, ease((t - b + .55) / .45)); human(c, kx, 1455, .84, KEL, yuz(K, 'koylu', t, yuru=t * 26 if t < b - .1 else None, turn=.7, look=(.7, -.1), wide=1.3, lid=0, brow=1, egil=.06 + .05 * m, el=((-104, -620, 'acik', .7), (104, -620, 'acik', -.7)) if t < b + .7 else ((-160, -430 - 40 * m, 'acik', -.6), (170, -430 - 40 * m, 'acik', .6)), elonde=1))
def arkamda(c, t, d, K):
    e, bb, bs, es = K.e('arkamda'), K.b('bakiyor'), K.b('sever'), K.e('sever'); L = e - K.b('arkamda'); ut = ease((t - K.b('arkamda') - L * .45) / .3); kam(c, 540, 965, 1 + .04 * ease(t / d)); yakin_fon(c, t, 600); m, _ = K.agiz('hoca', t); u = ease((t - es - .05) / .3) if es < YOK else 0; ic = ease((t - es - .4) / .5) if es < YOK else 0; KZ = K.b('bakiyor') < YOK
    human(c, 70, 1650, 1.12, DEDE, yuz(K, '-', t, 1, turn=.4, look=(.1, .9 * ut), brow=.8, smile=-.8, bas=(0, 22 * ut, .05), lid=.3 * ut)); human(c, 560, 1680, 1.1, KADIN, yuz(K, 'kadin', t, 2, turn=.5, look=(.1, .9 * ut), brow=.8, smile=-.8, bas=(0, 24 * ut, .06), lid=.3 * ut, el=((-20, -330, 'yumruk', 0), (24, -330, 'yumruk', 0))))
    P2 = yuz(K, 'koylu2', t, .5, turn=.6, look=(.4, .7 * ut) if t < bb else (.6, 0), brow=.9, smile=-.6, wide=1.4 * u, bas=(0, 18 * ut * (t < bb), 0), el=((-20, -330, 'acik', 0), (110, -330, 'acik', 0))); human(c, 235, 1790, 1.3, KOYLU2, P2)
    if KZ: kazan(c, 385, 1500, 1.35, t, ic < .7)
    vv = ease((t - K.b('arkamda')) / .2); human(c, 850, 1810, 1.42, HOCA, yuz(K, 'hoca', t, turn=-.6 + (.6 * ut if t < e else 0), look=(-.6, 0), brow=.5, tek=1, smile=1, lid=.18, egil=-.02, el=((-190, -400 - 40 * m, 'acik', -.6) if t < bs - .1 else (-190, -300, 'isaret', -1.2), (190, -400 - 40 * m, 'acik', .6) if ut > .3 and t < e + .2 else SAG())))
    if u: q = lerp(1300, 380, u); boru(c, [(1400, 330), (900 + (1 - u) * 400, 420 + 20 * sin(t * 12)), (q + 130, 740), (q + 50, lerp(900, 1310, u))], [130, 104, 78, 56], '#a9a6b8', 9); [curve(c, [(a_ - 30, b_ - 60), (a_ + 34, b_ + 50)], 5, '#807d92') for a_, b_ in ((lerp(1400, 830, u), 470), (lerp(1400, 700, u), 560))]
def ders(c, t, d, K):
    b, e = K.b('ders'), K.e('ders'); of = e + .1; u = t - of; m, _ = K.agiz('hoca', t); kam(c, 540 + (10 * sin(t * 70) if 0 < u < .5 else 0), 975, 1.02); koyfon(c, t, 1); al = ease((t - of + .5) / .4) * (1 - ease(u / .08)); T = hortum([(96, 40), (170, 90), (220, 60), (270, 10)], [(90, 30), (150, -60), (90, -150), (150, -190)], al); T = T if u < 0 else [(96, 30), (190, 40), (290, 40), (390, 46)]
    fil(c, 250, 1270, .8, dict(t=t, sapka=1, kulak=.12 * sin(t * 5) - .4 * (0 < u < .6), look=(.8, .2), lid=.35, sis=.4 + 1.3 * al, hortum=T, brow=-.6 if al else .3, bob=5 * sin(t * 4), blink=goz(t)))
    for i, (D, x, y, s) in enumerate(((SISKO, 650, 1235, .6), (KADIN, 760, 1245, .62), (KOYLU2, 880, 1250, .64), (KEL, 985, 1262, .64))):
        uu = u - .05 * i
        if uu < 0: human(c, x, y, s, D, dict(turn=-.7, look=(-.8, -.3), wide=1 + al, lid=0, brow=1, smile=-.9, ter=t + i, blink=goz(t, i), yay=.05 * al, el=((-74, -330, 'yumruk', 0), (74, -330, 'yumruk', 0))))
        elif uu < .7: c.save(); c.translate(x + 1500 * uu * (1 + uu), y - 260 - 520 * uu + 500 * uu * uu); c.rotate(uu * 13); human(c, 0, 260, s, D, dict(golge=0, turn=0, wide=1.6, lid=0, brow=1, m=.8, mw=.1, el=((-160, -520, 'acik', -.7), (160, -520, 'acik', .7)))); c.restore()
    if 0 < u < .6: hiz_y = np.random.default_rng(int(t * 15)); [curve(c, [(560 + a, 940 + k), (760 + a, 930 + k * 1.3), (980 + a, 925 + k * 1.7)], 9, '#fff8e6') for k, a in zip(hiz_y.uniform(-90, 130, 7), hiz_y.uniform(-20, 260, 7))]
    human(c, 560, 1830, 1.18, HOCA, yuz(K, 'hoca', t, turn=.05 + .12 * sin(t * 3), look=(0, 0) if u < .1 else (.8, -.5), brow=.4, tek=1 if u < 0 else 0, smile=1, lid=.12, el=(SOL(-112, -238), (170, -470 - 36 * m, 'isaret', .1 + .15 * sin(t * 6)))))
def dur(c, t, d, K):
    b, e, bd, bf, ef = K.b('dur'), K.e('dur'), K.b('dogru'), K.b('fikra'), K.e('fikra'); kam(c, 540, 985, 1.03 + .05 * ease(t / d)); koyfon(c, t, 1); g0 = b - .5; tx = lerp(1500 + 500 * GEN, 760, ease((t - g0) / .35)); gl = ease((t - ef) / .15); m, _ = K.agiz('timur', t); mh, _ = K.agiz('hoca', t); lh = min(bd, bf) - .12; ha = abs(sin(t * 14)) * gl; ir, w = irkil(t, g0 + .2); q1 = back((t - b - .35) / .25) if t > b + .35 else 0; q2 = back((t - lh) / .25) if t > lh else 0
    if q1: levha(c, tx + 132, 1010 - 30 * q1 + 14 * ha, .92 * q1, '1402', .08 * sin(t * 5))
    if q2: levha(c, 178, 1020 - 30 * q2 + 14 * ha, .92 * q2, '1284', -.08 * sin(t * 5))
    human(c, tx, 1420, 1.0, TIMUR, yuz(K, 'timur', t, .5, t=t, yuru=t * 24 if t < g0 + .35 else None, turn=-.65, look=(-.7, 0) if m > .03 or t < lh else (-.5, -.2), brow=-.5 * (1 - gl) + gl, lid=.2, wide=.5 * (t > lh), smile=lerp(-.5, 1, gl), m=.8 * ha, egil=-.16 if t < g0 + .35 else 0, yay=.05 * ha, blink=gl > .5, el=((-175, -430 - 40 * m, 'isaret', -.5) if t < e else (-130, -300, 'yumruk', 0), (165, -480 + 14 * ha, 'yumruk', 0)))); toz(c, tx + 130, 1420, (t - g0 - .3) / .7, 1, 7, 3)
    human(c, 310, 1420, 1.0, HOCA, yuz(K, 'hoca', t, turn=.6 if t < lh else .35, look=(.7, -.2), wide=w * (t < lh), lid=.1, brow=.7, smile=1, yay=ir + .05 * ha, m=.8 * ha, blink=gl > .5, el=((-175, -480 + 14 * ha, 'yumruk', 0) if t > lh else SOL(), (165, -400 - 40 * mh, 'acik', .5) if mh > .03 or gl else SAG())))
def son(c, t, d, K):
    e = K.e('son'); m, _ = K.agiz('hoca', t); kam(c, 540, 960, 1 + .04 * t / d); yakin_fon(c, t, 900); L = e - K.b('son'); u = (t - K.b('son')) / L; s1 = u < .5; g = t > e + .42; ir = ease((t - e - .02) / .38); cl_ = ease((t - d + .28) / .2); w = sin(t * 4)
    c.save(); c.translate(1010, 1500); fil(c, 0, 0, 1.1, dict(t=t, golge=0, kulak=.16 * w, look=(.6, .2), lid=.35, bob=5 * abs(w), hortum=[(96, 40), (170, 90), (190, 170), (150, 220)]), -1, True); c.restore(); fil(c, 60, 1500, 1.1, dict(t=t, golge=0, sapka=1, kulak=-.16 * w, look=(.6, .2), lid=.35, bob=5 * abs(w + .3), hortum=[(96, 40), (170, 90), (190, 170), (150, 220)]))
    human(c, 540, 1840, 1.62, HOCA, yuz(K, 'hoca', t, turn=(-.35 if s1 else .35) * (0 < u < 1), look=(0, 0), brow=.7, tek=1 if g else 0, smile=1, lid=.1, blink=e + .55 < t < e + .85, egil=(.04 if s1 else -.04) * (0 < u < 1), el=((-190, -400 - 50 * m, 'acik', -.5) if s1 or u > 1 else SOL(), (190, -400 - 50 * m, 'acik', .5) if not s1 or u > 1 else SAG())))
    if ir > 0: r = lerp(1300, 330, ir) * (1 - cl_); c.identity_matrix(); c.rectangle(0, 0, W, H); c.arc(965 if GEN else 545, 470 if GEN else 1010, max(.1, r), 0, 2 * pi); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(.06, .03, .06); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
F = dict(soru=soru, comert=comert, yalvar=yalvar, kis=kis, corbabasi=corbabasi, alay=alay, dam=dam, kovala=kovala, meydan=meydan, bahce=bahce, kapi=kapi, soz=soz, yuru=yuru, sessiz=sessiz, geldik=geldik, timur=timur, yutkun=yutkun, yok=yok, gul=gul, mujde=mujde, cift=cift, arkamda=arkamda, ders=ders, dur=dur, son=son)
# ---------------------------------------------------------------- yazılar
def bol(s, n=27):
    from itertools import combinations
    w = s.split()
    for k in range(1, 5):
        B = [(max(map(len, R)), R) for q in combinations(range(1, len(w)), k - 1) for q in ((0,) + q + (len(w),),) for R in ([' '.join(w[a:b]) for a, b in zip(q, q[1:])],) if max(map(len, R)) <= n]
        if B: return min(B)[1]
def yazi(c, ad, t, K):
    c.identity_matrix()
    if ad == 'dam':
        if GEN:
            text(c, 'DİVAN DEFTERİ', 960, 84, 34, '#ffe08a', 6)
            for j, l in enumerate(('Hocam yetiş,', "Timur'un fili evimi yiyor!")): u = back((t - .12 - .3 * j) / .22); u > 0 and text(c, l, 960, 900 + 104 * j, 92 * u, '#ffe08a' if j else '#fff8e6', 20)
            return
        text(c, 'DİVAN DEFTERİ', 540, 150, 34, '#ffe08a', 6)
        for j, l in enumerate(bol(DY['kanca'][3], 18)): u = back((t - .12 - .22 * j) / .22); u > 0 and text(c, l, 540, 1500 + 100 * j, 88 * u, '#ffe08a' if j else '#fff8e6', 20)
        return
    if ad == 'son' and t > K.e('son') + .05: return
    c.save(); c.select_font_face('Inter Display', 0, 1); c.set_font_size(27); c.move_to(60, 84 if GEN else 140); c.set_source_rgba(1, .97, .9, .55); c.show_text('DİVAN DEFTERİ'); c.restore()
    for a, (b, e) in K.L.items():
        if b - .06 <= t < e + .22: R = bol(DY[a][3], 45 if GEN else 27); [text(c, l, W / 2, (985 if GEN else 1560) + 70 * (j - (len(R) - 1) / 2), 56, '#fff8e6', 14) for j, l in enumerate(R)]
def kagit():
    """sabit, yumuşak kâğıt dokusu + köşe karartma (her karede değişmez: dosya küçük kalır)"""
    r = np.random.default_rng(1); g = np.repeat(np.repeat(r.normal(0, 1, (H // 2, W // 2)), 2, 0), 2, 1); yy, xx = np.mgrid[0:H, 0:W]; v = np.clip(((xx - W / 2) / (1351 if GEN else 760)) ** 2 + ((yy - H / 2) / (748 if GEN else 1330)) ** 2 - .55, 0, 1) * 60; a = np.clip(8 + g * 4.5 + v, 0, 90).astype(np.uint32); return np.ascontiguousarray((a << 24) | ((a * 40 // 255) << 16) | ((a * 16 // 255) << 8) | (a * 30 // 255)).astype(np.uint32)
def kare(p, K, t, tex):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_GOOD); frame(t); KADRAJ[:] = YK[p['ad']]; c.save(); F[p['ad']](c, t, p['d'], K); c.restore(); k = tex; c.identity_matrix(); c.set_source_surface(cairo.ImageSurface.create_for_data(memoryview(k), cairo.FORMAT_ARGB32, W, H, W * 4)); c.paint(); yazi(c, p['ad'], t, K); return s
def efekt(O, T):
    Y, V, St = [], [], []
    for p in O:
        n, a, d, K = p['ad'], p['bas'], p['d'], Oyun(p); St += [round(a + K.b(x), 3) for x in p['s']]
        y = lambda f, u, w, db, *r: Y.append([f, round(a + max(0, u), 3), round(a + min(d, w), 3), db, *r]); v = lambda f, u, db: 0 <= a + u < T - .1 and V.append([f, round(a + u, 3), db])
        ic = n in ('timur', 'yutkun', 'yok', 'gul', 'soru', 'comert'); y('ates' if ic else 'kus1' if n in ('meydan', 'bahce', 'soz', 'corbabasi', 'mujde', 'son') else 'kus2', 0, d, -38)
        if n == 'dam': e = K.e('kanca'); v('citir2', .02, -20); v('gecis2', .28, -19); v('vurus', .32, -20); y('citir', 1.05, e - .3, -30, 3); v('pop', e - .13, -14); v('gecis', e + .1, -21); v('pop', e + .45, -19); v('fil', e + .55, -19)
        if n == 'kovala': y('kosma', 0, d, -24, 1); v('fil', .25, -18); v('ses_imdat', .12, -13)
        if n == 'kis': e = K.e('kis'); v('gecis', .1, -24); y('kosma', 0, .5, -30, 1); [v('gecis2', K.b('kis') + .1 + .42 * i, -25) for i in range(3)]; v('pop', e + .25, -18); v('gecis2', e + .6, -15); v('vurus', e + .7, -13); v('hayret', e + .8, -25)
        if n == 'meydan': g = K.b('ama') - .95; y('kosma', g - .15, g + .55, -25, 1); v('gicirti', .1, -31); v('pop', g + .32, -12); v('hayret', g + .3, -25)
        if n == 'kapi': e = K.e('kapi'); [v('vurus', .3 + .31 * i, -30) for i in range(4)]; v('gecis', e + .15, -20); v('gecis2', e + .55, -17); v('pop', e + .92, -17)
        if n == 'soz': y('kalabalik', K.e('arkanda') - .8, K.e('arkanda') + .5, -29); K.b('soz') < YOK and y('kalabalik', K.b('soz') + .4, d, -30, 3); v('vurus', K.e('arkanda') - .3, -28)
        if n == 'yuru': y('adim', 0, d, -32); [(v('pop', K.e(q) + .1, -20), v('cizgikos', K.e(q) + .28, -17)) for q in ('corba', 'karis', 'esegim') if K.e(q) < YOK]
        if n == 'sessiz': y('adim', 0, d, -31); y('yaprak', 0, d, -32)
        if n == 'geldik': e1, e2 = K.e('geldik'), K.e('gitmis'); y('yaprak', e1 + .2, K.b('gitmis') + .2, -27); y('circi', e1 + .35, K.b('gitmis'), -30); v('gecis', e1 + .14, -23); v('pop', e1 + 1.0, -25); v('pop', e1 + 1.22, -25); v('gecis2', e2 + .22, -17); v('gecis', e2 + .46, -15); v('vurus', e2 + .64, -14)
        if n == 'corbabasi': e = K.e('tuz'); y('ates', 0, d, -30); y('kabarcik', 0, d, -36); v('sicrama', e + .35, -25); v('sicrama2', e + .75, -25)
        if n == 'timur': v('vurus', .28, -9); v('davulcift', .3, -19); K.b('vay') < YOK and v('vurus', K.b('vay') - .12, -19)
        if n == 'yutkun': v('gecis', .3, -26); v('pop', d - .85, -21); v('pop', d - .40, -11); v('trombon', .02, -28) if UZ else 0
        if n == 'yok': b, e = K.b('yok'), K.e('yok'); v('pop', b + (e - b) * .28, -18); v('pop', b + (e - b) * .62, -16); K.b('agliyor') < YOK and (y('circi', K.b('agliyor'), d, -32), v('fil', K.b('agliyor') + .3, -27))
        if n == 'gul': v('ses_kahkaha', K.b('tez') - (1.3 if UZ else .95), -8); v('davulcift', K.e('tez') - .1, -19)
        if n == 'alay': [v('davulcift', .15 + .87 * i, -15) for i in range(5)]; v('fil', .9, -17); v('esek', 2.2, -24); y('adim', 0, d, -30)
        if n == 'mujde': e = K.e('mujde'); m = 3 if UZ else 2; y('kalabalik', 0, e + .1, -25); [v('vurus', e + .22 + (d - e - .3) / m * i, -9 + i) for i in range(m)]; v('hayret', e + .5, -22)
        if n == 'cift': v('fil', .1, -14); y('citir', .5, d, -30, 3); y('kosma', 0, d, -30, 1); v('hayret', .3, -23); v('esek', .8, -27)
        if n == 'arkamda': es = K.e('sever'); v('gecis', K.e('arkamda') - 1.1, -28); es < YOK and (v('gecis2', es + .05, -18), v('sicrama', es + .32, -19), y('kabarcik', es + .35, d, -24))
        if n == 'ders': e = K.e('ders'); v('gecis', e - .3, -24); v('fil', e + .06, -11); v('gecis2', e + .08, -14); v('hayret', e + .15, -20); v('cizgikos', e + .2, -19)
        if n == 'comert': v('pop', K.b('comert') - .26, -22); v('pop', K.e('comert') + .05, -20)
        if n == 'yalvar': [v('pop', .12 + f, -19) for f in (0, .06, .12, .2)]; e = K.e('besle'); v('gecis2', e + .25, -17); v('pop', e + .68, -13); v('fil', e + .8, -16); v('hayret', e + .75, -22)
        if n == 'dur': v('kosma', K.b('dur') - .5, -18); v('pop', K.b('dur') + .35, -20); v('pop', min(K.b('dogru'), K.b('fikra')) - .1, -20); v('ses_gulus', K.e('fikra') + .02, -12)
        if n == 'son': v('fil', K.e('son') + .1, -24); v('pop', K.e('son') + .55, -17); v('davulcift', d - .5, -14)
    return dict(esik=1e-6, yumusat=.09, satir=St, muzik=-13, yatak=Y, vurus=V)
def ana():
    O, T = planla(); Q = {p['ad']: p for p in O}; cmd = sys.argv[3]
    if cmd == 'plan': [print(p['ad'], p['bas'], p['d'], p['s']) for p in O]; print('TOPLAM', round(T, 2)); return
    if cmd == 'efekt':
        os.makedirs(f'{IP}/s_{TUR}', exist_ok=True); [np.save(f'{IP}/s_{TUR}/{i:03d}.npy', ses(a)) for i, a in enumerate(a for p in O for a in p['s'])]; json.dump(efekt(O, T), open(sys.argv[4], 'w'), indent=1); open(sys.argv[5], 'w').write('\n'.join(DY[a][3] for p in O for a in p['s'] if a != 'kanca') + '\n'); open(f'{IP}/{TUR}.txt', 'w').write(''.join(f"file '{TUR}_{p['ad']}.mp4'\n" for p in O)); print('toplam', round(T, 3)); return
    if cmd == 'kare': p = Q[sys.argv[4]]; t = float(sys.argv[5]); t = t if t >= 0 else p['d'] + t; kare(p, Oyun(p), t, kagit()).write_to_png(sys.argv[6]); return
    tex = kagit()
    for n in sys.argv[4:]:
        p = Q[n]; K = Oyun(p); N = int(round(p['d'] * FPS)); ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr0', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'eq=saturation=1.05:contrast=1.02', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-threads', '1', '-pix_fmt', 'yuv420p', f'{IP}/{TUR}_{n}.mp4'], stdin=subprocess.PIPE)
        for i in range(N): ff.stdin.write(bytes(kare(p, K, i / FPS, tex).get_data()))
        ff.stdin.close(); ff.wait(); print(n, N, flush=True)
if __name__ == '__main__': ana()
