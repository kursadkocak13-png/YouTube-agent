import json,sys,urllib.request as u,os
from concurrent.futures import ThreadPoolExecutor as T
G=lambda p:json.load(u.urlopen(u.Request('https://api.polyhaven.com/files/'+p,headers={'User-Agent':'texture-fetch'}),timeout=40))
O='/home/user/animasyon/doku/'; os.makedirs(O,exist_ok=True)
def dl(url,f):
    if not os.path.exists(O+f): open(O+f,'wb').write(u.urlopen(u.Request(url,headers={'User-Agent':'texture-fetch'}),timeout=100).read())
    return f,os.path.getsize(O+f)
J=[]
for h in('artist_workshop','hayloft'): J.append((G(h)['hdri']['2k']['hdr']['url'],h+'.hdr'))
for t in('brown_leather','rough_linen','caban','velour_velvet','wood_table_worn','clay_plaster','metal_plate_02'):
    f=G(t)
    for k,n in(('Diffuse','d'),('Rough','r'),('nor_gl','n')):
        q=f.get(k)
        if q: J.append((q['2k']['jpg']['url'],f'{t}_{n}.jpg'))
with T(6) as ex:
    for r in ex.map(lambda j:dl(*j),J): print(*r)
