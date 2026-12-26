# Instagram hikâye görselleri (1080x1920, elle paylaşılır): python3 pipeline/hikaye_gorsel.py <plan.json>
# plan: {"<EP>": [[video, saniye, "dosya adı", [["satır","a|b|k"], ...], (isteğe bağlı) üstten kullanılacak yükseklik], ...]}  a=altın b=beyaz k=küçük altın
import json, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H = 1080, 1920; F = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
KOK = os.path.join(os.path.dirname(__file__), '..', 'indir', 'hikaye')
def yap(video, sn, cikti, satir, ust=None):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(sn), '-i', video, '-frames:v', '1', '/tmp/_hik.png'], check=True)
    im = Image.open('/tmp/_hik.png').convert('RGB'); assert im.size == (W, H), im.size
    y0, y1 = (ust - 160, ust) if ust else (1080, 1560)      # koyulaşma; ust verilirse altındaki altyazı tamamen kapanır
    m = Image.new('L', (1, H)); [m.putpixel((0, y), 0 if y < y0 else int((255 if ust else 215) * min(1, (y - y0) / (y1 - y0)))) for y in range(H)]
    im.paste(Image.new('RGB', (W, H), (10, 9, 14)), (0, 0), m.resize((W, H)))
    d = ImageDraw.Draw(im); y = 1610 - sum({'a': 100, 'b': 100, 'k': 78}[t] for _, t in satir)   # en alt 300 px Instagram arayüzüne ayrılı
    for s, t in satir:
        b = 48 if t == 'k' else 76; f = ImageFont.truetype(F, b)
        while d.textlength(s, font=f) > 940: b -= 2; f = ImageFont.truetype(F, b)
        d.text((W // 2, y + 50), s, font=f, fill=(255, 255, 255) if t == 'b' else (242, 186, 66), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0)); y += 78 if t == 'k' else 100
    os.makedirs(os.path.dirname(cikti), exist_ok=True); im.save(cikti, quality=95)
for ep, L in json.load(open(sys.argv[1])).items():
    for v, sn, ad, satir, *u in L: yap(v, sn, f'{KOK}/{ep}/{ad}.jpg', satir, *u)
