# img2img.py <jobs.json> <outdir>   jobs: [{name, init, prompt, strength, seed}]
# Paint over an accurate 3D render with SDXL-Lightning so shapes stay correct and style matches the episode.
import sys, json, time, os, torch
from PIL import Image
from diffusers import StableDiffusionXLImg2ImgPipeline, UNet2DConditionModel, EulerDiscreteScheduler
from safetensors.torch import load_file
MD=os.environ.get("KRONIK_MODELS","/opt/kronik/models")+"/sdxl"; J=json.load(open(sys.argv[1])); out=sys.argv[2]
torch.set_num_threads(4); dt=torch.bfloat16
unet=UNet2DConditionModel.from_config(MD+"/base/unet/config.json").to(dt); unet.load_state_dict(load_file(MD+"/sdxl_lightning_8step_unet.safetensors"))
pipe=StableDiffusionXLImg2ImgPipeline.from_pretrained(MD+"/base",unet=unet,torch_dtype=dt,variant="fp16"); pipe.enable_attention_slicing(); pipe.enable_vae_tiling()
pipe.scheduler=EulerDiscreteScheduler.from_config(pipe.scheduler.config,timestep_spacing="trailing")
STYLE=", detailed digital oil painting, historical illustration, cinematic, golden hour light, painterly"
for j in J:
    t=time.time(); init=Image.open(j["init"]).convert("RGB").resize((768,1344))
    im=pipe(j["prompt"]+STYLE,image=init,strength=j.get("strength",0.5),num_inference_steps=8,guidance_scale=0,generator=torch.Generator().manual_seed(j.get("seed",1))).images[0]
    im.save(f"{out}/{j['name']}.png"); print(j['name'],round(time.time()-t,1),"s",flush=True)
