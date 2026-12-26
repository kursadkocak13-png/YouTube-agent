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
K={'kadin':('female, middle-aged, high pitch',"Aman komşular, koşun! Fil bahçeye girdi, lahanaları yedi, çamaşırları da devirdi!",11),
   'koylu2':('male, middle-aged, moderate pitch',"Vay başımıza gelenler! Koca fil geldi, samanlığı da yedi, ahırı da yıktı!",31),
   'timur':('male, middle-aged, very low pitch',"Ben Timur'um. Ordum dağları aştı, şehirler önümde eğildi. Şimdi söyle bakalım, derdin nedir?",19),
   'hoca':('male, elderly, moderate pitch',"Efendim, ben fakir bir hocayım. Eşeğime biner, köy köy gezerim, herkese de güler geçerim.",5),
   'koylu':('male, young adult, high pitch',"Hocam, köyün bütün ekini gitti! Ne olur bize yardım et, sen konuş, biz arkandayız!",23)}
R={}
for k,(ins,t,s) in K.items():
    f=f'ses/{k}.wav'
    if not os.path.exists(f): print('REF',k); sf.write(f,uret(t,(s,s+30,s+60),.95,instruct=ins,speed=.95),sr)
    R[k]=(f,t)
D=[l.strip().split('|') for l in open('diyalog.txt') if l.strip()]
def canli(T,seeds,**k):      # anlaşılır okumalar içinden tonu en hareketli olan
    best=None
    for sd in seeds:
        torch.manual_seed(sd); w=m.generate(text=T,language='tr',**k)[0]; w=(w.squeeze().float().cpu().numpy() if hasattr(w,'cpu') else np.asarray(w).squeeze()).astype('float32'); nz=np.where(np.abs(w)>.003)[0]; w=w[max(0,nz[0]-240):nz[-1]+6000]
        h=' '.join(s.text for s in W.transcribe(librosa.resample(w,orig_sr=sr,target_sr=16000),language='tr')[0]); r=difflib.SequenceMatcher(None,c(T),c(h)).ratio(); f=librosa.yin(w,fmin=70,fmax=420,sr=sr); e=librosa.feature.rms(y=w,frame_length=2048,hop_length=512)[0][:len(f)]; f=f[:len(e)][e>.25*e.max()]; v=float(np.std(12*np.log2(f/np.median(f)))); p=min(r,.97)*20+min(v,6)
        print(sd,round(r,2),'sn',round(len(w)/sr,2),'canlılık',round(v,1),h,flush=True)
        if best is None or p>best[0]: best=(p,w,r)
        if len(seeds)>1 and sd==seeds[1] and best[2]>=.95: break
    return best[1]
for ad,_,k,t in sorted(D,key=lambda x:x[1]):
    f=f'lines/{ad}.npy'
    if os.path.exists(f): continue
    print('SATIR',ad,k,t,flush=True); r,rt=R[k]; np.save(f,canli(t.replace('yetiş,','yetiş!'),(23,42,7),ref_audio=r,ref_text=rt,speed=1.0))
print('BITTI')
