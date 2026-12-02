# upscale.py <in_dir> <out_dir> <RealESRGAN_x2plus.pth>
# Real-ESRGAN x2 (BSD-3, ücretsiz) ile görselleri 2 kat büyütür: 768x1344 -> 1536x2688.
# Full HD (1080x1920) karelerde zoom/pan sırasında bile gerçek detay kalır. Var olan çıktılar atlanır.
import sys, os, glob, time, numpy as np, torch
from PIL import Image
from spandrel import ModelLoader
IN, OUT, W = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
torch.set_num_threads(4)
m = ModelLoader().load_from_file(W).model.eval()
TILE, PAD = 256, 16
@torch.no_grad()
def up(im):
    x = torch.from_numpy(np.asarray(im, np.float32) / 255).permute(2, 0, 1)[None]
    _, _, h, w = x.shape; y = torch.zeros(1, 3, h * 2, w * 2)
    for t in range(0, h, TILE):
        for l in range(0, w, TILE):
            t0, l0 = max(0, t - PAD), max(0, l - PAD); t1, l1 = min(h, t + TILE + PAD), min(w, l + TILE + PAD)
            o = m(x[:, :, t0:t1, l0:l1]).clamp(0, 1)
            th, tw = min(TILE, h - t), min(TILE, w - l)
            y[:, :, 2*t:2*(t+th), 2*l:2*(l+tw)] = o[:, :, 2*(t-t0):2*(t-t0+th), 2*(l-l0):2*(l-l0+tw)]
    return Image.fromarray((y[0].permute(1, 2, 0).numpy() * 255 + 0.5).astype(np.uint8))
for f in sorted(glob.glob(IN + '/*.png')):
    o = OUT + '/' + os.path.basename(f)
    if os.path.exists(o): continue
    t = time.time(); up(Image.open(f).convert('RGB')).save(o); print('up', os.path.basename(f), round(time.time() - t, 1), 's', flush=True)
