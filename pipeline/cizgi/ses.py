# ses.py : 121 çizgi film sesleri. Anlatıcı refB (kanalın sesi); karakterler: önce ses tasarımı referansı, sonra o referansla satır.
import torch,numpy as np,soundfile as sf,librosa,difflib,re,time,os
from omnivoice.models.omnivoice import OmniVoice
from omnivoice.utils.dtype import tts_dtype_name
from faster_whisper import WhisperModel
torch.set_num_threads(4)
B='/tmp/claude-0/-home-user/3c91146d-69c5-5fe2-a11d-47145543bfdf/scratchpad/v2/refB.wav'
m=OmniVoice.from_pretrained('k2-fsa/OmniVoice',device_map='cpu',dtype=getattr(torch,tts_dtype_name('cpu')),allow_tokenizer_fallback=True); sr=m.sampling_rate; W=WhisperModel('small',device='cpu',compute_type='int8')
c=lambda x:re.sub(r'[^a-zçğıöşü]','',x.replace('İ','i').replace('I','ı').lower().replace('100','yüz'))
def uret(T,seeds,mn,**k):
    best=None
    for sd in seeds:
        torch.manual_seed(sd); w=m.generate(text=T,language='tr',**k)[0]; w=(w.squeeze().float().cpu().numpy() if hasattr(w,'cpu') else np.asarray(w).squeeze()).astype('float32')
        nz=np.where(np.abs(w)>.003)[0]; w=w[max(0,nz[0]-240):nz[-1]+6000]
        h=' '.join(s.text for s in W.transcribe(librosa.resample(w,orig_sr=sr,target_sr=16000),language='tr')[0]); r=difflib.SequenceMatcher(None,c(T),c(h)).ratio()
        print(sd,round(r,2),'sn',round(len(w)/sr,2),'f0',round(float(np.median(librosa.yin(w,fmin=60,fmax=350,sr=sr)))),h,flush=True)
        if best is None or r>best[0]: best=(r,w)
        if r>=mn: break
    return best[1]
K={'timur':('male, middle-aged, very low pitch',"Ben Timur'um. Ordum dağları aştı, şehirler önümde eğildi. Şimdi söyle bakalım, derdin nedir?",19),
   'hoca':('male, elderly, moderate pitch',"Efendim, ben fakir bir hocayım. Eşeğime biner, köy köy gezerim, herkese de güler geçerim.",5),
   'koylu':('male, young adult, high pitch',"Hocam, köyün bütün ekini gitti! Ne olur bize yardım et, sen konuş, biz arkandayız!",23)}
R={}
for k,(ins,t,s) in K.items():
    f=f'ses/{k}.wav'
    if not os.path.exists(f): print('REF',k); sf.write(f,uret(t,(s,s+30,s+60),.95,instruct=ins,speed=.95),sr)
    R[k]=(f,t)
L=[l.strip().split('|')[0] for l in open('/home/user/youtube-agent/episodes/121_timurun_fili/metin.txt') if l.strip()]
A=[('b',"Nasreddin Hoca, Timur'un karşısında yapayalnız kaldı.")]+list(zip(['b','b','koylu','b','timur','hoca','b','b'],L))
for i,(k,t) in enumerate(A):
    f=f'lines/{i:03d}.npy'
    if os.path.exists(f): continue
    print('SATIR',i,k,flush=True); r,rt=(B,open(B+'.txt').read().strip()) if k=='b' else R[k]
    np.save(f,uret(t,(23,42,7),.97,ref_audio=r,ref_text=rt,speed=.92 if k=='b' else .95))
print('BITTI')
