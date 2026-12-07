# TikTok/IG yeni format (7 Ara): ilk 3 sn ekranda büyük şok cümle + süre ≤30 sn (cümle arasındaki sessizlikte kırpar).
# Kullanım: python3 tiktok_hook.py in.mp4 "Şok cümle" out.mp4 [maks_sn=30] [kanca_sn=3]
# Süre (7 Ara kararı): words.json (satır zamanları) varsa CTA'yı ("Devamı/Sıradaki/Kaçırmamak/abone") atar,
# son tam cümlenin bitişine +0.4 sn'de keser (0.3 sn fade-out). Hâlâ maks'ı aşarsa bir önceki cümle sonunda keser.
# words.json yoksa ve süre ≤40 sn ise olduğu gibi bırakır. Sessizlik araması YOK.
# Kullanım: python3 tiktok_hook.py in.mp4 "Kanca" out.mp4 [words.json]
import sys, subprocess, textwrap, os, re
from PIL import Image, ImageDraw, ImageFont

import json
src, hook, out = sys.argv[1:4]
WORDS = sys.argv[4] if len(sys.argv) > 4 else None
MAXS = 30.0
HOOKS = 3.0
W, H = 1080, 1920
F = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
CTA = {'devamı', 'sıradaki', 'kaçırmamak', 'abone', 'takip'}


def duration(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                        '-of', 'csv=p=0', path], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def cut_from_words(words_path, maxs):
    """Son tam cümlenin bitişi +0.4 sn; CTA kelimelerinden önce; maks'ı aşmayan en geç cümle sonu."""
    w = json.load(open(words_path, encoding='utf-8'))
    cta_idx = len(w)
    for i, row in enumerate(w):
        t = row[1].lower().strip('.,?!')
        if t in CTA:
            cta_idx = i
            break
    ends = [row[3] for row in w[:cta_idx] if row[1][-1:] in '.?!']
    for e in reversed(ends):
        if e + 0.4 <= maxs:
            return e + 0.4
    return None


dur = duration(src)
cut = None
if WORDS:
    if dur > MAXS:
        cut = cut_from_words(WORDS, MAXS)
        if cut is None:
            sys.exit('HATA: uygun cümle sonu yok, elle kırp')
        print('kesim', round(cut, 2), 's (kaynak', round(dur, 2), 's)')
else:
    if dur > 40.0:
        sys.exit(f'HATA: words.json yok ve {dur:.1f} sn > 40 sn')
    print('words.json yok, olduğu gibi', round(dur, 2), 's')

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
    fo = f",fade=t=out:st={cut-0.3:.2f}:d=0.3"
    ao_fade = f",afade=t=out:st={cut-0.3:.2f}:d=0.3"
else:
    fo = ao_fade = ''
vf = f"[0:v]null{fo}[v0];[v0][1:v]overlay=0:0:enable='lt(t,{HOOKS})'[vo]"
af = f"[0:a]anull{ao_fade}[ao]"
cmd += ['-filter_complex', vf + ';' + af, '-map', '[vo]', '-map', '[ao]',
        '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k',
        '-movflags', '+faststart', out]
subprocess.run(cmd, check=True)
os.remove(png)
od = duration(out)
print('tamam', out, round(od, 2), 's')
if od > MAXS + 0.01:
    print('UYARI: cikti 30 sn ustu', round(od, 2))
