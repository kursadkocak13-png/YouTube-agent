"""INIT=<klasör> verilirse her ağız şekli o klasördeki kukla karesinden (X.png) iyileştirilir (önerilen).
Karakterin GERÇEK çizilmiş ağız şekillerini üretir (SDXL inpaint, yerel/ücretsiz, OpenRAIL++).
Kullanım: KRONIK_MODELS=<km> /tmp/sdenv/bin/python viseme_uret.py <gorsel_2k.png> <kp_2k.json> <cikti_klasoru> [seed]
Çıktı: A.png E.png O.png U.png C.png (tam boy, tabanla aynı hizada; yalnız ağız bölgesi değişik) + mask.png"""
import sys, os, json, re, time, torch, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from diffusers import StableDiffusionXLInpaintPipeline, UNet2DConditionModel, EulerDiscreteScheduler
from safetensors.torch import load_file
IMG, KP, OUT = sys.argv[1:4]; SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 4242
os.makedirs(OUT, exist_ok=True)
base = Image.open(IMG).convert('RGB'); W, H = base.size
kp = np.array(json.load(open(KP))['kp68']); m = kp[48:68]
cx, cy = m[:, 0].mean(), kp[62:67, 1].mean(); MW = float(np.linalg.norm(kp[54] - kp[48])); cx, cy = float(cx), float(cy)
S = 1024; x0 = int(np.clip(cx - S / 2, 0, W - S)); y0 = int(np.clip(cy - S * 0.42, 0, H - S))
crop = base.crop((x0, y0, x0 + S, y0 + S))
# maske: dudaklar + çevresi (bıyık altı .. alt dudak altı)
mk = Image.new('L', (S, S), 0); d = ImageDraw.Draw(mk)
ex, ey = cx - x0, cy - y0
d.ellipse([ex - 0.8 * MW, ey - 0.36 * MW, ex + 0.8 * MW, ey + (0.95 if os.environ.get('INIT') else 0.62) * MW], fill=255)
mk = mk.filter(ImageFilter.GaussianBlur(MW * 0.06))
MD = os.environ.get('KRONIK_MODELS', '/opt/kronik/models') + '/sdxl'
torch.set_num_threads(4); dt = torch.bfloat16
unet = UNet2DConditionModel.from_config(MD + '/base/unet/config.json').to(dt); unet.load_state_dict(load_file(MD + '/sdxl_lightning_8step_unet.safetensors'))
pipe = StableDiffusionXLInpaintPipeline.from_pretrained(MD + '/base', unet=unet, torch_dtype=dt, variant='fp16')
pipe.enable_attention_slicing(); pipe.enable_vae_tiling()
pipe.scheduler = EulerDiscreteScheduler.from_config(pipe.scheduler.config, timestep_spacing='trailing')
ST = ', close-up of a middle-aged man with grey moustache and beard, detailed digital oil painting, painterly, warm candlelight'
V = {
    'A': ('mouth wide open while speaking the vowel A, upper teeth visible, dark open mouth, lips apart', 0.85),
    'E': ('mouth open in a wide speaking shape, lips stretched sideways, teeth slightly visible', 0.8),
    'O': ('lips rounded in an O shape while speaking, small round dark mouth opening', 0.8),
    'U': ('lips pushed forward and rounded, small round mouth opening, pursed lips', 0.75),
    'C': ('mouth slightly open while talking, lips slightly apart, a hint of teeth', 0.7),
}
only = os.environ.get('SADECE')
for k, (pr, stg) in V.items():
    if only and k not in only: continue
    t = time.time(); g = torch.Generator().manual_seed(SEED)
    src_full = Image.open(f"{os.environ['INIT']}/{k}.png").convert('RGB') if os.environ.get('INIT') else base
    crop = src_full.crop((x0, y0, x0 + S, y0 + S)); stg = float(os.environ.get('GUC', 0.5)) if os.environ.get('INIT') else stg
    im = pipe(pr + ST, image=crop, mask_image=mk, strength=stg, num_inference_steps=8, guidance_scale=0, width=S, height=S, generator=g).images[0]
    full = src_full.copy(); full.paste(Image.composite(im, crop, mk), (x0, y0)); full.save(f'{OUT}/{k}.png')
    print(k, round(time.time() - t, 1), 's', flush=True)
fm = Image.new('L', (W, H), 0); fm.paste(mk, (x0, y0)); fm.save(f'{OUT}/mask.png')
print('done')
