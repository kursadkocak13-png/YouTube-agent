# blend_tts.py <user_ref.wav> <app_ref.wav[,app2.wav,...]> <mix_prompt.wav> <wUser> <text.txt> <out_prefix>
# Blends two voices: speaker embeddings (T3 + S3Gen x-vector) mixed by weight; acoustic prompt = user 6s + app 4s.
import sys, os, json, re, difflib, torch, numpy as np, soundfile as sf, librosa
import torch.nn.functional as F
from chatterbox.mtl_tts import ChatterboxMultilingualTTS, Conditionals
from chatterbox.models.t3.modules.cond_enc import T3Cond
from faster_whisper import WhisperModel
ur,ar,mr,wu,txt,out=sys.argv[1:7]; wu=float(wu)
EX=float(os.environ.get("EXAG",0.68)); CFG=float(os.environ.get("CFG",0.38)); TEMP=float(os.environ.get("CB_TEMP",0.75)); MINR=float(os.environ.get("MINR",0.96))
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu"); sr=m.sr
def conds(p): m.prepare_conditionals(p,exaggeration=EX); return m.conds
U=conds(ur); AL=[conds(a) for a in ar.split(',')]; X=conds(mr)
class _A: pass
A=_A(); A.t3=_A(); A.t3.speaker_emb=torch.stack([c.t3.speaker_emb for c in AL]).mean(0); A.gen={'embedding':torch.stack([c.gen['embedding'] for c in AL]).mean(0)}
def mix(a,b): v=wu*a+(1-wu)*b; return v*(a.norm()*wu+b.norm()*(1-wu))/v.norm()
X.t3=T3Cond(speaker_emb=mix(U.t3.speaker_emb,A.t3.speaker_emb),cond_prompt_speech_tokens=X.t3.cond_prompt_speech_tokens,emotion_adv=EX*torch.ones(1,1,1))
X.gen['embedding']=mix(U.gen['embedding'],A.gen['embedding']); m.conds=X
W=WhisperModel("small",device="cpu",compute_type="int8")
ON=["","bir","iki","üç","dört","beş","altı","yedi","sekiz","dokuz"]; TE=["","on","yirmi","otuz","kırk","elli","altmış","yetmiş","seksen","doksan"]
def n2w(n):
    s=""; th,n=divmod(n,1000); h,n=divmod(n,100); t,o=divmod(n,10)
    if th: s+=("" if th==1 else ON[th])+"bin"
    if h: s+=("" if h==1 else ON[h])+"yüz"
    return s+TE[t]+ON[o]
key=lambda x: re.sub(r"[^a-zçğıöşü]","",re.sub(r"\d+",lambda mm:n2w(int(mm.group())),x.replace("İ","i").replace("I","ı").lower()))
parts=[];segs=[];t=0.0
for i,l in enumerate([l.strip() for l in open(txt) if l.strip()]):
    text,_,g=l.partition("|"); g=float(g) if g else 0.45; best=None
    for seed in (7,11,23,42):
        torch.manual_seed(seed); w=m.generate(text,language_id="tr",exaggeration=EX,cfg_weight=CFG,temperature=TEMP)[0].numpy()
        nz=np.where(np.abs(w)>0.01)[0]; w=w[max(0,nz[0]-240):nz[-1]+1200]
        hyp=' '.join(s.text for s in W.transcribe(librosa.resample(w,orig_sr=sr,target_sr=16000),language="tr",beam_size=5)[0])
        r=difflib.SequenceMatcher(None,key(text),key(hyp)).ratio(); print(f"{i} seed{seed} ratio={r:.2f} | {hyp.strip()}",flush=True)
        if best is None or r>best[0]: best=(r,w)
        if r>=MINR: break
    w=best[1]
    if i: parts.append(np.zeros(int(g*sr),np.float32)); t+=g
    segs.append(dict(text=text,start=round(t,3),end=round(t+len(w)/sr,3))); parts.append(w); t+=len(w)/sr
sf.write(out+".wav",np.concatenate(parts),sr); json.dump(segs,open(out+".json","w"),ensure_ascii=False,indent=1); print("total",round(t,2))
