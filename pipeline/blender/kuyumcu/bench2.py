# her sahnenin orta karesi: puslu 5 ornek / pussuz 3 ornek (yarim boy); s2'de ardisik 5 tam boy kare
import sys,time,json
from shots import *
import look
P=json.load(open('plan.json')); DD={k:d for k,a,d in P['shots']}
def kur(n,sc_):
    sc,cam=start(5,sc_); up0=ALL[n](sc,cam,DD[n]); up0(0); look.uygula(sc,cam,**LK.get(n,{}))
    [setattr(m.cycles,'emission_sampling','NONE') for m in bpy.data.materials]; [setattr(o,'visible_camera',False) for o in sc.objects if o.type=='LIGHT']
    def r(tag,tt):
        a=time.time(); up0(tt); look.kamera(cam,tt,int(n[1:]),**LC.get(n,{})); sc.render.filepath=f'{os.getcwd()}/bn/{tag}.png'; bpy.ops.render.render(write_still=True); print('B',tag,round(time.time()-a,1),flush=True)
    return sc,r
if sys.argv[1]=='orta':
    for n in sys.argv[2:]:
        sc,r=kur(n,.5); r(n+'_a',DD[n]*.55); bpy.data.objects['hv'].hide_render=True; sc.cycles.samples=3; r(n+'_c',DD[n]*.55)
else:
    n=sys.argv[2]; sc,r=kur(n,1.0); bpy.data.objects['hv'].hide_render=True; sc.cycles.samples=3
    for i in range(5): r(f'{n}_t{i}',2+i/30)
