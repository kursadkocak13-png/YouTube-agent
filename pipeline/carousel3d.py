# Kural docs/carousel_kurali.md: python3 pipeline/carousel3d.py plan.json cikti_dizini  → 1080x1350 jpg'ler
# plan: [[görsel, üstten kesim, [["satır","b|a|k"],...], (isteğe bağlı) "ust"=yazı üstte], ...]  b=beyaz a=altın k=küçük altın
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1350; F = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; G = (242, 186, 66)
P = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
for n, (p, y0, L, *u) in enumerate(P, 1):
    im = Image.open(p).convert('RGB'); assert im.size == (1080, 1920), (p, im.size)
    im = im.crop((0, y0, W, y0 + H)); h = sum(100 if t != 'k' else 74 for _, t in L); ys = 120 if u else H - 60 - h
    m = Image.new('L', (1, H)); [m.putpixel((0, y), int(235 * min(1, max(0, ((ys + h + 170 - y) / 170) if u else (y - (ys - 90)) / 90)))) for y in range(H)]
    im.paste(Image.new('RGB', (W, H), (10, 9, 14)), (0, 0), m.resize((W, H))); d = ImageDraw.Draw(im); y = ys
    for s, t in L:
        b = 46 if t == 'k' else 78; f = ImageFont.truetype(F, b)
        while d.textlength(s, font=f) > 960: b -= 2; f = ImageFont.truetype(F, b)
        d.text((W // 2, y + (37 if t == 'k' else 50)), s, font=f, fill=(255, 255, 255) if t == 'b' else G, anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0)); y += 74 if t == 'k' else 100
    f = ImageFont.truetype(F, 30); d.rounded_rectangle((26, 22, 280, 78), 28, fill=(16, 14, 20)); d.rounded_rectangle((W - 116, 22, W - 26, 78), 28, fill=(16, 14, 20)); d.text((44, 50), 'Divan Defteri', font=f, fill=G, anchor='lm', stroke_width=3, stroke_fill=(0, 0, 0)); d.text((W - 48, 50), f'{n}/{len(P)}', font=f, fill=(255, 255, 255), anchor='rm', stroke_width=3, stroke_fill=(0, 0, 0))
    im.save(f'{out}/{n:02d}.jpg', quality=95, subsampling=0)
