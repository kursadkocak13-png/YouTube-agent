# sabit.py <hedef.json> <önek> <ref.wav...> : satırları verilen sürede, referans sesle okutur
import sys,json,torch,numpy as np,soundfile as sf,librosa,difflib,re,os
from omnivoice.models.omnivoice import OmniVoice
from omnivoice.utils.dtype import tts_dtype_name
from faster_whisper import WhisperModel
torch.set_num_threads(4)
m=OmniVoice.from_pretrained('k2-fsa/OmniVoice',device_map='cpu',dtype=getattr(torch,tts_dtype_name('cpu')),allow_tokenizer_fallback=True); sr=m.sampling_rate; W=WhisperModel('small',device='cpu',compute_type='int8')
RT="Adam, elli okka barutun üstüne oturdu ve fitili yaktırdı. Ama bu bir idam değildi; Lâgari Hasan göğe çıkmak istiyordu."
c=lambda x:re.sub(r'[^a-zçğıöşü]','',x.replace('50','elli').replace('4.','dördüncü').replace('â','a').replace('Murat','Murad').replace('İ','i').lower())
def say(L,ref,seeds=(7,11,23,42),need=.95):
    D=L['end']-L['start']; best=None
    for sd in seeds:
        torch.manual_seed(sd); w=m.generate(text=L['text'],language='tr',ref_audio=ref,ref_text=RT,duration=round(D+.12,2))[0]; w=(w.squeeze().float().cpu().numpy() if hasattr(w,'cpu') else np.asarray(w).squeeze()).astype('float32')
        nz=np.where(np.abs(w)>.004)[0]; w=w[max(0,nz[0]-240):nz[-1]+2400]
        sg=list(W.transcribe(librosa.resample(w,orig_sr=sr,target_sr=16000),language='tr',beam_size=5)[0]); h=' '.join(s.text for s in sg); lp=np.mean([s.avg_logprob for s in sg]) if sg else -2
        r=difflib.SequenceMatcher(None,c(L['text']),c(h)).ratio(); s=r+.25*lp; print(os.path.basename(ref),sd,'oran',round(r,2),'puan',round(s,2),'süre',round(len(w)/sr,2),'/',round(D,2),h,flush=True)
        if best is None or s>best[0]: best=(s,w)
        if r>=need and lp>-.35: break
    return best[1]
if __name__=='__main__':
    J=json.load(open(sys.argv[1]))
    for ref in sys.argv[3:]:
        for i,L in enumerate(J): sf.write(f"{sys.argv[2]}_{os.path.basename(ref)[:-4]}_{i}.wav",say(L,ref,seeds=(7,11) if len(J)==1 else (7,11,23,42)),sr)
