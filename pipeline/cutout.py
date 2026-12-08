# cutout.py — ücretsiz 2D kesme (cut-out) animasyonu: derinlikten ön plan karakterini ayırır,
# arka planı doldurur, karakteri ayrı katman olarak oynatır (walk/sway/breathe) + parçacık efektleri.
import numpy as np
from PIL import Image, ImageFilter

def _blur(a, r):
    return np.asarray(Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255

def _fill(img, valid):
    """Push-pull doldurma: maskelenen (karakter) bölgesini çevre renkleriyle doldurur."""
    levels = []; a = img * valid[..., None]; w = valid.copy()
    while min(a.shape[:2]) > 8:
        levels.append((a, w))
        h, ww = a.shape[0] // 2 * 2, a.shape[1] // 2 * 2
        a = a[:h, :ww].reshape(h // 2, 2, ww // 2, 2, 3).sum((1, 3)); w = w[:h, :ww].reshape(h // 2, 2, ww // 2, 2).sum((1, 3))
    col = a / np.maximum(w, 1e-6)[..., None]
    for a, w in reversed(levels):
        up = np.asarray(Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).resize((a.shape[1], a.shape[0]), Image.BILINEAR), np.float32)
        own = a / np.maximum(w, 1e-6)[..., None]; k = np.clip(w, 0, 1)[..., None]
        col = own * k + up * (1 - k)
    return col

def layers(img, d):
    """img float RGB (H,W,3), d depth 0..1 (yakın=1). -> (bg dolu, fg maskesi)"""
    thr = max(0.55, float(np.percentile(d, 72)))
    m = np.clip((d - thr) / 0.08, 0, 1)
    m = _blur(m, 3)
    hard = (_blur(m, 6) < 0.02).astype(np.float32)   # karakterden uzak, güvenli arka plan
    bg = _fill(img, hard)
    return bg, m

def _bil(a, x, y):
    h, w = a.shape[:2]; x = np.clip(x, 0, w - 1.001); y = np.clip(y, 0, h - 1.001); x0 = x.astype(np.int32); y0 = y.astype(np.int32)
    fx = (x - x0); fy = (y - y0)
    if a.ndim == 3: fx = fx[..., None]; fy = fy[..., None]
    return a[y0, x0] * (1 - fx) * (1 - fy) + a[y0, x0 + 1] * fx * (1 - fy) + a[y0 + 1, x0] * (1 - fx) * fy + a[y0 + 1, x0 + 1] * fx * fy

_G = {}
def _grid(h, w):
    if (h, w) not in _G: _G[(h, w)] = np.mgrid[0:h, 0:w].astype(np.float32)
    return _G[(h, w)]

def animate(img, bg, m, t, dur, kind, SC=1.0):
    H, W = m.shape; gy, gx = _grid(H, W); q = min(1, max(0, t / max(dur, 1e-3)))
    ys = np.where(m.max(1) > 0.5)[0]; top, bot = (ys[0], ys[-1]) if len(ys) else (0, H - 1)
    xs = np.where(m.max(0) > 0.5)[0]; cx = (xs[0] + xs[-1]) / 2 if len(xs) else W / 2
    rel = np.clip((gy - top) / max(bot - top, 1), 0, 1)   # karakter içinde 0=baş 1=ayak
    sx, sy = gx.copy(), gy.copy()
    if kind == 'walk':
        s = 1 + 0.07 * q; dx = (q - 0.5) * 0.05 * W; dy = -abs(np.sin(t * 5.2)) * 9 * SC
        sx = cx + (gx - cx - dx) / s; sy = bot + (gy - bot - dy) / s
        sx = sx + np.sin(t * 5.2) * 3 * SC * (1 - rel)                    # gövde salınımı
    elif kind == 'sway':
        sx = gx - (6 * SC * np.sin(t * 2.6 + gy / H * 7) * rel ** 1.5 + 2 * SC * np.sin(t * 1.3))
        sy = gy + 1.5 * SC * np.sin(t * 1.8)
    elif kind == 'breathe':
        s = 1 + 0.012 * np.sin(t * 2.2) + 0.004 * t; sx = cx + (gx - cx) / s; sy = bot + (gy - bot) / s
        sx = sx - 3 * SC * np.sin(t * 0.9) * (1 - rel)                    # baş/omuz hafif hareket
    else:
        return img
    fg = _bil(img, sx, sy); mm = _bil(m, sx, sy)[..., None]; mb = m[..., None]
    base = bg * mb + img * (1 - mb)        # karakterin eski yeri dolu arka plan
    return base * (1 - mm) + fg * mm

R = np.random.default_rng(7); P = R.random((90, 4))
def particles(fr, t, kinds, SC=1.0):
    H, W = fr.shape[:2]
    for k in kinds:
        if k == 'sand':
            for a, b, s, o in P[:70]:
                x = ((a + t * (0.15 + 0.25 * s)) % 1.1 - 0.05) * W; y = (0.55 + 0.45 * b) * H + np.sin(t * 3 + o * 9) * 6
                _dot(fr, x, y, (1.5 + 2 * s) * SC, (240, 215, 165), 0.7, stretch=5)
        elif k == 'sparks':
            for a, b, s, o in P[:45]:
                life = (t * (0.35 + 0.4 * s) + o) % 1; x = W * (0.5 + (a - 0.5) * 0.25) + np.sin(t * 4 + o * 7) * 25 * life; y = H * (0.78 - 0.45 * life)
                _dot(fr, x, y, (2 + 2.5 * s) * SC * (1 - life), (255, 170, 60), 0.9 * (1 - life))
        elif k == 'birds':
            for i, (a, b, s, o) in enumerate(P[:7]):
                x = ((a + t * 0.06 * (1 + s)) % 1.2 - 0.1) * W; y = H * (0.12 + 0.18 * b) + np.sin(t * 2 + o * 5) * 10
                fl = np.sin(t * 11 + o * 20) * 8 * SC; L = (22 + 14 * s) * SC
                for sgn in (-1, 1):
                    for u in np.linspace(0, 1, 9): _dot(fr, x + sgn * u * L, y - fl * u * 1.8, 2.4 * SC, (40, 35, 40), 0.85)
        elif k == 'embers':
            for a, b, s, o in P[:40]:
                x = ((a + t * 0.02 * (0.5 + s)) % 1) * W; y = ((b - t * 0.05 * (0.3 + s)) % 1) * H
                _dot(fr, x, y, (2 + 3 * s) * SC, (255, 200, 120), 0.4 * (0.5 + 0.5 * np.sin(t * 3 + o * 9)))
    return fr

def _dot(fr, x, y, r, c, a, stretch=1):
    H, W = fr.shape[:2]; R_ = int(r * stretch * 2 + 3)
    x0, x1, y0, y1 = int(x - R_), int(x + R_), int(y - R_), int(y + R_)
    if x1 < 0 or y1 < 0 or x0 >= W or y0 >= H: return
    x0c, y0c, x1c, y1c = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
    yy, xx = np.mgrid[y0c:y1c, x0c:x1c]
    g = np.exp(-(((xx - x) / stretch) ** 2 + (yy - y) ** 2) / (r * r))[..., None] * a
    fr[y0c:y1c, x0c:x1c] = fr[y0c:y1c, x0c:x1c] * (1 - g) + np.array(c, np.float32) * g
