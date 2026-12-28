import re
import json,sys,cairo; sys.path.insert(0,'/home/user/youtube-agent/pipeline')
from anim_lib import PAL,text
L=json.load(open('b.json')); P=json.load(open('plan.json')); out=[]
from itertools import combinations
def split(t,n=26):   # en az satır, dengeli uzunluk
    w=t.split()
    for k in range(1,6):
        B=[]
        for c in combinations(range(1,len(w)),k-1):
            c=(0,)+c+(len(w),); R=[' '.join(w[a:b]) for a,b in zip(c,c[1:])]; m=max(map(len,R))
            if m<=n: B.append((m,R))
        if B: return min(B)[1]
YER={0:(442,1000),4:(360,885)}   # yaprağın / mum numaralarının üstüne binmesin
for i,l in enumerate(L):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920); c=cairo.Context(s); c.scale(1.5,1.5); R=[q.replace('~',' ') for q in split(re.sub(r' (m[üuıi][,?]?)(?= |$)',r'~\1',l['text']).replace('1 Ocak','1~Ocak'))]
    for j,q in enumerate(R): text(c,q,YER.get(i,(360,1000))[0],YER.get(i,(360,1000))[1]+j*48-(24 if len(R)>2 else 0),38,PAL['gold'] if j==len(R)-1 else PAL['cream'],stroke=6)
    s.write_to_png(f'cap{i}.png'); a=max(0,l['start']-.08); b=(L[i+1]['start']-.1) if i+1<len(L) else P['BD']; out.append((a,b)); print(i,R)
json.dump(out,open('cap.json','w'))
