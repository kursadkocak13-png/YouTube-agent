"""Bitmiş videonun SON SATIRINI (taraf seç sorusu) konuşan kâtiple değiştirir. Ses aynen kalır (ses_kontrol bozulmaz).
Kullanım: /tmp/stenv/bin/python katip_son.py <video.mp4> <metin.txt> <karakter_2k.png> <kp_2k.json> <cikti.mp4>
- Son satırın başladığı an faster_whisper kelime zamanlarından bulunur (cbenv ile ayrı süreç).
- O andan sona kadar görüntü: kâtip (ortada, bulanık kendi arka planı), ağız o sesle oynar.
- Son 2 sn "ABONE OL / DEVAMI YARIN" bandı yeniden bindirilir (v2 kalıbı)."""
import sys, os, json, subprocess, tempfile
VID, TXT, IMG, KP, OUT = sys.argv[1:6]
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(R, 'pipeline'); K = os.path.join(P, 'konusan')
tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(OUT)))
run = lambda *a, **k: subprocess.run(list(a), check=True, **k)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VID], capture_output=True, text=True).stdout)
last = [l.split('|')[0].strip() for l in open(TXT, encoding='utf-8') if l.strip()][-1]
first = last.split()[0].lower().strip(',.?')
# kelime zamanları (tüm video)
run('ffmpeg', '-v', 'error', '-y', '-i', VID, '-vn', '-ac', '1', '-ar', '48000', f'{tmp}/all.wav')
run('/tmp/cbenv/bin/python', os.path.join(K, 'zamanla.py'), f'{tmp}/all.wav', f'{tmp}/all.json')
W = json.load(open(f'{tmp}/all.json'))['words']
cand = [w for w in W if w[0].strip().lower().strip(',.?') == first]
if not cand: sys.exit(f'son satırın ilk kelimesi bulunamadı: {first}')
t0 = max(0.0, cand[-1][1] - 0.35)
print('kâtip başlangıç', round(t0, 2), 'süre', round(dur - t0, 2))
# segment sesi + kukla
run('ffmpeg', '-v', 'error', '-y', '-ss', f'{t0:.3f}', '-i', VID, '-vn', '-ac', '2', '-ar', '48000', f'{tmp}/seg.wav')
run('/tmp/cbenv/bin/python', os.path.join(K, 'zamanla.py'), f'{tmp}/seg.wav', f'{tmp}/seg.json')
env = dict(os.environ, HAREKET=os.environ.get('HAREKET', '1.0'))
run('/tmp/stenv/bin/python', os.path.join(K, 'kukla.py'), IMG, KP, f'{tmp}/seg.json', f'{tmp}/seg.wav', f'{tmp}/k.mp4', env=env)
# bant (hook_intro ile aynı çizim)
band = f'{tmp}/band.png'
run('python3', '-c', f'''
import sys, numpy as np, cairo; sys.path.insert(0, {P!r})
from PIL import Image
from anim_lib import PAL, text, rgb
OW, OH, S = 1080, 1920, 1.5
bs = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(bs); ctx.scale(S, S)
g = cairo.LinearGradient(0, 125, 0, 285); g.add_color_stop_rgba(0, 0.02, 0.06, 0.08, 0); g.add_color_stop_rgba(0.25, 0.02, 0.06, 0.08, 0.8); g.add_color_stop_rgba(0.75, 0.02, 0.06, 0.08, 0.8); g.add_color_stop_rgba(1, 0.02, 0.06, 0.08, 0)
ctx.set_source(g); ctx.rectangle(0, 125, 720, 160); ctx.fill()
ctx.rectangle(190, 168, 340, 2); rgb(ctx, PAL['gold'], 0.9); ctx.fill()
text(ctx, 'ABONE OL', 360, 210, 44, PAL['gold'], serif=True, stroke=4, track=6)
text(ctx, 'DEVAMI YARIN', 360, 246, 20, PAL['cream'], track=4)
b = np.ndarray((OH, OW, 4), np.uint8, bs.get_data()); Image.fromarray(b[..., [2, 1, 0, 3]], 'RGBA').save({band!r})
''')
cap = f'{tmp}/cap.png'
run('python3', os.path.join(P, 'watermark.py'), f'{tmp}/wm.png')
words = last.split(); half = (len(words) + 1) // 2
run('python3', '-c', f'''
import sys, numpy as np, cairo; sys.path.insert(0, {P!r})
from PIL import Image
from anim_lib import PAL, text
OW, OH, S = 1080, 1920, 1.5
bs = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(bs); ctx.scale(S, S)
L = [{' '.join(words[:half])!r}, {' '.join(words[half:])!r}]
for i, l in enumerate(L): text(ctx, l, 360, 1010 + i * 50, 40, PAL['cream'] if i == 0 else PAL['gold'], stroke=6)
b = np.ndarray((OH, OW, 4), np.uint8, bs.get_data()); im = Image.fromarray(b[..., [2, 1, 0, 3]], 'RGBA')
wm = Image.open({tmp!r} + '/wm.png').convert('RGBA'); im.alpha_composite(wm); im.save({cap!r})
''')
segd = dur - t0; st = max(0, segd - 2.0)
fc = (f"[1:v]crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,fps=30,trim=duration={segd:.3f},setpts=PTS-STARTPTS[kv0];"
      f"[3:v]format=rgba[cp];[kv0][cp]overlay=0:0[kv];"
      f"[2:v]format=rgba,fade=t=in:st={st:.2f}:d=0.35:alpha=1[bd];[kv][bd]overlay=0:0:shortest=1,setsar=1[k2];"
      f"[0:v]trim=duration={t0:.3f},setpts=PTS-STARTPTS,setsar=1[m];[m][k2]concat=n=2:v=1:a=0[v]")
run('ffmpeg', '-v', 'error', '-y', '-i', VID, '-i', f'{tmp}/k.mp4', '-loop', '1', '-t', f'{segd:.3f}', '-i', band, '-loop', '1', '-t', f'{segd:.3f}', '-i', cap, '-filter_complex', fc,
    '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'copy', '-movflags', '+faststart', OUT)
print('ok', OUT)
