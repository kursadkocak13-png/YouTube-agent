# bayrak_harmoni.py <arka.png> <çıktı.png> x top h ground [güç]
# 15 Ara (kullanıcı: "bayraklar çok yapay duruyor"): resmî ölçülü bayrak (turk_bayragi.py) sahneye konur, sonra
# yalnız bayrak+direk bölgesi SDXL img2img ile düşük güçte (0,35) yeniden boyanır: kumaş kıvrımı, fırça dokusu,
# sahne ışığı tabloya uyar; düşük güç sayesinde ay-yıldız yeri ve oranı korunur. Sonuç yumuşak maskeyle birleştirilir.
import sys, os, numpy as np, torch
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import turk_bayragi as tb
BG, OUT = sys.argv[1:3]; x, top, h, ground = (float(v) for v in sys.argv[3:7]); ST = float(sys.argv[7]) if len(sys.argv) > 7 else 0.35
tmp = OUT + '.ham.png'
tb.compose(BG, tmp, x, top, h, ground)
src = Image.open(tmp).convert('RGB'); W, H = src.size; os.remove(tmp)
# bayrak + direk bölgesi maskesi
G = h * H; L = 1.5 * G * 0.93
x0, x1 = int(x * W - 0.03 * W), int(min(W, x * W + L + 0.05 * W)); y0, y1 = int(max(0, top * H - 0.06 * H)), int(min(H, ground * H + 0.02 * H))
mask = Image.new('L', (W, H), 0); m = np.zeros((H, W), np.uint8); m[y0:y1, x0:x1] = 255
mask = Image.fromarray(m).filter(ImageFilter.GaussianBlur(18))
from diffusers import StableDiffusionXLImg2ImgPipeline, UNet2DConditionModel, EulerDiscreteScheduler
from safetensors.torch import load_file
MD = os.environ.get("KRONIK_MODELS", "/tmp/kronikmodels") + "/sdxl"; torch.set_num_threads(4); dt = torch.bfloat16
unet = UNet2DConditionModel.from_config(MD + "/base/unet/config.json").to(dt); unet.load_state_dict(load_file(MD + "/sdxl_lightning_8step_unet.safetensors"))
pipe = StableDiffusionXLImg2ImgPipeline.from_pretrained(MD + "/base", unet=unet, torch_dtype=dt, variant="fp16")
pipe.enable_attention_slicing(); pipe.enable_vae_tiling()
pipe.scheduler = EulerDiscreteScheduler.from_config(pipe.scheduler.config, timestep_spacing="trailing")
pr = os.environ.get('FLAG_PROMPT', "red silk flag with white crescent and star waving in the wind on a wooden flagpole, soft cloth folds, wind, "
     "classical oil painting, visible brush strokes, painterly, golden hour light, cinematic")
g = torch.Generator().manual_seed(int(os.environ.get('FLAG_SEED', 5)))
out = pipe(pr, image=src, strength=ST, num_inference_steps=8, guidance_scale=0, generator=g).images[0].resize((W, H))
Image.composite(out, src, mask).save(OUT)
