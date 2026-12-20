"""Hedra vb. dışarıda üretilmiş GERÇEK konuşan kâtip klibini videonun son satırına yerleştirir.
Kullanım: python3 katip_klip.py <katipsiz_video.mp4> <metin.txt> <klip.mp4> <muzik.wav> <hook_sure_sn> <cikti.mp4>
- Son satırın başı (t0) videodaki kelime zamanından bulunur; klipte konuşmanın başı enerji eşiğiyle bulunur.
- Son bölüm sesi = klibin kendi sesi (dudak uyumu kesin) + aynı müzik (-10 dB, sidechain) ; seviye eski bölüme eşitlenir.
- Görüntü 1080x1920 30fps'e çevrilir; soru altyazısı + logo, son 2 sn ABONE OL bandı (katip_son.py ile aynı)."""
import sys, os, json, subprocess, tempfile
import numpy as np, soundfile as sf
VID, TXT, KLIP, MUS, HD, OUT = sys.argv[1:7]; HD = float(HD)
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = os.path.join(R, 'pipeline'); K = os.path.join(P, 'konusan')
tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(OUT)))
run = lambda *a, **k: subprocess.run(list(a), check=True, **k)
def ld(p, sr=48000):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True).stdout, np.float32).copy()
last = [l.split('|')[0].strip() for l in open(TXT, encoding='utf-8') if l.strip()][-1]
first = last.split()[0].lower().strip(',.?')
run('ffmpeg', '-v', 'error', '-y', '-i', VID, '-vn', '-ac', '1', '-ar', '48000', f'{tmp}/all.wav')
run('/tmp/cbenv/bin/python', os.path.join(K, 'zamanla.py'), f'{tmp}/all.wav', f'{tmp}/all.json')
W = json.load(open(f'{tmp}/all.json'))['words']
cand = [w for w in W if w[0].strip().lower().strip(',.?') == first]
t0 = max(0.0, cand[-1][1] - 0.35)
# klipte konuşma başlangıcı ve sonu (10 ms enerji)
k = ld(KLIP); n = 480; e = np.sqrt((k[:len(k) // n * n].reshape(-1, n) ** 2).mean(1)); th = max(e.max() * 0.15, 1e-4)
on = np.where(e > th)[0]; ks, ke = on[0] / 100, on[-1] / 100
cs = max(0.0, ks - 0.35)
seg = max(ke - cs + 0.6, 2.6)
dur = t0 + seg
if dur > 37.0: sys.exit(f'çok uzun: {dur:.2f} sn (en fazla 37)')
print(f'kâtip t0={t0:.2f} klip konuşma {ks:.2f}-{ke:.2f} bölüm {seg:.2f} toplam {dur:.2f}')
# ses: klip sesi + müzik
voice = k[int(cs * 48000):int((cs + seg) * 48000)]; voice = np.pad(voice, (0, max(0, int(seg * 48000) - len(voice))))
sf.write(f'{tmp}/kv.wav', voice, 48000)
mt = max(0.0, t0 - HD)
run('ffmpeg', '-v', 'error', '-y', '-i', f'{tmp}/kv.wav', '-ss', f'{mt:.3f}', '-t', f'{seg:.3f}', '-i', MUS, '-filter_complex',
    '[0:a]aresample=48000,aformat=channel_layouts=mono,asplit=2[v][sc];[1:a]aresample=48000,aformat=channel_layouts=mono,volume=-10dB,afade=t=out:st=' + f'{seg - 0.8:.2f}' + ':d=0.8[m];'
    '[m][sc]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=600:makeup=1[md];[v][md]amix=inputs=2:duration=first:normalize=0',
    '-ar', '48000', f'{tmp}/tail.wav')
old = ld(VID)[int(t0 * 48000):]; new = sf.read(f'{tmp}/tail.wav', dtype='float32')[0]
rms = lambda x: float(np.sqrt(np.mean(x ** 2) + 1e-12))
# seviye: eski bölümdeki konuşmalı kısım ile eşitle
new = new * (rms(old[:int(3 * 48000)]) / rms(new[:int(3 * 48000)]))
pk = np.abs(new).max(); new = new * min(1.0, 0.85 / pk)
head = ld(VID)[:int(t0 * 48000)]
sf.write(f'{tmp}/a.wav', np.concatenate([head, new]).astype(np.float32), 48000)
# görseller (katip_son.py ile aynı bant/altyazı)
run('python3', os.path.join(P, 'watermark.py'), f'{tmp}/wm.png')
words = last.split(); half = (len(words) + 1) // 2
run('python3', '-c', f'''
import sys, numpy as np, cairo; sys.path.insert(0, {P!r})
from PIL import Image
from anim_lib import PAL, text, rgb
OW, OH, S = 1080, 1920, 1.5
def surf(): bs = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); c = cairo.Context(bs); c.scale(S, S); return bs, c
def save(bs, p):
    b = np.ndarray((OH, OW, 4), np.uint8, bs.get_data()); return Image.fromarray(b[..., [2, 1, 0, 3]], 'RGBA')
bs, ctx = surf()
g = cairo.LinearGradient(0, 125, 0, 285); g.add_color_stop_rgba(0, 0.02, 0.06, 0.08, 0); g.add_color_stop_rgba(0.25, 0.02, 0.06, 0.08, 0.8); g.add_color_stop_rgba(0.75, 0.02, 0.06, 0.08, 0.8); g.add_color_stop_rgba(1, 0.02, 0.06, 0.08, 0)
ctx.set_source(g); ctx.rectangle(0, 125, 720, 160); ctx.fill()
ctx.rectangle(190, 168, 340, 2); rgb(ctx, PAL['gold'], 0.9); ctx.fill()
text(ctx, 'ABONE OL', 360, 210, 44, PAL['gold'], serif=True, stroke=4, track=6)
text(ctx, 'DEVAMI YARIN', 360, 246, 20, PAL['cream'], track=4)
save(bs, 0).save({tmp!r} + '/band.png')
bs, ctx = surf()
L = [{' '.join(words[:half])!r}, {' '.join(words[half:])!r}]
for i, l in enumerate(L): text(ctx, l, 360, 1010 + i * 50, 40, PAL['cream'] if i == 0 else PAL['gold'], stroke=6)
im = save(bs, 0); im.alpha_composite(Image.open({tmp!r} + '/wm.png').convert('RGBA')); im.save({tmp!r} + '/cap.png')
''')
st = max(0, seg - 2.0)
fc = (f"[1:v]trim=start={cs:.3f},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,tpad=stop_mode=clone:stop_duration=2,trim=duration={seg:.3f},setpts=PTS-STARTPTS[kv0];"
      f"[3:v]format=rgba[cp];[kv0][cp]overlay=0:0[kv];[2:v]format=rgba,fade=t=in:st={st:.2f}:d=0.35:alpha=1[bd];[kv][bd]overlay=0:0:shortest=1,setsar=1[k2];"
      f"[0:v]trim=duration={t0:.3f},setpts=PTS-STARTPTS,setsar=1[m];[m][k2]concat=n=2:v=1:a=0[v]")
run('ffmpeg', '-v', 'error', '-y', '-i', VID, '-i', KLIP, '-loop', '1', '-t', f'{seg:.3f}', '-i', f'{tmp}/band.png', '-loop', '1', '-t', f'{seg:.3f}', '-i', f'{tmp}/cap.png', '-i', f'{tmp}/a.wav',
    '-filter_complex', fc, '-map', '[v]', '-map', '4:a', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', '30',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', OUT)
# true peak güvenliği: sesi sınırlayıcıdan geçir (görüntü kopyalanır)
run('ffmpeg', '-v', 'error', '-y', '-i', OUT, '-c:v', 'copy', '-af', 'alimiter=limit=0.79:level=disabled:attack=1:release=50', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', f'{tmp}/f.mp4')
os.replace(f'{tmp}/f.mp4', OUT)
print('ok', OUT)
