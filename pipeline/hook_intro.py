# hook_intro.py <clip.mp4> <başlık> <hook_ses.wav|-> <music.wav> <ana.mp4> <çıktı.mp4>
# Videonun başına: (1) 2.5 sn kanca — hareketli klip üstünde büyük başlık, (2) 2 sn "KRONİK AYAR" introsu,
# (3) ana video, (4) OUTRO=1 ise 2.5 sn "ABONE OL" kartı (intro gibi; OUTRO_VOICE ses). Ses efektleri prosedürel (telifsiz).
import sys, os, subprocess, tempfile, numpy as np, cairo, soundfile as sf
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from anim_lib import PAL, ease, lerp, text, rgb
CLIP, TITLE, HV, MUS, MAIN, OUT_ = sys.argv[1:7]
OW, OH, FPS, S = 1080, 1920, 30, 1.5          # anim_lib 720x1280 koordinatları → 1.5 ölçek
V2 = os.environ.get('KALIP', 'v2') == 'v2'     # v2 (9 Ara tutma raporu): intro kartı yok, logo kancada; outro ana videonun son 2 sn'sine bindirilir
TH, TI = (2.0, 0.0) if V2 else (2.5, 2.0)
# 12 Ara (kullanıcı: girişler çok hızlı, üst üste biniyor): kanca sesi kesilmesin, hikâyeden önce 0.5 sn nefes
if HV != '-' and os.path.exists(HV): TH = max(TH, round(0.15 + sf.info(HV).duration + 0.5, 2))
tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(OUT_))); fr = f"{tmp}/f"; os.makedirs(fr)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', CLIP, '-vf', f'scale={OW}:{OH}:force_original_aspect_ratio=increase,crop={OW}:{OH},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
CF = np.frombuffer(raw, np.uint8).reshape(-1, OH, OW, 3)
def surf_from(arr):
    a = np.dstack([arr[..., 2], arr[..., 1], arr[..., 0], np.full(arr.shape[:2], 255, np.uint8)]).copy()
    return cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, OW, OH), a
def save(sf_, i):
    b = np.ndarray((OH, OW, 4), np.uint8, sf_.get_data()); Image.fromarray(b[..., [2, 1, 0]]).save(f"{fr}/f{i:05d}.png", compress_level=1)
words = TITLE.split(); i = 0
def _split(ws, n=3):                            # karakter sayısına göre dengeli 3 satır
    if len(ws) < n: return [' '.join(ws)]
    best = None
    for a in range(1, len(ws) - 1):
        for b in range(a + 1, len(ws)):
            L = [' '.join(ws[:a]), ' '.join(ws[a:b]), ' '.join(ws[b:])]
            m = max(len(x) for x in L) + 9 * sum(x.split()[-1].isdigit() for x in L[:2])   # sayı, sonraki kelimeden ayrılmasın
            if best is None or m < best[0]: best = (m, L)
    return best[1]
LINES = _split(words)
FIT = [min(64, 64 * 11.5 / max(len(l), 1)) for l in LINES]   # 64 boyutta ~12 karakter sığar
for k in range(int(TH * FPS)):                 # 1) KANCA
    t = k / FPS; sfc, keep = surf_from(CF[min(k, len(CF) - 1)]); ctx = cairo.Context(sfc); ctx.scale(S, S)
    rgb(ctx, (0, 0, 0), float(os.environ.get('HOOK_DIM', 0.42)) * ease(t / 0.3)); ctx.paint()
    lines = LINES
    for j, l in enumerate(lines):
        a = ease((t - float(os.environ.get('HOOK_T0', 0.15)) - j * 0.35) / 0.25); sz = FIT[j] * (1 + 0.25 * (1 - a))
        text(ctx, l, 360, int(os.environ.get('HOOK_Y', 470)) + j * 95, sz, PAL['gold'] if j == 1 else PAL['cream'], serif=True, alpha=a, stroke=9)
    if V2: text(ctx, 'DİVAN DEFTERİ', 360, 120, 22, PAL['gold'], alpha=ease(t / 0.3), stroke=3, track=6)
    if t > TH - 0.25: rgb(ctx, (1, 0.95, 0.85), ease((t - TH + 0.25) / 0.25) * 0.9); ctx.paint()
    save(sfc, i); i += 1
for k in range(int(TI * FPS)):                 # 2) INTRO
    t = k / FPS; sfc = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(sfc); ctx.scale(S, S)
    g = cairo.RadialGradient(360, 600, 50, 360, 640, 800); g.add_color_stop_rgb(0, 0.10, 0.22, 0.25); g.add_color_stop_rgb(1, 0.02, 0.04, 0.06); ctx.set_source(g); ctx.paint()
    rgb(ctx, (1, 0.95, 0.85), max(0, 0.9 - t / 0.2)); ctx.paint()          # beyaz flaştan açılış
    a = ease((t - 0.1) / 0.45); trk = lerp(16, 6, ease((t - 0.1) / 0.8))
    w = lerp(0, 520, ease((t - 0.25) / 0.5))
    for y in (560, 720):
        ctx.rectangle(360 - w / 2, y, w, 3); rgb(ctx, PAL['gold'], 0.9 * a); ctx.fill()
    text(ctx, 'KRONİK AYAR', 360, 660, 56, PAL['gold'], serif=True, alpha=a, stroke=4, track=trk)
    text(ctx, "OSMANLI'NIN ANLATILMAYAN HİKÂYELERİ", 360, 775, 22, PAL['cream'], alpha=ease((t - 0.6) / 0.4), track=4)
    x = lerp(-200, 920, ease((t - 0.7) / 0.7)); lg = cairo.LinearGradient(x - 120, 0, x + 120, 0)
    lg.add_color_stop_rgba(0, 1, 0.95, 0.8, 0); lg.add_color_stop_rgba(0.5, 1, 0.95, 0.8, 0.45); lg.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
    ctx.set_source(lg); ctx.rectangle(0, 540, 720, 260); ctx.fill()
    if t > TI - 0.2: rgb(ctx, (0, 0, 0), ease((t - TI + 0.2) / 0.2)); ctx.paint()
    save(sfc, i); i += 1
NH = i                                          # kanca+intro kare sayısı
OUT = os.environ.get('OUTRO', '1') == '1'; OV = os.environ.get('OUTRO_VOICE', '/home/user/animasyon/ses/outro_abone.wav')
TO = (max(3.0, sf.info(OV).duration + 0.65) if os.path.exists(OV) else 3.0) if OUT else 0
if OUT and not V2:
    fo = f"{tmp}/o"; os.makedirs(fo)
    for k in range(int(TO * FPS)):                 # 4) OUTRO — intro ile aynı dil
        t = k / FPS; sfc = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(sfc); ctx.scale(S, S)
        g = cairo.RadialGradient(360, 600, 50, 360, 640, 800); g.add_color_stop_rgb(0, 0.10, 0.22, 0.25); g.add_color_stop_rgb(1, 0.02, 0.04, 0.06); ctx.set_source(g); ctx.paint()
        rgb(ctx, (0, 0, 0), max(0, 1 - t / 0.25)); ctx.paint()
        a = ease((t - 0.1) / 0.4); trk = lerp(16, 6, ease((t - 0.1) / 0.8)); w = lerp(0, 520, ease((t - 0.2) / 0.5))
        for y in (560, 720):
            ctx.rectangle(360 - w / 2, y, w, 3); rgb(ctx, PAL['gold'], 0.9 * a); ctx.fill()
        text(ctx, 'DİVAN DEFTERİ', 360, 520, 20, PAL['cream'], alpha=a, track=6)
        pz = 1 + 0.06 * max(0, __import__('math').sin(max(0, t - 0.9) * 6)) * (t > 0.9)
        text(ctx, os.environ.get('OUTRO_TXT', 'ABONE OL'), 360, 660, 60 * pz, PAL['gold'], serif=True, alpha=a, stroke=4, track=trk)
        text(ctx, os.environ.get('OUTRO_SUB', 'DEVAMI YARIN'), 360, 775, 24, PAL['cream'], alpha=ease((t - 0.5) / 0.4), track=4)
        x = lerp(-200, 920, ease((t - 0.6) / 0.7)); lg = cairo.LinearGradient(x - 120, 0, x + 120, 0)
        lg.add_color_stop_rgba(0, 1, 0.95, 0.8, 0); lg.add_color_stop_rgba(0.5, 1, 0.95, 0.8, 0.45); lg.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
        ctx.set_source(lg); ctx.rectangle(0, 540, 720, 260); ctx.fill()
        if t > TO - 0.25: rgb(ctx, (0, 0, 0), ease((t - TO + 0.25) / 0.25)); ctx.paint()
        b = np.ndarray((OH, OW, 4), np.uint8, sfc.get_data()); Image.fromarray(b[..., [2, 1, 0]]).save(f"{fo}/f{k:05d}.png", compress_level=1)
# ses: kanca sesi + müzik + swish/boom
SR = 48000; N = int((TH + TI) * SR); L = np.zeros((N, 2)); rng = np.random.default_rng(3)
def add(t0, x, g):
    s = int(t0 * SR); n = min(len(x), N - s)
    if n > 0: L[s:s + n] += (x[:n] if x.ndim == 2 else x[:n, None]) * g
def load(p):
    q = f"{tmp}/{os.path.basename(p)}.48k.wav"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-ar', str(SR), '-ac', '2', q], check=True)
    return sf.read(q, always_2d=True)[0]
def swish(d=0.45):
    n = int(d * SR); t = np.arange(n) / SR; w = rng.standard_normal(n); e = np.sin(np.pi * t / d) ** 2
    return np.convolve(w, np.ones(6) / 6, 'same') * e * 0.5
def boom():
    n = int(1.2 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (55 * np.exp(-t * 6) + 35) * t) * np.exp(-t * 4)
if os.path.exists(MUS): add(0, load(MUS)[:N], 0.30)
if HV != '-' and os.path.exists(HV): add(0.15, load(HV), 1.0)
add(0.0, swish(), 0.6); add(TH - 0.3, swish(0.5), 0.8); add(TH - 0.1 if V2 else TH + 0.1, boom(), 0.9)
L = L / max(np.abs(L).max(), 1e-6) * 0.85; sf.write(f"{tmp}/a.wav", L.astype(np.float32), SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{fr}/f%05d.png', '-i', f'{tmp}/a.wav', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-shortest', f'{tmp}/head.mp4'], check=True)
if OUT and V2:                                   # outro bindirme: son 2 sn alt bant "ABONE OL • DEVAMI YARIN" (ses yok, döngüyü bozmaz)
    bs = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(bs); ctx.scale(S, S)
    g = cairo.LinearGradient(0, 125, 0, 285); g.add_color_stop_rgba(0, 0.02, 0.06, 0.08, 0); g.add_color_stop_rgba(0.25, 0.02, 0.06, 0.08, 0.8); g.add_color_stop_rgba(0.75, 0.02, 0.06, 0.08, 0.8); g.add_color_stop_rgba(1, 0.02, 0.06, 0.08, 0)
    ctx.set_source(g); ctx.rectangle(0, 125, 720, 160); ctx.fill()
    ctx.rectangle(190, 168, 340, 2); rgb(ctx, PAL['gold'], 0.9); ctx.fill()
    text(ctx, os.environ.get('OUTRO_TXT', 'ABONE OL'), 360, 210, 44, PAL['gold'], serif=True, stroke=4, track=6)
    text(ctx, os.environ.get('OUTRO_SUB', 'DEVAMI YARIN'), 360, 246, 20, PAL['cream'], track=4)
    b = np.ndarray((OH, OW, 4), np.uint8, bs.get_data()); Image.fromarray(b[..., [2, 1, 0, 3]], 'RGBA').save(f"{tmp}/band.png")
    MD = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', MAIN], capture_output=True, text=True).stdout)
    st = max(0, MD - 2.0)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{tmp}/head.mp4', '-i', MAIN, '-loop', '1', '-t', f'{MD:.3f}', '-i', f'{tmp}/band.png', '-filter_complex',
                f'[1:v]scale={OW}:{OH},fps=30,setsar=1[m0];[2:v]format=rgba,fade=t=in:st={st:.2f}:d=0.35:alpha=1[bd];[m0][bd]overlay=0:0:shortest=1[m];[0:v]setsar=1[h];[1:a]aresample=48000,aformat=channel_layouts=stereo[ma];[h][0:a][m][ma]concat=n=2:v=1:a=1[v][a]',
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT_], check=True)
elif OUT:
    NO = int(TO * SR); LO = np.zeros((NO, 2))
    def addo(t0, x, g):
        s0 = int(t0 * SR); n = min(len(x), NO - s0)
        if n > 0: LO[s0:s0 + n] += (x[:n] if x.ndim == 2 else x[:n, None]) * g
    if os.path.exists(MUS):
        m = load(MUS); m = m[-NO:] if len(m) >= NO else m; addo(0, m * np.linspace(1, 0, len(m))[:, None], 0.35)
    if OV and os.path.exists(OV): addo(0.35, load(OV), 1.0)
    addo(0.0, swish(0.4), 0.5); addo(0.9, boom()[:int(0.8 * SR)], 0.5)
    LO = LO / max(np.abs(LO).max(), 1e-6) * 0.8; sf.write(f"{tmp}/o.wav", LO.astype(np.float32), SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{fo}/f%05d.png', '-i', f'{tmp}/o.wav', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-shortest', f'{tmp}/tail.mp4'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{tmp}/head.mp4', '-i', MAIN, '-i', f'{tmp}/tail.mp4', '-filter_complex',
                f'[1:v]scale={OW}:{OH},fps=30,setsar=1[m];[0:v]setsar=1[h];[2:v]setsar=1[t];[1:a]aresample=48000,aformat=channel_layouts=stereo[ma];[h][0:a][m][ma][t][2:a]concat=n=3:v=1:a=1[v][a]',
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT_], check=True)
else:
  subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{tmp}/head.mp4', '-i', MAIN, '-filter_complex',
                f'[1:v]scale={OW}:{OH},fps=30,setsar=1[m];[0:v]setsar=1[h];[1:a]aresample=48000,aformat=channel_layouts=stereo[ma];[h][0:a][m][ma]concat=n=2:v=1:a=1[v][a]',
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT_], check=True)
import shutil; shutil.rmtree(tmp, ignore_errors=True)
print("hook_intro ok", OUT_)
