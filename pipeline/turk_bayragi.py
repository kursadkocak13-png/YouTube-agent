# turk_bayragi.py <görsel.png> <çıktı.png> [x top h ground faz]
# Türk bayrağını resmî ölçülerle (2893 sayılı Türk Bayrağı Kanunu tüzüğü) çizer, dalgalandırır ve
# direğiyle birlikte görselin üstüne yerleştirir. SD modelleri ay-yıldızı bozuk çizdiği için (15 Ara, kullanıcı:
# "Türk bayrağını düzgün çiz") bayraklı sahnelerde görsel bayraksız üretilir, bayrak burada eklenir.
# Ölçüler (G = bayrak eni): boy 1,5G; dış ay merkezi gönderden 0,5G, çapı 0,5G; iç ay merkezi 0,0625G sağda,
# çapı 0,4G; yıldız çevrel çemberi çapı 0,25G, merkezi 0,8208G (bir ucu göndere bakar); kırmızı #E30A17.
# x, top, h, ground: görsel oranları (direk x'i, bayrağın üst kenarı, bayrak eni, direğin yere girdiği y).
import sys, math, numpy as np, cairo
from PIL import Image, ImageFilter
RED = (0xE3 / 255, 0x0A / 255, 0x17 / 255)

def flat(G):
    L = int(1.5 * G); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, L, G); c = cairo.Context(s)
    c.set_source_rgb(*RED); c.paint(); c.set_source_rgb(1, 1, 1)
    c.arc(0.5 * G, 0.5 * G, 0.25 * G, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*RED); c.arc(0.5625 * G, 0.5 * G, 0.2 * G, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(1, 1, 1); cx, cy, R = 0.8208 * G, 0.5 * G, 0.125 * G
    r = R * math.sin(math.radians(18)) / math.sin(math.radians(126))   # düzgün beş köşeli yıldız iç yarıçapı
    for i in range(10):
        a = math.pi + i * math.pi / 5; rr = R if i % 2 == 0 else r
        (c.move_to if i == 0 else c.line_to)(cx + rr * math.cos(a), cy + rr * math.sin(a))
    c.close_path(); c.fill()
    b = np.ndarray((G, L, 4), np.uint8, s.get_data()).copy()
    return b[..., [2, 1, 0]].astype(np.float32) / 255

def waving(G, phase=0.0, A=0.08, k=1.35, droop=0.07, squeeze=0.92):
    F = flat(G); Hf, Lf = F.shape[:2]
    Lo = int(Lf * squeeze); pad = int(G * (A + droop) * 1.6) + 2; Ho = G + 2 * pad
    xo = np.arange(Lo)[None, :]; yo = np.arange(Ho)[:, None]
    u = xo / Lo; vn = yo / Ho; w = 2 * math.pi * k * u + phase + 0.9 * vn          # çapraz kıvrımlar
    w2 = 2 * math.pi * 2.3 * k * u + 1.1 + 2.2 * vn
    off = pad + G * (A * u * np.sin(w) + 0.35 * A * u * np.sin(w2) + droop * u ** 2)   # gönder sabit, uç dalgalanır
    ys = (yo - off) * (1 - 0.06 * u * (0.5 + 0.5 * np.cos(w)))           # dalga tepesinde hafif daralma
    ys = ys + G * 0.03 * u * (0.5 + 0.5 * np.cos(w))
    xs = np.broadcast_to(u * (Lf - 1), (Ho, Lo))
    m = (ys >= 0) & (ys <= Hf - 1)
    yi = np.clip(ys, 0, Hf - 1); y0 = np.floor(yi).astype(int); y1 = np.minimum(y0 + 1, Hf - 1); fy = (yi - y0)[..., None]
    x0 = np.floor(xs).astype(int); x1 = np.minimum(x0 + 1, Lf - 1); fx = (xs - x0)[..., None]
    col = (F[y0, x0] * (1 - fx) + F[y0, x1] * fx) * (1 - fy) + (F[y1, x0] * (1 - fx) + F[y1, x1] * fx) * fy
    shade = 0.86 + 0.16 * np.cos(w - 0.6) + 0.07 * np.cos(w2)                                 # kıvrımlarda ışık-gölge
    col = np.clip(col * np.broadcast_to(shade, (Ho, Lo))[..., None], 0, 1)
    alpha = m.astype(np.float32)
    return col, alpha, pad

def compose(bg_path, out_path, x=0.62, top=0.16, h=0.15, ground=0.66, phase=0.4):
    bg = Image.open(bg_path).convert('RGB'); W, H = bg.size; SS = 2
    G = int(h * H) * SS; col, alpha, pad = waving(G, phase)
    fl = Image.fromarray((np.dstack([col, alpha]) * 255).astype(np.uint8), 'RGBA')
    fl = fl.resize((fl.width // SS, fl.height // SS), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.1))
    a = np.asarray(bg, np.float32) / 255
    px, ty, gy = int(x * W), int(top * H), int(ground * H); pw = max(4, int(0.006 * W))
    x0, x1 = max(0, px - fl.width // 2 - 50), min(W, px + fl.width + 50)  # sahne ışığına uyum: bölge ortalaması
    y0, y1 = max(0, ty - 50), min(H, ty + fl.height + 50)
    amb = a[y0:y1, x0:x1].reshape(-1, 3).mean(0); lum = float(amb @ [0.299, 0.587, 0.114])
    yy = np.arange(H)[:, None]; xx = np.arange(W)[None, :]               # direk: koyu ahşap, sol kenarda ışık
    pole = (np.abs(xx - px) <= pw / 2) & (yy >= ty - int(0.012 * H)) & (yy <= gy)
    t = np.clip((xx - (px - pw / 2)) / pw, 0, 1)
    pc = np.dstack([0.28 - 0.12 * t, 0.20 - 0.09 * t, 0.13 - 0.06 * t]) * (0.7 + 0.6 * lum)
    a = np.where(pole[..., None], np.broadcast_to(pc, a.shape), a)
    br = int(pw * 0.95); cy = ty - int(0.012 * H)                         # tepe topu (pirinç)
    ball = (xx - px) ** 2 + (yy - cy) ** 2 <= br ** 2
    gl = np.clip(1 - np.sqrt((xx - px + br * 0.35) ** 2 + (yy - cy + br * 0.35) ** 2) / (br * 1.4), 0, 1)
    a = np.where(ball[..., None], np.dstack([0.55 + 0.4 * gl, 0.42 + 0.35 * gl, 0.15 + 0.2 * gl]) * np.ones_like(a), a)
    f = np.asarray(fl, np.float32) / 255; fa = f[..., 3:4]; fc = f[..., :3]
    fc = fc * (0.72 + 0.38 * lum) * (0.85 + 0.15 * amb / max(amb.max(), 1e-3))   # ortam rengiyle hafif tonlama
    fc = np.clip(fc + 0.05 * (amb - 0.5), 0, 1)
    g = fc @ np.array([0.299, 0.587, 0.114], np.float32); fc = fc * 0.88 + g[..., None] * 0.12      # yağlıboya: doygunluk biraz düşük
    rng = np.random.default_rng(7); fc = np.clip(fc * (1 + 0.035 * rng.standard_normal(fc.shape[:2])[..., None]), 0, 1)  # tuval dokusu
    ox, oy = px + pw // 2 - 1, ty - pad // SS
    hh, ww = fc.shape[:2]; sx0, sy0 = max(0, -ox), max(0, -oy); ex, ey = min(ww, W - ox), min(hh, H - oy)
    R_ = a[oy + sy0:oy + ey, ox + sx0:ox + ex]
    R_[:] = R_ * (1 - fa[sy0:ey, sx0:ex]) + fc[sy0:ey, sx0:ex] * fa[sy0:ey, sx0:ex]
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(out_path)

if __name__ == '__main__':
    args = [float(v) for v in sys.argv[3:]]
    compose(sys.argv[1], sys.argv[2], *args)
