# align_words.py <voice.wav> <segs.json> <out_words.json>
# Real word timings: Whisper word timestamps aligned to the script words (so captions show the script's spelling).
import sys, json, re, difflib, librosa
from faster_whisper import WhisperModel
wav,segf,out=sys.argv[1:4]; S=json.load(open(segf))
a,_=librosa.load(wav,sr=16000); m=WhisperModel("medium",device="cpu",compute_type="int8")
ON=["","bir","iki","üç","dört","beş","altı","yedi","sekiz","dokuz"]; TE=["","on","yirmi","otuz","kırk","elli","altmış","yetmiş","seksen","doksan"]
def n2w(n):
    s=""; th,n=divmod(n,1000); h,n=divmod(n,100); t,o=divmod(n,10)
    if th: s+=("" if th==1 else ON[th])+"bin"
    if h: s+=("" if h==1 else ON[h])+"yüz"
    return s+TE[t]+ON[o]
def key(x): x=re.sub(r"\d+",lambda mm:n2w(int(mm.group())),x.replace("İ","i").replace("I","ı").lower()); return re.sub(r"[^a-zçğıöşüâîû]","",x)
OUT=[]
for si,s in enumerate(S):
    st,en=max(0,s['start']-0.15),s['end']+0.25
    hyp=[]
    for seg in m.transcribe(a[int(st*16000):int(en*16000)],language="tr",word_timestamps=True,beam_size=5,condition_on_previous_text=False)[0]:
        hyp+=[(key(w.word),st+w.start,st+w.end) for w in seg.words if key(w.word)]
    ref=s['text'].split(); rk=[key(w) for w in ref]
    # character-level alignment: map every script character to a time from the hypothesis characters
    hs="".join(h[0] for h in hyp); ht=[]
    for k,s0,e0 in hyp: n=len(k); ht+=[s0+(e0-s0)*i/max(1,n) for i in range(n)]
    rs="".join(rk); times=[None]*len(rs)
    for blk in difflib.SequenceMatcher(None,rs,hs,autojunk=False).get_matching_blocks():
        for i in range(blk.size): times[blk.a+i]=ht[blk.b+i]
    # word start = first matched char time; interpolate gaps
    pos=0; ws=[]
    for w,k in zip(ref,rk):
        tt=[t for t in times[pos:pos+len(k)] if t is not None]; ws.append(tt[0] if tt else None); pos+=len(k)
    known=[(i,t) for i,t in enumerate(ws) if t is not None]
    if not known: known=[(0,s['start'])]
    for i in range(len(ws)):
        if ws[i] is None:
            prev=[(j,t) for j,t in known if j<i]; nxt=[(j,t) for j,t in known if j>i]
            if prev and nxt: (j0,t0),(j1,t1)=prev[-1],nxt[0]; ws[i]=t0+(t1-t0)*(i-j0)/(j1-j0)
            elif prev: ws[i]=prev[-1][1]+0.25*(i-prev[-1][0])
            else: ws[i]=max(s['start'],nxt[0][1]-0.25*(nxt[0][0]-i))
    for i,w in enumerate(ref):
        e=ws[i+1] if i+1<len(ref) else s['end']; OUT.append((si,w,round(ws[i],3),round(max(e,ws[i]+0.08),3)))
    print(si,f"{sum(t is not None for t in times)}/{len(rs)} chars matched",flush=True)
json.dump(OUT,open(out,"w"),ensure_ascii=False)
