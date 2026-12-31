import json,sys,urllib.request as u,os
from concurrent.futures import ThreadPoolExecutor as T
H={'User-Agent':'texture-fetch'}; O='/home/user/animasyon/doku/'
G=lambda p:json.load(u.urlopen(u.Request('https://api.polyhaven.com/files/'+p,headers=H),timeout=40))
def dl(j):
    url,f=j; f=os.path.normpath(O+f); assert f.startswith(O); os.makedirs(os.path.dirname(f),exist_ok=True)
    if not os.path.exists(f): d=u.urlopen(u.Request(url,headers=H),timeout=100).read(); open(f,'wb').write(d)
    return f[len(O):],os.path.getsize(f)
def is_(a):
    k,n=a
    try: q=G(n)
    except Exception as e: return [('ERR',n+str(e))]
    if k=='h': return [(q['hdri']['2k']['hdr']['url'],n+'.hdr')]
    if k=='t': return [(q[x]['2k']['jpg']['url'],f'{n}_{y}.jpg') for x,y in(('Diffuse','d'),('Rough','r'),('nor_gl','n')) if x in q]
    g=q['gltf'].get('1k') or list(q['gltf'].values())[0]; g=g['gltf']; return [(g['url'],f'model/{n}/{n}.gltf')]+[(v['url'],f'model/{n}/{p}') for p,v in g['include'].items()]
A=[('h',x) for x in sys.argv[1].split(',') if x]+[('t',x) for x in sys.argv[2].split(',') if x]+[('m',x) for x in sys.argv[3].split(',') if x]
with T(8) as e:
    J=[j for r in e.map(is_,A) for j in r]; [print(j) for j in J if j[0]=='ERR']; J=[j for j in J if j[0]!='ERR']
    for r in e.map(dl,J): print(*r)
