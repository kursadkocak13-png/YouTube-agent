# voice_edit.py <raw.wav> <spec.json> <out_prefix>
# spec: {"sentences":[{"text":..,"span":[a,b],"gap_before":0.45}], "silences":[[a,b],...]}
import sys, json, subprocess, numpy as np, soundfile as sf
raw, specf, out = sys.argv[1:4]; spec=json.load(open(specf)); D=__file__.rsplit('/',1)[0]
subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af','highpass=f=60','-ar','48000',out+'_hp.wav'],check=True)
subprocess.run(['python3',D+'/dfn.py',out+'_hp.wav',out+'_df.wav'],check=True,capture_output=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',out+'_df.wav','-af','highpass=f=80,equalizer=f=250:t=q:w=1.2:g=-2.5,equalizer=f=3500:t=q:w=1.5:g=2,equalizer=f=7000:t=q:w=2:g=-1.5,'
  'agate=threshold=0.006:ratio=4:range=0.1:attack=3:release=150,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150:makeup=1.5,loudnorm=I=-16:TP=-1.5:LRA=8','-ar','48000',out+'_clean.wav'],check=True)
a,sr=sf.read(out+'_clean.wav'); SIL=spec.get('silences',[]); pad=0.08; parts=[]; segs=[]; t=0.0
def fade(c):
    f=int(0.012*sr); c[:f]*=np.linspace(0,1,f); c[-f:]*=np.linspace(1,0,f); return c
for i,s in enumerate(spec['sentences']):
    x,y=s['span']; x=max(0,x-pad); y=min(len(a)/sr,y+pad)
    if i: g=s.get('gap_before',0.45); parts.append(np.zeros(int(g*sr))); t+=g
    # compress long internal pauses
    cuts=[(p,q) for p,q in SIL if p>x+0.05 and q<y-0.05 and q-p>0.45]; st=x; start=t
    for p,q in cuts:
        c=a[int(st*sr):int((p+0.15)*sr)].copy(); parts.append(c); t+=len(c)/sr; st=q-0.15
    c=a[int(st*sr):int(y*sr)].copy(); parts.append(c); t+=len(c)/sr
    segs.append(dict(text=s['text'],start=round(start,3),end=round(t,3)))
v=np.concatenate([fade(p) if len(p) and p.any() else p for p in parts]); sf.write(out+'.wav',v,sr)
json.dump(segs,open(out+'.json','w'),ensure_ascii=False,indent=1); print(round(len(v)/sr,2),'s')
