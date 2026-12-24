import sys,torch,numpy as np,soundfile as sf,librosa,difflib,re,time
from omnivoice.models.omnivoice import OmniVoice
from omnivoice.utils.dtype import tts_dtype_name
from faster_whisper import WhisperModel
torch.set_num_threads(4)
m=OmniVoice.from_pretrained('k2-fsa/OmniVoice',device_map='cpu',dtype=getattr(torch,tts_dtype_name('cpu')),allow_tokenizer_fallback=True); sr=m.sampling_rate; W=WhisperModel('small',device='cpu',compute_type='int8')
T="Adam, elli okka barutun üstüne oturdu ve fitili yaktırdı. Ama bu bir idam değildi; Lâgari Hasan göğe çıkmak istiyordu."
V={'1_tok':('male, middle-aged, low pitch',7),'2_cok_tok':('male, middle-aged, very low pitch',11),'3_yasli':('male, elderly, low pitch',7),'4_genc':('male, young adult, moderate pitch',23)}
for k,(ins,seed) in V.items():
    a=time.time(); best=None
    for sd in (seed,seed+30):
        torch.manual_seed(sd); w=m.generate(text=T,language='tr',instruct=ins,speed=.92)[0]; w=(w.squeeze().float().cpu().numpy() if hasattr(w,'cpu') else np.asarray(w).squeeze()).astype('float32')
        h=' '.join(s.text for s in W.transcribe(librosa.resample(w,orig_sr=sr,target_sr=16000),language='tr')[0]); c=lambda x:re.sub(r'[^a-zçğıöşü]','',x.replace('50','elli').replace('İ','i').lower()); r=difflib.SequenceMatcher(None,c(T),c(h)).ratio(); f0=librosa.yin(w,fmin=60,fmax=350,sr=sr); print(k,sd,round(r,2),'sn',round(len(w)/sr,1),'f0',round(float(np.median(f0))),h,round(time.time()-a),flush=True)
        if best is None or r>best[0]: best=(r,w)
        if r>.93: break
    sf.write(f'ses/{k}.wav',best[1],sr)
