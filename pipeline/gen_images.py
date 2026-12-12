# gen.py <prompts.json> <outdir> [W H steps]   SDXL base + SDXL-Lightning 8-step UNet (OpenRAIL++), CPU
import sys, json, time, re, torch
from diffusers import StableDiffusionXLPipeline, UNet2DConditionModel, EulerDiscreteScheduler
from safetensors.torch import load_file
P=json.load(open(sys.argv[1])); out=sys.argv[2]; W,H,ST=(int(x) for x in (sys.argv[3:6] if len(sys.argv)>5 else (768,1344,8)))
import os; MD=os.environ.get("KRONIK_MODELS","/opt/kronik/models")+"/sdxl"
torch.set_num_threads(4); dt=torch.bfloat16
unet=UNet2DConditionModel.from_config(MD+"/base/unet/config.json").to(dt); unet.load_state_dict(load_file(MD+"/sdxl_lightning_8step_unet.safetensors"))
pipe=StableDiffusionXLPipeline.from_pretrained(MD+"/base",unet=unet,torch_dtype=dt,variant="fp16")
pipe.enable_attention_slicing(); pipe.enable_vae_tiling()
pipe.scheduler=EulerDiscreteScheduler.from_config(pipe.scheduler.config,timestep_spacing="trailing")
STYLE=os.environ.get("IMG_STYLE",", detailed digital oil painting, historical illustration, cinematic, golden hour light, painterly")
NEG=""
for it in P:
    t=time.time(); g=torch.Generator().manual_seed(it.get("seed",1))
    # 12 Ara: guidance=0 olduğu için "no tower, no church" gibi ifadeler tersine çalışıp kule çizdiriyordu -> "no ..." parçalarını at
    pr=re.sub(r",\s*no [^,]*","",it["prompt"]+STYLE); pr=re.sub(r"\bno (text|letters)\b","",pr)
    im=pipe(pr,num_inference_steps=ST,guidance_scale=0,width=W,height=H,generator=g).images[0]
    im.save(f"{out}/{it['name']}.png"); print(it['name'],round(time.time()-t,1),"s",flush=True)
