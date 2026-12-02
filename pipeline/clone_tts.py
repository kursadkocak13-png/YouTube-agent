# cb_tts.py <ref.wav> <text.txt> <out_prefix>  - Chatterbox Multilingual (MIT) Turkish voice clone
# one sentence per line, optional "|gap". Each take is checked with Whisper; bad takes are regenerated.
import sys, json, time, re, difflib, torch, numpy as np, soundfile as sf, librosa
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from faster_whisper import WhisperModel
ref,txt,out=sys.argv[1:4]
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu"); sr=m.sr; W=WhisperModel("small",device="cpu",compute_type="int8")
ON=["","bir","iki","üç","dört","beş","altı","yedi","sekiz","dokuz"]; TE=["","on","yirmi","otuz","kırk","elli","altmış","yetmiş","seksen","doksan"]
def n2w(n):
    s=""; th,n=divmod(n,1000); h,n=divmod(n,100); t,o=divmod(n,10)
    if th: s+=("" if th==1 else ON[th])+"bin"
    if h: s+=("" if h==1 else ON[h])+"yüz"
    return s+TE[t]+ON[o]
def key(x):
    x=re.sub(r"\d+",lambda mm:n2w(int(mm.group())),x.replace("İ","i").replace("I","ı").lower())
    return re.sub(r"[^a-zçğıöşü]","",x)
parts=[];segs=[];t=0.0
for i,l in enumerate([l.strip() for l in open(txt) if l.strip()]):
    text,_,g=l.partition("|"); g=float(g) if g else 0.45
    best=None
    import os
    cache=f"{out}_lines/{i:03d}.npy"; os.makedirs(f"{out}_lines",exist_ok=True)
    if os.path.exists(cache) and open(cache+'.txt').read()==text: best=(0,np.load(cache)); print(f"{i} cached",flush=True)
    has_num=bool(re.search(r"\d|\b(bin|yüz|on|yirmi|otuz|kırk|elli|altmış|yetmiş|seksen|doksan)\b",text.lower()))
    seeds=(7,11,23,42,5,17,29,61)[:int(os.environ.get("TAKES",4))+(3 if has_num else 0)]
    for seed in ([] if best else seeds):
        torch.manual_seed(seed); w=m.generate(text,language_id="tr",audio_prompt_path=ref,exaggeration=float(__import__("os").environ.get("EXAG",0.5)),cfg_weight=float(__import__("os").environ.get("CFG",0.5)),temperature=float(__import__("os").environ.get("CB_TEMP",0.7)))[0].numpy()
        nz=np.where(np.abs(w)>0.01)[0]; w=w[max(0,nz[0]-240):nz[-1]+1200]
        sg=list(W.transcribe(librosa.resample(w,orig_sr=sr,target_sr=16000),language="tr",beam_size=5)[0])
        hyp=' '.join(x.text for x in sg); lp=float(np.mean([x.avg_logprob for x in sg])) if sg else -2
        r=difflib.SequenceMatcher(None,key(text),key(hyp)).ratio()
        sc=r+0.25*lp   # accuracy + Whisper confidence: garbled / warbly takes score low on confidence
        print(f"{i} seed{seed} ratio={r:.2f} lp={lp:.2f} score={sc:.3f} | {hyp.strip()}",flush=True)
        if best is None or sc>best[0]: best=(sc,w)
        if not has_num and r>=float(os.environ.get("MINR",0.9)) and lp>-0.25: break
    w=best[1]; print(f'{i} chose score={best[0]:.3f}',flush=True); np.save(cache,w); open(cache+'.txt','w').write(text)
    if i: parts.append(np.zeros(int(g*sr),np.float32)); t+=g
    segs.append(dict(text=text,start=round(t,3),end=round(t+len(w)/sr,3))); parts.append(w); t+=len(w)/sr
sf.write(out+".wav",np.concatenate(parts),sr); json.dump(segs,open(out+".json","w"),ensure_ascii=False,indent=1); print("total",round(t,2))
