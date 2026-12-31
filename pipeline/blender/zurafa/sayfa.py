import sys,time; from zurafa import *
def cek(ad,yon,cam,to,lens,w,h,spp=16,**k):
    sc,c=start(spp,1); sc.render.resolution_x=w; sc.render.resolution_y=h; wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(.10,.16,.26,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.55
    a=time.time(); z=Zurafa(); print('kur',time.time()-a); a=time.time(); z.at(.4,yon=yon,**k); print('at',time.time()-a)
    if '--yag' in sys.argv: z.yagmurluk(); z.at(.4,yon=yon,**dict(k,yuru=.15))
    box((0,0,-.01),(30,30,.02),mat('zemin','#3b5270',.9),None); 
    for p,e,col,s in(((-3,-4,5.5),420,'#ffdcb4',1.6),((4,-3,3),70,'#a9c8ff',3),((2,4,5),420,'#9cc4ff',1.5)): l=light('AREA',p,e,col,s); aim(l,(0,-.4,2.3)); l.visible_camera=False
    c.location=cam; aim(c,to); c.data.lens=lens; sc.render.filepath=ad; a=time.time(); bpy.ops.render.render(write_still=True); print(ad,round(time.time()-a,1))
Y=dict(yag=(.75,(0,-9,2.6),(.2,0,2.05),46,540,960),on=(0,(0,-9,2.6),(0,0,2.05),50,540,960),yan=(1.57,(0,-9,2.6),(.3,0,2.05),50,540,960),uc=(.7,(0,-9,2.6),(.2,0,2.05),50,540,960),yuz=(.35,(0,-3.6,3.75),(.22,-.8,3.68),50,960,960))
n=sys.argv[1]; y=Y[n]; cek('sy_'+n+'.png',y[0],*y[1:],**(dict(bas=(0,0,0)) if n!='yuz' else dict(bas=(.05,-.15,.06),bak=(.1,0))))
