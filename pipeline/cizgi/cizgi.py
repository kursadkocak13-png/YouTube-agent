# cizgi.py — Divan Defteri 2B çizgi film motoru (pycairo): kalın mürekkep kontur, düz renk + tek gölge, el çizimi titremesi.
# Karakterler tamamen kodla çizilir (özgün). Koordinat: karakterin ayağı (0,0), yukarı negatif, boy ~640.
import cairo, math, numpy as np
from math import sin, cos, pi, hypot
W, H = 1080, 1920
INK = (.13, .085, .10)
_J = np.random.default_rng(7).normal(0, 1, (4, 512, 64, 2))
class S: n = 0; b = 0            # şekil sayacı, titreme karesi (8 kare/sn, 3 varyant)
def frame(t): S.n = 0; S.b = int(t * 8) % 3
def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def col(c): return hexc(c) if isinstance(c, str) else c
def mix(a, b, u): a, b = col(a), col(b); return tuple(x + (y - x) * u for x, y in zip(a, b))
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = cl(x); return x * x * (3 - 2 * x)
def back(x, k=1.9): x = cl(x) - 1; return 1 + (k + 1) * x ** 3 + k * x * x          # taşıp oturma
def lerp(a, b, u): return a + (b - a) * u
def cr(c, P, closed=True, ten=6.):
    n = len(P); g = (lambda i: P[i % n]) if closed else (lambda i: P[max(0, min(n - 1, i))]); c.move_to(*P[0])
    for i in range(n if closed else n - 1):
        a, b, d, e = g(i - 1), g(i), g(i + 1), g(i + 2)
        c.curve_to(b[0] + (d[0] - a[0]) / ten, b[1] + (d[1] - a[1]) / ten, d[0] - (e[0] - b[0]) / ten, d[1] - (e[1] - b[1]) / ten, *d)
    if closed: c.close_path()
def jit(P, a):
    S.n += 1; J = _J[S.b, S.n % 512]; return [(x + J[i % 64][0] * a, y + J[i % 64][1] * a) for i, (x, y) in enumerate(P)]
def poly(c, P):
    c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path()
def shape(c, P, fill, lw=7, shade=.17, sd=(-16, -14), j=1.1, path=cr, line=INK, ac=None):
    """kapalı şekil: dolgu + kaydırılmış tek gölge + kalın-ince kontur"""
    P = jit(P, j)
    if fill is not None:
        path(c, P); c.set_source_rgb(*col(fill)); c.fill()
        if shade:
            c.save(); path(c, P); c.clip(); path(c, [(x + sd[0], y + sd[1]) for x, y in P]); c.rectangle(-9000, -9000, 18000, 18000); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(.16, .05, .25, shade); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
    if lw:
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col(line))
        op = ac or path; path_ = lambda Q: op(c, Q)
        path_(P); c.set_line_width(lw); c.stroke(); path_([(x + lw * .22, y + lw * .28) for x, y in P]); c.set_line_width(lw * .7); c.stroke()
def ell(c, x, y, rx, ry, fill, rot=0, n=12, **k):
    k.setdefault('j', min(1.1, min(rx, ry) / 28))
    shape(c, [(x + rx * cos(a) * cos(rot) - ry * sin(a) * sin(rot), y + rx * cos(a) * sin(rot) + ry * sin(a) * cos(rot)) for a in (2 * pi * i / n for i in range(n))], fill, **k)
def curve(c, P, lw=6, line=INK, j=.8):
    cr(c, jit(P, j), False); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(lw); c.set_source_rgb(*col(line)); c.stroke()
def samp(P, m=10):
    n = len(P); O = []
    for i in range(n - 1):
        a, b, d, e = P[max(0, i - 1)], P[i], P[i + 1], P[min(n - 1, i + 2)]
        for k in range(m):
            u = k / m; O.append(tuple(.5 * (2 * b[q] + (d[q] - a[q]) * u + (2 * a[q] - 5 * b[q] + 4 * d[q] - e[q]) * u * u + (3 * b[q] - a[q] - 3 * d[q] + e[q]) * u ** 3) for q in (0, 1)))
    return O + [P[-1]]
def limb(c, P, R, fill, cap=1, acik=True, **k):
    """merkez çizgisi P, yarıçaplar R olan tüp"""
    Q = samp(P); n = len(Q); r = np.interp(np.linspace(0, len(R) - 1, n), range(len(R)), R); A, B = [], []
    for i, (x, y) in enumerate(Q):
        a, b = Q[max(0, i - 1)], Q[min(n - 1, i + 1)]; d = hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d; A.append((x + nx * r[i], y + ny * r[i])); B.append((x - nx * r[i], y - ny * r[i]))
    if cap:
        x, y = Q[-1]; a = math.atan2(A[-1][1] - y, A[-1][0] - x); ux, uy = cos(a - pi / 2) * r[-1] * cap, sin(a - pi / 2) * r[-1] * cap; vx, vy = cos(a) * r[-1], sin(a) * r[-1]; A += [(x + vx * cos(pi * i / 9) + ux * sin(pi * i / 9), y + vy * cos(pi * i / 9) + uy * sin(pi * i / 9)) for i in range(1, 9)]
    O = A + B[::-1]; m = len(O); x, y = Q[0]; a = math.atan2(B[0][1] - y, B[0][0] - x); O += [(x + r[0] * cos(a - pi * i / 8), y + r[0] * sin(a - pi * i / 8)) for i in range(1, 8)] if acik else []
    def ac(c, Z):          # başlangıç ucu konturu açık: gövdeyle kaynaşır
        c.move_to(*Z[1]); [c.line_to(*q) for q in Z[2:m - 1]]
    k.setdefault('j', .3); shape(c, O, fill, path=poly, ac=ac if acik else None, **k); return Q
def boru(c, P, R, fill, lw=7, shade=.17, sd=(-10, -12), acik=0):
    """daire birleşimiyle tüp: dirsek gibi sert kıvrımda kendini kesmez. acik: baştan konturu çizilmeyecek uzunluk"""
    S.n += 1; Q = samp(P, max(14, int(sum(hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(P, P[1:])) / (len(P) - 1) / 6))); r_ = np.interp(np.linspace(0, len(R) - 1, len(Q)), range(len(R)), R); L = 0
    def un(k, a=0, dx=0, dy=0):
        for (x, y), q in list(zip(Q, r_))[a:]: c.new_sub_path(); c.arc(x + dx, y + dy, q + k, 0, 2 * pi)
    a = 0
    for i in range(1, len(Q)):
        L += hypot(Q[i][0] - Q[i - 1][0], Q[i][1] - Q[i - 1][1]); a = i
        if L >= acik: break
    a = a if acik else 0; un(lw * .55, a, lw * .1, lw * .14); c.set_source_rgb(*INK); c.fill(); un(-lw * .4); c.set_source_rgb(*col(fill)); c.fill()
    if shade: c.save(); un(-lw * .4); c.clip(); c.push_group(); c.set_source_rgba(.16, .05, .25, shade); c.paint(); c.set_operator(cairo.OPERATOR_DEST_OUT); un(0, 0, *sd); c.set_source_rgba(0, 0, 0, 1); c.fill(); c.pop_group_to_source(); c.paint(); c.restore()
def flat(c, P, fill, a=1, path=cr): path(c, P); c.set_source_rgba(*col(fill), a); c.fill()
def disc(c, x, y, r, fill, a=1, ry=None): c.save(); c.translate(x, y); c.scale(r, ry or r); c.arc(0, 0, 1, 0, 2 * pi); c.restore(); c.set_source_rgba(*col(fill), a); c.fill()
def text(c, s, x, y, size, fill, lw=10, font='Inter Display', bold=True):
    c.select_font_face(font, 0, 1 if bold else 0); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - e.x_advance / 2, y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if lw: c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke_preserve()
    c.set_source_rgb(*col(fill)); c.fill()
# ---------------------------------------------------------------- yüz ve insan
def eye(c, x, y, rx, ry, look, lid, skin):
    if lid > .93: curve(c, [(x - rx, y + 3), (x, y + 11), (x + rx, y + 3)], 7); return
    ell(c, x, y, rx, ry, '#fffaf0', lw=0, shade=0, j=.4); c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * pi); c.restore(); c.save(); c.clip()
    px, py = x + look[0] * rx * .48, y + look[1] * ry * .42; disc(c, px, py, 12.5, INK); disc(c, px - 4, py - 5, 4.2, '#ffffff')
    if lid > .02: c.rectangle(x - 60, y - ry - 6, 120, 2 * ry * lid + 6); c.set_source_rgb(*mix(skin, '#7a3b2a', .28)); c.fill(); c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(x - 60, y - ry + 2 * ry * lid); c.line_to(x + 60, y - ry + 2 * ry * lid); c.stroke()
    c.restore(); ell(c, x, y, rx, ry, None, lw=5, j=.4)
def head(c, D, P):
    R = 95; sk = D['skin']; tu = P.get('turn', .5); fx = tu * 36; m = cl(P.get('m', 0)); br = P.get('brow', 0); sm = P.get('smile', .5); hr = D.get('hair', '#f4efe6'); lk = P.get('look', (0, 0)); lid = P.get('lid', D.get('lid', .12)); hat = D['hat']
    if hat == 'yazma': shape(c, [(-118, -40), (-60, -122), (40, -124), (112, -50), (122, 60), (86, 150), (0, 172), (-92, 150), (-128, 60)], D['hatc'])
    for sx in (-1, 1):
        if sx * tu < .75 and hat != 'yazma': ell(c, sx * 93 - fx * .25, 12, 17, 25, sk, lw=6)
    shape(c, [(R * 1.0 * cos(a) + (fx * .10), R * (1.06 if sin(a) > 0 else 1.0) * sin(a)) for a in (2 * pi * i / 12 for i in range(12))], sk)
    b = D.get('beard'); dy = m * 16
    if b == 'dolgun': shape(c, [(-94, 6), (-72, 26), (-52 + fx * .4, 44), (fx, 40), (56 + fx * .4, 44), (76, 26), (96, 6), (102, 70), (84, 128 + dy), (44, 172 + dy), (fx * .5 + 6, 196 + dy), (-40, 176 + dy), (-82, 130 + dy), (-101, 70)], hr)
    elif b == 'sivri': shape(c, [(-92, 20), (-70, 48), (-44 + fx * .4, 58), (fx, 46), (48 + fx * .4, 58), (74, 48), (94, 20), (84, 86), (48, 122 + dy), (fx * .6 + 4, 188 + dy), (-34, 122 + dy), (-80, 86)], hr)
    disc(c, fx * 1.1 - 56, 34, 19, '#e8553a', .24); disc(c, fx * 1.1 + 58, 34, 19, '#e8553a', .24)
    ex = 35
    for sx in (-1, 1): eye(c, fx + sx * ex, -8, 25 * (1 - .22 * max(0, sx * tu)), 32 + 5 * P.get('wide', 0), lk, 1 if P.get('blink') else lid, sk)
    if D.get('lash'): [curve(c, [(fx + sx * (ex + 20), -26), (fx + sx * (ex + 36), -38)], 6) for sx in (-1, 1)]
    for sx in (-1, 1):       # br: + kalkık/şaşkın, - çatık
        x, y = fx + sx * ex, -52 - 12 * max(0, br) + 9 * max(0, -br) - (12 if P.get('tek') == sx else 0); i = -13 * br if br > 0 else -24 * br
        limb(c, [(x - sx * 26, y + (i if br < 0 else -4 - 9 * br)), (x, y - 6), (x + sx * 28, y + 7 - (6 if br < 0 else 0))], [D.get('bw', 9) - 3, D.get('bw', 9), 4], D.get('browc', hr), lw=5, shade=0, acik=False)
    mx, my = fx * 1.15, 72
    if m > .06:
        w = 22 + 16 * P.get('mw', .5) + 6 * m; h = 7 + 32 * m; Q = [(mx - w, my - 2), (mx - w * .5, my - 7), (mx + w * .5, my - 7), (mx + w, my - 2), (mx + w * .62, my + h * .8), (mx, my + h), (mx - w * .62, my + h * .8)]
        flat(c, Q, '#5b1420'); c.save(); cr(c, Q); c.clip(); disc(c, mx + 2, my + h + 4, w * .62, '#e5675f', 1, h * .62)
        if m > .25: c.rectangle(mx - w, my - 12, 2 * w, 13 + 3 * m); c.set_source_rgb(1, .98, .93); c.fill()
        c.restore(); shape(c, Q, None, lw=6, j=.5)
    else: curve(c, [(mx - 30, my - 4 * sm), (mx, my + 13 * sm), (mx + 32, my - 6 * sm)], 7)
    if D.get('biyik'):
        g = D.get('biyikc', hr); q = 1 if D['biyik'] == 'kalin' else .72; u = P.get('m', 0) * 5
        for sx in (-1, 1): shape(c, [(fx * 1.35, 44), (fx * 1.2 + sx * 30 * q, 42 - u), (fx + sx * 64 * q, 58 - u), (fx + sx * 90 * q, 48 - (26 if D['biyik'] == 'kalin' and D.get('burma') else -10)), (fx + sx * 58 * q, 76 - u), (fx * 1.2 + sx * 22 * q, 66)], g, lw=5, shade=.1, sd=(-6, -5))
    ns = D.get('nose', 1); shape(c, [(fx * 1.5 - 12 * ns, 4), (fx * 1.5 + 12 * ns, 4), (fx * 1.62 + 27 * ns, 28 + 6 * ns), (fx * 1.6 + 12 * ns, 46 + 5 * ns), (fx * 1.6 - 13 * ns, 46 + 5 * ns), (fx * 1.55 - 26 * ns, 28 + 6 * ns)], mix(sk, '#e2603f', .22), lw=6, shade=.12, sd=(-7, -6))
    c.save(); c.translate(0, -20)      # --- başlık
    if hat == 'hoca':
        shape(c, [(-30, -190), (0, -252), (36, -190)], '#c23b2c'); shape(c, [(-112, -62), (-150, -110), (-138, -168), (-70, -206), (0, -214), (74, -206), (140, -168), (152, -110), (114, -62), (52, -50), (0, -46), (-52, -50)], '#fbf6ea', sd=(-24, -20))
        for k in ([(-140, -92), (-60, -112), (30, -104), (118, -70)], [(-143, -138), (-50, -160), (40, -142), (140, -92)], [(-104, -188), (-10, -196), (70, -180), (142, -138)]): curve(c, k, 4.5, mix('#fbf6ea', INK, .45))
    elif hat == 'sarik':
        ell(c, 0, -118, 62, 46, D.get('hatc2', '#b5432f')); shape(c, [(-108, -58), (-122, -92), (-92, -122), (0, -130), (94, -122), (124, -90), (108, -56), (0, -46)], D['hatc'])
        for k in ([(-116, -84), (-20, -104), (92, -66)], [(-88, -120), (20, -122), (118, -88)]): curve(c, k, 4.5, mix(D['hatc'], INK, .5))
    elif hat == 'kel': [curve(c, [(k * 9, -72), (k * 16, -100), (k * 26, -112 + 5 * abs(k))], 5, D.get('hair', '#3a241a')) for k in (-1, 0, 1)]
    elif hat == 'takke': shape(c, [(-96, -46), (-90, -104), (-46, -140), (0, -148), (48, -140), (92, -104), (98, -46), (0, -62)], D['hatc']); curve(c, [(-94, -74), (0, -92), (96, -74)], 5, D.get('hatc2', '#f0d9a0'))
    elif hat == 'yazma': shape(c, [(-104, -8), (-92, -70), (-40, -104), (30, -106), (92, -72), (104, -10), (112, -60), (70, -128), (0, -142), (-78, -128), (-118, -60)], D['hatc']); [disc(c, x, y, 6, D.get('hatc2', '#f6e3a1')) for x, y in ((-84, -98), (-36, -122), (18, -124), (70, -104))]
    elif hat == 'timur':
        P.get('tuy', 0); limb(c, [(4, -262), (30, -330), (90, -352 + 8 * sin(P.get('t', 0) * 5))], [10, 26, 5], '#c9302c', lw=6)
        shape(c, [(-94, -62), (-86, -132), (-44, -196), (-8, -268), (10, -268), (46, -196), (90, -132), (98, -62)], '#aab4bd', sd=(-26, -8)); curve(c, [(0, -250), (-2, -150), (0, -80)], 5, '#77828c')
        shape(c, [(-104, -98), (0, -116), (106, -98), (104, -68), (0, -84), (-102, -68)], '#e0a93a'); ell(c, 2 + fx * .5, -100, 15, 17, '#1f8f8a', lw=5)
        shape(c, [(-116, -76), (-60, -92), (0, -96), (62, -92), (118, -74), (124, -44), (66, -58), (0, -62), (-64, -58), (-122, -46)], '#5d3a24'); [curve(c, [(x, -82 - 6 * cos(x / 60)), (x + 5, -60)], 4, '#3d2415') for x in range(-96, 112, 24)]
    c.restore()
    if P.get('ter'):
        u = P['ter'] % 1; [flat(c, [(x, y + 60 * u - 14), (x + 9, y + 60 * u + 5), (x, y + 60 * u + 13), (x - 9, y + 60 * u + 5)], '#7fd0ee', 1 - u) for x, y in ((-104, -26), (108, -40))]
def hand(c, x, y, sk, kind='acik', ang=0, s=1, mir=1):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * mir, s)
    if kind == 'isaret': limb(c, [(0, 0), (4, -30), (6, -62)], [13, 12, 10], sk, lw=6, shade=.1); ell(c, 0, 0, 25, 24, sk, lw=6, sd=(-8, -7)); [curve(c, [(-16 + 3 * i, 2 + 9 * i), (8, 0 + 9 * i)], 4.5) for i in (0, 1)]
    elif kind == 'yumruk': ell(c, 0, 0, 27, 25, sk, lw=6, sd=(-8, -7)); [curve(c, [(-8 + 10 * i, -20), (-6 + 10 * i, -6)], 4.5) for i in range(3)]
    else:
        for a, l in ((-.62, 40), (-.2, 48), (.2, 47), (.58, 40)): limb(c, [(0, 0), (sin(a) * l * .6, -cos(a) * l * .6), (sin(a) * l, -cos(a) * l)], [11, 11, 10], sk, lw=6, shade=0)
        limb(c, [(0, 4), (-26, -4), (-36, -18)], [11, 11, 9], sk, lw=6, shade=0); ell(c, 0, 2, 24, 23, sk, lw=0, shade=.1, sd=(-6, -6))
    c.restore()
def arm(c, D, sx, tgt, kind, ang, w):
    a = (sx * 82 * w, -408); b = tgt; d = hypot(b[0] - a[0], b[1] - a[1]); bend = max(0, 230 - d) * .55 + 10; mxy = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); nx, ny = -(b[1] - a[1]) / (d or 1), (b[0] - a[0]) / (d or 1)
    if nx * sx < 0: nx, ny = -nx, -ny
    e = (mxy[0] + nx * bend, mxy[1] + ny * bend + bend * .3); hand(c, b[0], b[1], D['skin'], kind, ang, D.get('hs', 1), sx)
    l = hypot(b[0] - e[0], b[1] - e[1]) or 1; k = max(.3, 1 - 34 / l); q = (lerp(e[0], b[0], k), lerp(e[1], b[1], k)); kk = max(.05, 1 - 80 / l); boru(c, [a, e, (lerp(e[0], b[0], kk), lerp(e[1], b[1], kk))], [40 * w, 38, 41], D['robe'], acik=34); u = (lerp(e[0], b[0], k - 16 / l), lerp(e[1], b[1], k - 16 / l)); limb(c, [u, q], [42, 44], D.get('trim', '#e9c46a'), cap=.3, acik=False, lw=6, shade=.1)
def human(c, x, y, s, D, P, flip=1):
    """P: turn look blink lid brow smile m mw wide ter | el=(sol(x,y,tür,açı), sağ(...)) | yuru=faz | egil baş yay oturur"""
    c.save(); c.translate(x, y); c.scale(s * flip, s); w = D.get('w', 1); zp = P.get('zipla', 0)
    if P.get('golge', 1): disc(c, 6, 0, (138 if not P.get('oturur') else 175) * w * (1 - min(.45, zp / 900)), '#3a1c2c', .24, 24)
    c.translate(0, -zp); hh = D.get('h', 1); f = P.get('yuru'); bob = abs(sin(f)) * 13 if f is not None else P.get('bob', 0)
    sq = P.get('yay', 0); c.rotate(P.get('egil', 0)); c.scale(1 + sq * .5, hh * (1 - sq)); boot = D.get('boot', '#e0a02e')
    L, Rr = P.get('el', (None, None)); L = L or (-112 * w, -238, 'yumruk', 0); Rr = Rr or (112 * w, -238, 'yumruk', 0)
    if P.get('oturur'):
        for sx in (-1, 1): shape(c, [(sx * 62, -34), (sx * 120, -34), (sx * 132, 0), (sx * 60, 0)], boot)
        shape(c, [(-86 * w, -430), (-104 * w, -300), (-150 * w, -214), (-176 * w, -150), (-160 * w, -34), (0, -52), (160 * w, -34), (176 * w, -150), (150 * w, -214), (104 * w, -300), (86 * w, -430), (0, -452)], D['robe'], sd=(-26, -14)); shape(c, [(-30, -446), (30, -446), (40, -300), (52, -200), (66, -46), (0, -52), (-66, -46), (-52, -200), (-40, -300)], D['ic']); curve(c, [(-52, -196), (-110, -180), (-150, -120)], 5); curve(c, [(52, -196), (110, -180), (150, -120)], 5)
    else:
        for i, sx in enumerate((-1, 1)):
            q = (f or 0) + pi * i; dx = sin(q) * 58 if f is not None else 0; ly = max(0, cos(q)) * 34 if f is not None else 0
            shape(c, [(sx * 34 + dx - 26, -52 - ly), (sx * 34 + dx + 20, -52 - ly), (sx * 34 + dx + 34, -24 - ly), (sx * 34 + dx + 58, -20 - ly), (sx * 34 + dx + 62, 0 - ly), (sx * 34 + dx - 30, 0 - ly)], boot)
        c.translate(0, -bob); sw = sin(f) * 16 if f is not None else P.get('sway', 0)
        shape(c, [(-84 * w, -430), (-108 * w, -300), (-124 * w + sw * .4, -160), (-142 * w + sw, -44), (-60 * w + sw, -32), (20 * w + sw, -38), (80 * w + sw, -30), (144 * w + sw, -44), (124 * w + sw * .4, -160), (108 * w, -300), (84 * w, -430), (0, -452)], D['robe'], sd=(-28, -12)); tx = P.get('turn', .5) * 22
        shape(c, [(tx - 28, -446), (tx + 28, -446), (tx + 34, -280), (tx + 44 + sw, -40), (tx - 38 + sw, -40), (tx - 32, -280)], D['ic'], lw=6, sd=(-10, -4)); shape(c, [(-109 * w, -300), (0, -284), (109 * w, -300), (113 * w, -252), (0, -234), (-113 * w, -252)], D['kusak'], lw=6); [curve(c, [(k * w, -291 + abs(k) * -.05), (k * w + 7, -243)], 4.5, mix(D['kusak'], INK, .5)) for k in (-60, 0, 58)]
    if D.get('kurk'): shape(c, [(-96 * w, -404), (-60 * w, -462), (0, -474), (60 * w, -462), (96 * w, -404), (54, -388), (26, -424), (0, -432), (-26, -424), (-54, -388)], D['kurk'])
    arm(c, D, -1, L[:2], L[2], L[3], w)
    if not P.get('elonde'): arm(c, D, 1, Rr[:2], Rr[2], Rr[3], w)
    c.save(); hx, hy, hr = P.get('bas', (0, 0, 0)); c.translate(hx, -536 + hy); c.rotate(hr); hs = D.get('hs2', 1); c.scale(hs, hs); head(c, D, P); c.restore()
    if P.get('elonde'): arm(c, D, 1, Rr[:2], Rr[2], Rr[3], w)
    c.restore()
HOCA = dict(skin='#f0b98d', robe='#2f8f83', ic='#f6e7c1', kusak='#d9822b', hat='hoca', beard='dolgun', biyik='kalin', hair='#fbf7ef', nose=1.15, w=1.12, h=.94, trim='#f3cf6b', bw=10)
TIMUR = dict(skin='#d99a6c', robe='#8d1f2d', ic='#2d3e66', kusak='#e0a93a', hat='timur', beard='sivri', biyik='kalin', burma=1, hair='#5a2616', nose=1.0, w=1.34, h=1.0, trim='#e0a93a', kurk='#5d3a24', bw=13, boot='#3a2a22', lid=.3)
KOY = [dict(skin='#e2a273', robe='#c9652f', ic='#f3e2bd', kusak='#3f6f8f', hat='sarik', hatc='#f3ead6', beard=None, biyik='kalin', hair='#3a241a', nose=1.25, w=.92, h=1.06, trim='#8d3f1d', boot='#6b4326'),
 dict(skin='#edb488', robe='#6a7f3a', ic='#ead9ae', kusak='#a33c2c', hat='takke', hatc='#a33c2c', beard=None, biyik='ince', hair='#6a3a1c', nose=.9, w=1.2, h=.84, trim='#48592a', boot='#6b4326'),
 dict(skin='#f0c09a', robe='#a8486a', ic='#f4dfe0', kusak='#e0b04a', hat='yazma', hatc='#f2c14e', hatc2='#c0392b', beard=None, hair='#4a2a1a', nose=.72, w=.98, h=.9, trim='#7d2f4b', lash=1, boot='#a3402c'),
 dict(skin='#cf8f62', robe='#4b6ea3', ic='#efe0b8', kusak='#7a4a28', hat='sarik', hatc='#d9b26a', beard='sivri', biyik='ince', hair='#8f8a84', nose=1.1, w=.9, h=1.12, trim='#33507c', boot='#4a3324'),
 dict(skin='#e8ab7d', robe='#8a6b4a', ic='#f1e3c0', kusak='#2f7f6d', hat='takke', hatc='#2f7f6d', beard=None, biyik='kalin', hair='#1f1512', nose=1.3, w=1.3, h=.96, trim='#654a30', boot='#4a3324')]
# ---------------------------------------------------------------- hayvanlar
def fil(c, x, y, s, P, flip=1, disi=False):
    """yandan fil (sağa bakar). sapka=köylünün takkesi, yas=gözyaşı. P: hortum=[4 nokta] kulak=açı m göz(lid,look) sis(şişkinlik) yuru bob ortu"""
    c.save(); c.translate(x, y); c.scale(s * flip, s); disc(c, 0, -2, 330, '#3a1c2c', .24 * P.get('golge', 1), 34); g = '#a9a6b8' if disi else '#8f98a8'; g2 = mix(g, INK, .16); f = P.get('yuru'); z = 1 + .16 * P.get('sis', 0); q = [(sin((f or 0) + a) * 34 if f is not None else 0, max(0, cos((f or 0) + a)) * 24 if f is not None else 0) for a in (0, pi, pi * .6, pi * 1.6)]; bob = abs(sin(f)) * 9 if f is not None else P.get('bob', 0)
    for i, xx in ((0, -150), (1, 150)): dx, dy = q[i]; limb(c, [(xx, -230), (xx + dx * .5, -120), (xx + dx, -16 - dy)], [64, 52, 56], g2)
    curve(c, [(-262, -360 - bob), (-316, -300), (-306 + 16 * sin(P.get('t', 0) * 4), -216)], 15); ell(c, -306 + 16 * sin(P.get('t', 0) * 4), -206, 13, 22, '#4a4552', lw=5)
    c.save(); c.translate(0, -bob); shape(c, [(-262 * z, -330), (-236 * z, -458), (-110, -528 * (.96 + .04 * z)), (60, -520 * (.96 + .04 * z)), (210, -470), (252, -330), (214, -196 + 20 * (z - 1)), (60, -146 + 120 * (z - 1)), (-120, -146 + 120 * (z - 1)), (-232 * z, -206)], g, sd=(-34, -40))
    if P.get('ortu', 1): 
        shape(c, [(-150, -534), (-20, -545), (100, -532), (120, -420), (108, -322), (-20, -300), (-150, -322), (-160, -420)], '#b3262f' if not disi else '#2f8f83'); shape(c, [(-160, -352), (-20, -332), (114, -352), (108, -318), (-20, -296), (-152, -318)], '#e6b23f', lw=5); [ell(c, a, b, 15, 15, '#e6b23f', lw=5, shade=0) for a, b in ((-20, -470), (-44, -428), (4, -428))]
    c.restore()
    for i, xx in ((2, -190), (3, 110)):
        dx, dy = q[i]; limb(c, [(xx, -240), (xx + dx * .5, -120), (xx + dx, -16 - dy)], [74, 58, 62], g); [ell(c, xx + dx - 34 + 28 * k, -4 - dy, 12, 11, '#efe6d6', lw=4.5, shade=0) for k in range(3)]
    c.translate(250, -430 - bob + P.get('basy', 0)); c.rotate(P.get('basr', 0)); T = P.get('hortum', [(96, 40), (150, 130), (140, 230), (176, 300)])
    if P.get('m', 0) > .05: shape(c, [(30, 80), (88, 70), (96, 104 + 46 * P['m']), (40, 118 + 44 * P['m'])], '#7a2230')
    shape(c, [(-110, -30), (-84, -120), (0, -156), (80, -124), (118, -40), (110, 44), (58, 92), (-30, 92), (-96, 50)], g, sd=(-20, -22))
    if not disi: limb(c, [(64, 60), (112, 120), (166, 122)], [17, 13, 5], '#fff6e0')
    QQ = limb(c, T, [48, 40, 31, 25], g, sd=(-8, -12)); [curve(c, [(QQ[i][0] - 15, QQ[i][1] + 3), (QQ[i][0], QQ[i][1] + 9), (QQ[i][0] + 15, QQ[i][1] + 3)], 4, g2) for i in range(5, len(QQ) - 4, 4)]
    eye(c, 46, -44, 25, 30, P.get('look', (.4, .2)), 1 if P.get('blink') else P.get('lid', .3), g); limb(c, [(16, -94 + 12 * P.get('brow', 0)), (48, -104), (82, -88)], [6, 8, 4], '#4a4552', lw=4, shade=0)
    if disi: [curve(c, [(62 + 7 * i, -62 + 4 * i), (78 + 9 * i, -78 + 6 * i)], 6) for i in range(3)]; [ell(c, -8 + 19 * cos(a), -152 + 19 * sin(a), 13, 13, '#f27aa0', lw=5, shade=0) for a in np.linspace(0, 2 * pi, 6)[:-1]]; ell(c, -8, -152, 10, 10, '#ffd94d', lw=4, shade=0)
    disc(c, 60, 12, 18, '#e8553a', .22)
    if P.get('sapka'): c.save(); c.translate(6, -140); c.rotate(-.1); c.scale(.92, .8); shape(c, [(-96, 0), (-90, -58), (-46, -94), (0, -102), (48, -94), (92, -58), (98, 0), (0, -14)], '#a33c2c'); curve(c, [(-94, -26), (0, -44), (96, -26)], 5, '#f0d9a0'); c.restore()
    if P.get('yas'): [flat(c, [(54 + 6 * k, -14 + 150 * u), (66 + 6 * k, 10 + 150 * u), (54 + 6 * k, 22 + 150 * u), (42 + 6 * k, 10 + 150 * u)], '#7fd0ee', 1 - u) for k in (0, 1, 2) for u in ((P['yas'] * 1.4 + k / 3) % 1,)]
    k = P.get('kulak', 0); c.translate(-44, -70); c.rotate(k); shape(c, [(20, -26), (-60, -70), (-150, -40), (-176, 50), (-130, 150), (-50, 166), (8, 100), (30, 30)], g, sd=(-22, -20)); flat(c, [(0, 0), (-60, -34), (-126, -10), (-142, 52), (-108, 122), (-50, 134), (-10, 80)], '#d79aa0', .55)
    c.restore()
def esek(c, x, y, s, P, flip=1):
    c.save(); c.translate(x, y); c.scale(s * flip, s); disc(c, 0, -2, 200, '#3a1c2c', .24, 24); g = '#9b8b80'; g2 = mix(g, INK, .18); f = P.get('yuru', 0); q = [(sin(f + a) * 34, max(0, cos(f + a)) * 22) for a in (0, pi, pi * .55, pi * 1.55)]; bob = abs(sin(f)) * 8
    for i, xx in ((0, -96), (1, 112)): dx, dy = q[i]; limb(c, [(xx, -170), (xx + dx * .5, -90), (xx + dx, -14 - dy)], [30, 20, 21], g2)
    curve(c, [(-160, -250 - bob), (-196, -190), (-186 + 14 * sin(f), -120)], 11); ell(c, -186 + 14 * sin(f), -108, 13, 26, '#3f3230', lw=5)
    c.translate(0, -bob); shape(c, [(-164, -220), (-140, -286), (-20, -278), (110, -290), (160, -236), (140, -166), (20, -136), (-120, -146)], g, sd=(-22, -26)); shape(c, [(-86, -290), (0, -284), (70, -292), (80, -206), (0, -188), (-92, -206)], '#c2452f'); shape(c, [(-92, -226), (0, -208), (82, -226), (80, -200), (0, -182), (-92, -200)], '#e6b23f', lw=5); c.translate(0, bob)
    for i, xx in ((2, -122), (3, 90)): dx, dy = q[i]; limb(c, [(xx, -180), (xx + dx * .5, -90), (xx + dx, -14 - dy)], [36, 22, 23], g); ell(c, xx + dx, -8 - dy, 25, 13, '#3f3230', lw=5, shade=0)
    c.translate(150, -262 - bob); c.rotate(.05 * sin(f)); limb(c, [(-20, 20), (40, -50), (84, -104)], [54, 44, 42], g); curve(c, [(-32, -34), (12, -96), (48, -142)], 17, '#3f3230')
    for a, k in ((-.25, 0), (.12, 1)): limb(c, [(74 + 20 * k, -132), (74 + 20 * k + 60 * sin(a), -190), (74 + 20 * k + 100 * sin(a - .1), -236)], [16, 22, 6], g, sd=(-8, -4))
    shape(c, [(58, -146), (112, -160), (158, -118), (214, -70), (222, -28), (184, -10), (124, -34), (66, -74)], g, sd=(-12, -14)); shape(c, [(178, -98), (222, -66), (228, -24), (184, -8), (156, -32)], '#e9dccb', lw=5, sd=(-8, -8)); disc(c, 208, -52, 5, INK); curve(c, [(176, -26), (196, -20), (214, -30)], 5); eye(c, 128, -112, 17, 21, (.4, .1), 1 if P.get('blink') else .35, g); c.restore()
def toz(c, x, y, u, s=1, n=6, seed=0, fill='#f3e3c2'):
    """koşma tozu: u 0..1"""
    if not 0 < u < 1: return
    r = np.random.default_rng(seed)
    for i in range(n): a, d = r.uniform(-pi, 0), r.uniform(30, 120) * s * ease(u ** .6); k = (34 + 26 * r.random()) * s * (1 - u) ** .6 * min(1, u * 8); (k > 3) and ell(c, x + cos(a) * d, y + sin(a) * d * .55 - 14 * s, k, k * .86, fill, lw=5, sd=(-8, -8), shade=.1)
