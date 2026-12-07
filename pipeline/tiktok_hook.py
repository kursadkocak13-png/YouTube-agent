# TikTok/IG yeni format (7 Ara): ilk 3 sn ekranda büyük şok cümle + süre ≤30 sn (cümle arasındaki sessizlikte kırpar).
# Kullanım: python3 tiktok_hook.py in.mp4 "Şok cümle" out.mp4 [maks_sn=30] [kanca_sn=3]
import sys, subprocess, textwrap, os, re
from PIL import Image, ImageDraw, ImageFont

src, hook, out = sys.argv[1:4]
MAXS = float(sys.argv[4]) if len(sys.argv) > 4 else 30.0
HOOKS = float(sys.argv[5]) if len(sys.argv) > 5 else 3.0
W, H = 1080, 1920
F = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'


def duration(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                        '-of', 'csv=p=0', path], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def pick_cut(path, maxs):
    """Sessizlik ortasını bul: maxs'tan önceki en geç sessizlik başlangıcı (cümle sınırı)."""
    r = subprocess.run(['ffmpeg', '-i', path, '-af', 'silencedetect=n=-32dB:d=0.18',
                        '-f', 'null', '-'], capture_output=True, text=True)
    starts = [float(m) for m in re.findall(r'silence_start: ([0-9.]+)', r.stderr)]
    ends = [float(m) for m in re.findall(r'silence_end: ([0-9.]+)', r.stderr)]
    cands = [s for s, e in zip(starts, ends) if 18.0 <= s + 0.05 and s + 0.25 <= maxs]
    return (cands[-1] + 0.1) if cands else None


dur = duration(src)
cut = None
if dur > MAXS:
    cut = pick_cut(src, MAXS - 0.3)
    if cut is None:
        cut = MAXS - 0.3  # sessizlik yoksa sert kesim (kullanıcıya raporlanır)
        print('UYARI: sessizlik bulunamadı, sert kesim', round(cut, 2))
    print('kesim', round(cut, 2), 's (kaynak', round(dur, 2), 's)')

tu = lambda s: s.replace('i', 'İ').replace('ı', 'I').upper()
lines = textwrap.wrap(tu(hook), 14)
f = ImageFont.truetype(F, 100 if len(lines) <= 3 else 84)
im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
lh = f.size + 22
h = lh * len(lines) + 80
y0 = 340
d.rounded_rectangle((60, y0, W - 60, y0 + h), 36, fill=(10, 8, 6, 220), outline=(236, 186, 72, 255), width=6)
y = y0 + 40 + lh // 2
for l in lines:
    d.text((W // 2, y), l, font=f, fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    y += lh
png = out + '.hook.png'
im.save(png)

cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-i', png]
if cut is not None:
    cmd += ['-t', f'{cut:.2f}']
cmd += ['-filter_complex', f"[0:v][1:v]overlay=0:0:enable='lt(t,{HOOKS})'",
        '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k',
        '-movflags', '+faststart', out]
subprocess.run(cmd, check=True)
os.remove(png)
print('tamam', out, round(duration(out), 2), 's')
