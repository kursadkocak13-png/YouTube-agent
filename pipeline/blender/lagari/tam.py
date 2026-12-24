import sys,json,os; sys.argv=['x']; sys.path.insert(0,'ses')
from sabit import *
REF='ses/2_cok_tok.wav'
def cek(text,D,key,seeds,must=()):
    best=None
    for tx in ([text] if isinstance(text,str) else text):
        for sd in seeds:
            torch.manual_seed(sd); w=m.generate(text=tx,language='tr',ref_audio=REF,ref_text=RT,duration=round(D+.1,2))[0]; w=(w.squeeze().float().cpu().numpy() if hasattr(w,'cpu') else np.asarray(w).squeeze()).astype('float32')
            nz=np.where(np.abs(w)>.004)[0]; w=w[max(0,nz[0]-240):nz[-1]+1200]; sg=list(W.transcribe(librosa.resample(w,orig_sr=sr,target_sr=16000),language='tr',beam_size=5)[0]); h=' '.join(s.text for s in sg); lp=np.mean([s.avg_logprob for s in sg]) if sg else -2
            r=difflib.SequenceMatcher(None,c(key),c(h)).ratio(); ok=all(any(a in h.lower() for a in q.split('/')) for q in must); f0=float(np.nanmedian(librosa.pyin(librosa.resample(w,orig_sr=sr,target_sr=16000),fmin=55,fmax=350,sr=16000)[0])); L=len(w)/sr
            s=r+.25*lp+(.15 if ok else 0)-max(0,f0-135)*.004-max(0,L-D-.12)*2; print('T',round(r,2),'ok' if ok else '--','f0',round(f0),'sn',round(L,2),'/',round(D,2),'puan',round(s,2),h,flush=True)
            if best is None or s>best[0]: best=(s,w)
            if ok and r>=.95 and lp>-.35 and f0<140 and L<D+.12: return best
    return best
H=json.load(open('eski_ses/h.json')); B=json.load(open('eski_ses/b.json'))
b=cek([H[0]['text'],'Adam, elli okka, barutun üstüne oturdu ve fitili yaktırdı.'],3.95,H[0]['text'],(7,42,3,19,5),('okka','fitili','50/elli')); print('SEC h',round(b[0],2),flush=True); sf.write('h.wav',b[1],sr)
MUST={0:('idam','göğe'),1:('şenlik','izliyordu'),2:('evliya','kollu','padişahla'),3:('fişek','fırladı'),4:('barut','kapkara'),5:('kartal','süzülerek'),6:('kıyıya','akçe'),7:('uçuş','masalı')}
o=np.zeros(int(35.3*sr),'float32')
for i,l in enumerate(B):
    s,w=cek(l['text'],l['end']-l['start'],l['text'],(7,42,3,19),MUST[i]); print('SEC',i,round(s,2),flush=True); a=int(l['start']*sr); o[a:a+len(w)]+=w[:len(o)-a]; l['end']=round(l['start']+len(w)/sr,3); sf.write(f'ses/b2_{i}.wav',w,sr)
sf.write('b.wav',o,sr); json.dump(B,open('b.json','w'),ensure_ascii=False,indent=1); print('BITTI')
