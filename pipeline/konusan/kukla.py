"""Konuşan karakter (2D kukla) — tamamen yerel/ücretsiz, ticari lisans sorunu yok.
Tek çizim + 68 yüz noktası + viseme çizelgesi -> ağız (çene düşmesi, yuvarlama), göz kırpma,
kaş kalkması, baş sallanma/eğilme (gövde sabit), nefes. cv2.remap ile tek geçişte bozma.
Kullanım: /tmp/stenv/bin/python kukla.py <gorsel> <kp.json> <vis.json> <ses.wav> <cikti.mp4>
Ortam: W,H (çıktı boyutu, vars. görsel boyutu), FPS=30, HAREKET=1.0 (baş hareket şiddeti), SEED"""
import sys, os, json, subprocess
import numpy as np, cv2

img_p, kp_p, vis_p, wav, out = sys.argv[1:6]
FPS = int(os.environ.get('FPS', 30)); HAR = float(os.environ.get('HAREKET', 1.0))
rng = np.random.default_rng(int(os.environ.get('SEED', 7)))
src = cv2.imread(img_p); h, w = src.shape[:2]
kp = np.array(json.load(open(kp_p))['kp68'], dtype=np.float32)
vis = json.load(open(vis_p)); vf = vis['fps']
OP, WD, EN = (np.array(vis[k]) for k in ('open', 'width', 'env'))
dur = vis['dur']; NF = int(dur * FPS) + FPS // 2

# --- yüz geometrisi
mouth = kp[48:68]; inner = kp[60:68]
cx = float(mouth[:, 0].mean()); y0 = float(inner[:, 1].mean())   # dudak birleşim çizgisi
MW = float(np.linalg.norm(kp[54] - kp[48]))                       # ağız genişliği
chin = float(kp[8, 1]); face_w = float(kp[16, 0] - kp[0, 0])
eyes = [kp[36:42], kp[42:48]]; brows = [kp[17:22], kp[22:27]]
neck_y = chin + 0.25 * face_w                                     # baş dönme ekseni (sakal altı)
head_top = float(kp[19:25, 1].min()) - 0.6 * face_w

Y, X = np.mgrid[0:h, 0:w].astype(np.float32)

def sstep(a, b, x):
    t = np.clip((x - a) / (b - a + 1e-6), 0, 1); return t * t * (3 - 2 * t)

# sabit maskeler
gx_jaw = np.exp(-((X - cx) / (0.85 * face_w)) ** 2)               # çene/sakal yatay etki
GM = np.exp(-((X - cx) / (0.5 * MW)) ** 4)                         # ağız açıklığı bölgesi
TW = 2 + (1 - GM) * 0.6 * MW                                       # ağız dışında yırtılma yok, esneme var
below = sstep(y0 - TW, y0 + TW, Y)                                 # dudak çizgisi altı
fade = 1 - sstep(chin, chin + 0.55 * face_w, Y)                    # sakal ucunda sönüm
JAW = gx_jaw * below * np.maximum(fade, 0)
RM = np.exp(-(((X - cx) / (0.75 * MW)) ** 2 + ((Y - y0) / (0.55 * MW)) ** 2))  # ağız çevresi
HEAD = 1 - sstep(neck_y - 0.15 * face_w, neck_y + 0.35 * face_w, Y)            # baş ağırlığı
HEADX = np.exp(-((X - cx) / (1.1 * face_w)) ** 2)
HEADW = HEAD * np.maximum(HEADX, sstep(neck_y + 0.35 * face_w, neck_y - 0.6 * face_w, Y))

def eye_masks(e):
    ex, ey = e[:, 0].mean(), e[:, 1].mean(); ew = e[:, 0].max() - e[:, 0].min(); eh = max(e[:, 1].max() - e[:, 1].min(), ew * 0.28)
    m = np.exp(-(((X - ex) / (0.75 * ew)) ** 2 + ((Y - ey) / (1.1 * eh)) ** 2))
    return m, eh
EM = [eye_masks(e) for e in eyes]
def eye_warp(e):  # üst kapak derisini göz üstüne çeken kaydırma alanı (b=1 tam kapalı)
    ex = float(e[:, 0].mean()); ew = float(e[:, 0].max() - e[:, 0].min())
    top = float(e[1:3, 1].mean()); bot = float(e[4:6, 1].mean()); eh = max(bot - top, ew * 0.25)
    A = top - 0.9 * eh; bot2 = bot + 0.15 * eh
    tgt = A + (Y - A) * (top - A) / (bot2 - A)
    band = sstep(A - 2, A + 2, Y) * (1 - sstep(bot2 - 1.5, bot2 + 1.5, Y))
    mx = np.exp(-np.abs((X - ex) / (0.62 * ew)) ** 4)
    return ((Y - tgt) * band * mx).astype(np.float32)
EYEW = [eye_warp(e) for e in eyes]
BM = [np.exp(-(((X - b[:, 0].mean()) / (0.9 * (b[:, 0].max() - b[:, 0].min()))) ** 2 + ((Y - b[:, 1].mean()) / (0.35 * face_w)) ** 2)) for b in brows]

# ağız içi rengi: dudak çevresinin koyu tonu
pal = src[int(y0 - 3):int(y0 + 3), int(cx - MW / 4):int(cx + MW / 4)].reshape(-1, 3).astype(np.float32)
lipc = pal.mean(0); dark = np.clip(lipc * 0.18, 6, 50); inner_c = np.clip(lipc * 0.55, 20, 140); teeth = np.array([150, 160, 172], np.float32)

# --- gerçek çizilmiş ağız şekilleri (viseme_uret.py çıktısı) varsa onları kullan
VDIR = os.environ.get('VIS_DIR')
VP = {'X': (0.0, 1.0), 'C': (0.3, 1.0), 'E': (0.65, 1.12), 'A': (1.0, 1.0), 'O': (0.75, 0.72), 'U': (0.5, 0.62)}
if VDIR:
    VK = list(VP); VI = {'X': src.astype(np.float32)}
    for k in VK[1:]:
        im = cv2.imread(f'{VDIR}/{k}.png')
        if im.shape[:2] != (h, w): im = cv2.resize(im, (w, h), interpolation=cv2.INTER_LANCZOS4)
        VI[k] = im.astype(np.float32)
    dif = np.zeros((h, w), np.float32)
    for k in VK[1:]: dif = np.maximum(dif, np.abs(VI[k] - VI['X']).max(2))
    VM = cv2.GaussianBlur(cv2.dilate((dif > 6).astype(np.float32), np.ones((15, 15), np.uint8)), (0, 0), 6)
    ys_, xs_ = np.where(VM > 0.01); BB = (ys_.min(), ys_.max() + 1, xs_.min(), xs_.max() + 1)
    VMc = VM[BB[0]:BB[1], BB[2]:BB[3], None]; VC = {k: VI[k][BB[0]:BB[1], BB[2]:BB[3]] for k in VK}
    wv = np.zeros(len(VK)); wv[0] = 1

# --- zaman serileri
def at(arr, t):
    i = min(int(t * vf), len(arr) - 1); return float(arr[max(i, 0)])

def noise(n, per, amp):  # yumuşak rastgele hareket
    k = max(int(n / (per * FPS)) + 3, 4); pts = rng.normal(0, amp, k)
    return np.interp(np.arange(n), np.linspace(0, n, k), pts)
flick = noise(NF, 0.25, 1.0) * 0.5 + noise(NF, 0.9, 1.0) * 0.5  # mum ışığı titremesi
yaw = noise(NF, 2.2, 1.0); rot = noise(NF, 2.8, 1.0); bob = noise(NF, 1.6, 1.0)
blinks = []; t = rng.uniform(0.6, 1.6)
while t < NF / FPS:
    blinks.append(t); t += rng.uniform(2.2, 4.5)

def blink_amt(t):
    v = 0
    for b in blinks:
        d = t - b
        if 0 <= d < 0.22: v = max(v, np.sin(np.pi * d / 0.22))
    return v

ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-',
                       '-i', wav, '-af', 'apad', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                       '-c:a', 'aac', '-b:a', '192k', '-shortest', out], stdin=subprocess.PIPE)
prev_e = 0
for f in range(NF):
    t = f / FPS
    o = at(OP, t); wi = at(WD, t); e = at(EN, t)
    D = o * 0.34 * MW                                   # çene düşmesi (px)
    if VDIR:  # en yakın ağız şekli, 2-3 karede yumuşak geçiş
        dd = [(o - VP[k][0]) ** 2 + 2 * (wi - VP[k][1]) ** 2 for k in VK]
        oh = np.zeros(len(VK)); oh[int(np.argmin(dd))] = 1; wv = 0.4 * wv + 0.6 * oh
        reg = sum(wv[i] * VC[k] for i, k in enumerate(VK))
        cur = src.copy(); r0 = cur[BB[0]:BB[1], BB[2]:BB[3]].astype(np.float32)
        cur[BB[0]:BB[1], BB[2]:BB[3]] = (r0 * (1 - VMc) + reg * VMc).clip(0, 255).astype(np.uint8)
        D = 0.0
    else: cur = src
    # 1) ağız/çene: hedef pikselin kaynağı
    dy = D * JAW
    dx = 0.0 if VDIR else (X - cx) * (1 - 1 / max(wi, 0.5)) * RM * min(o * 3, 1)   # yuvarlama/yayma
    # 2) göz kırpma: üst kapak aşağı
    b = blink_amt(t)
    if b > 0.02:
        for EY in EYEW: dy = dy + b * EY
    # 3) kaş: vurguda yukarı
    emph = max(e - prev_e, 0) * 6; prev_e = 0.9 * prev_e + 0.1 * e
    br = np.clip(0.4 * e + emph, 0, 1) * 0.05 * face_w * float(os.environ.get("KAS", HAR))
    for m in BM: dy = dy - br * m * 0.6
    # 4) baş: dönme + kayma (gövde sabit), konuşurken biraz daha canlı
    live = 0.6 + 0.6 * e
    ang = np.deg2rad(rot[f] * 1.6 * HAR * live)
    tx = yaw[f] * 0.012 * face_w * HAR * live; ty = bob[f] * 0.008 * face_w * HAR + 0.01 * face_w * e * HAR
    px, py = cx, neck_y
    ca, sa = np.cos(ang * HEADW), np.sin(ang * HEADW)
    # ters dönüşüm: çıktı -> kaynak
    Xr = X - tx * HEADW; Yr = Y - ty * HEADW
    xs = px + (Xr - px) * ca + (Yr - py) * sa
    ys = py - (Xr - px) * sa + (Yr - py) * ca
    # nefes: gövdede hafif dikey ölçek
    br_s = 1 + 0.004 * float(os.environ.get("NEFES", 1)) * np.sin(2 * np.pi * t / 4.0)
    ys = np.where(HEADW < 0.99, h - (h - ys) / (1 + (br_s - 1) * (1 - HEADW)), ys)
    mapx = (xs - dx).astype(np.float32); mapy = (ys - dy).astype(np.float32)
    fr = cv2.remap(cur, mapx, mapy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

    # ağız boşluğu (dudak çizgisi ile düşen çene arası) — dönüşüme göre konumla
    if D > 0.6:
        hw = 0.5 * MW * min(wi, 1.15) * (0.85 + 0.15 * o)
        # ağız merkezinin çıktıdaki yeri (başla birlikte döner)
        a0 = ang; c0, s0 = np.cos(a0), np.sin(a0)
        mx = px + (cx - px) * c0 - (y0 - py) * s0 + tx; my = py + (cx - px) * s0 + (y0 - py) * c0 + ty
        mask = np.zeros((h, w), np.float32)
        cv2.ellipse(mask, (int(mx), int(my + D * 0.5)), (int(hw * 0.85), max(int(D * 0.5), 1)), float(np.rad2deg(a0)), 0, 360, 1.0, -1, cv2.LINE_AA)
        mask = cv2.GaussianBlur(mask, (0, 0), max(1.0, MW * 0.02))
        # iç renk: kenarda dudak içi kırmızımsı, ortada koyu
        core = np.zeros((h, w), np.float32)
        cv2.ellipse(core, (int(mx), int(my + D * 0.55)), (int(hw * 0.6), max(int(D * 0.32), 1)), float(np.rad2deg(a0)), 0, 360, 1.0, -1, cv2.LINE_AA)
        core = cv2.GaussianBlur(core, (0, 0), max(1.5, D * 0.25))[..., None]
        col = inner_c * (1 - core) + dark * core
        if o > 0.45:  # üst dişler
            tm = np.zeros((h, w), np.float32)
            cv2.ellipse(tm, (int(mx), int(my + 1)), (int(hw * 0.45), max(int(D * 0.18), 1)), float(np.rad2deg(a0)), 0, 180, 1.0, -1, cv2.LINE_AA)
            tm = cv2.GaussianBlur(tm, (0, 0), 1.6)[..., None] * 0.5
            col = col * (1 - tm) + teeth * tm
        m3 = mask[..., None]
        fr = (fr.astype(np.float32) * (1 - m3 * 0.92) + col * m3 * 0.92).clip(0, 255).astype(np.uint8)

    # göz kırpma: göz bölgesini üstteki kapak derisiyle kapat
    if b > 0.55:  # kapalı kapakta kirpik çizgisi
        for e_pts in eyes:
            ex = float(e_pts[:, 0].mean()); ew = float(e_pts[:, 0].max() - e_pts[:, 0].min()); bot = float(e_pts[4:6, 1].mean())
            c0, s0 = np.cos(ang), np.sin(ang)
            mx = px + (ex - px) * c0 - (bot - py) * s0 + tx; my = py + (ex - px) * s0 + (bot - py) * c0 + ty
            cv2.ellipse(fr, (int(mx), int(my - 1)), (int(ew * 0.5), max(int(ew * 0.08), 1)), float(np.rad2deg(ang)), 15, 165, (30, 26, 30), max(1, int(ew * 0.05)), cv2.LINE_AA)
    if os.environ.get('MUM', '1') == '1':  # sıcak, hafif ışık titremesi
        g = 1 + 0.022 * flick[f]; fr = (fr.astype(np.float32) * np.array([g * 0.995, g, g * 1.01], np.float32)).clip(0, 255).astype(np.uint8)
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait()
print('ok', out, NF, 'kare')
