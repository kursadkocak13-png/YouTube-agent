# ses.py <metin.txt> <meta.json> : çok tok sesle kanca + satırlar; en iyi denemeyi seçer
import sys,json; A=sys.argv[1:]; from sabit import *
REF='ref.wav'; me=json.load(open(A[1])); L=[]
for x in open(A[0]).read().strip().split('\n'): t,_,g=x.partition('|'); L.append((t.strip(),float(g or .3)))
Y=lambda x:c(x.replace('1720','bin yedi yüz yirmi').replace('1.720','bin yedi yüz yirmi').replace('15','on beş').replace('1 saat','bir saat'))
def cek(tx,seeds=(7,42,3,19,5)):
    b=None; n=len(re.sub(r'[^a-zçğıöşü]','',tx.replace('İ','i').lower())); D=n/12.6+.25
    for sd in seeds:
        torch.manual_seed(sd); w=m.generate(text=tx,language='tr',ref_audio=REF,ref_text=RT,duration=round(D,2))[0]; w=(w.squeeze().float().cpu().numpy() if hasattr(w,'cpu') else np.asarray(w).squeeze()).astype('float32'); nz=np.where(np.abs(w)>.004)[0]; w=w[max(0,nz[0]-240):nz[-1]+1200]
        y=librosa.resample(w,orig_sr=sr,target_sr=16000); sg=list(W.transcribe(y,language='tr',beam_size=5)[0]); h=' '.join(s.text for s in sg); lp=np.mean([s.avg_logprob for s in sg]) if sg else -2; r=difflib.SequenceMatcher(None,Y(tx),Y(h)).ratio(); f0=float(np.nanmedian(librosa.pyin(y,fmin=55,fmax=350,sr=16000)[0])); s=r+.25*lp-max(0,f0-135)*.004
        print('T',sd,round(r,2),'f0',round(f0),'sn',round(len(w)/sr,2),'puan',round(s,2),h,flush=True)
        if b is None or s>b[0]: b=(s,w)
        if r>=.96 and lp>-.35 and f0<140: break
    return b[1]
w=cek(me['hook_say']+'.'); sf.write('h.wav',w,sr); json.dump([dict(text=me['hook_say']+'.',start=0,end=round(len(w)/sr,3))],open('h.json','w'),ensure_ascii=False)
t=0; o=[]; J=[]
for i,(tx,g) in enumerate(L):
    if i: o.append(np.zeros(int(g*sr),'float32')); t+=int(g*sr)/sr
    w=cek(tx); J.append(dict(text=tx,start=round(t,3),end=round(t+len(w)/sr,3))); o.append(w); t+=len(w)/sr
sf.write('b.wav',np.concatenate(o),sr); json.dump(J,open('b.json','w'),ensure_ascii=False,indent=1); print('BITTI',round(t,2))
