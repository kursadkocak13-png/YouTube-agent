#!/usr/bin/env python3
# paketle.py <cikti.mp4> <dosya.wav ...>  : sesleri TEK mp4'e kayıpsız (ALAC) koyar, her ses ayrı kanalda, adı başlıkta.
# paketle.py --ac <yedek.mp4> [kök=/]      : aynı dosyaları eski yerlerine geri açar.
import subprocess as sp,sys,json,os
def pr(f): return json.loads(sp.run(['ffprobe','-v','error','-show_streams','-of','json',f],capture_output=True,text=True,check=True).stdout)['streams']
if sys.argv[1]=='--ac':
    f=sys.argv[2]; k=sys.argv[3] if len(sys.argv)>3 else '/'
    for i,s in enumerate(x for x in pr(f) if x['codec_type']=='audio'):
        ad=s['tags']['handler_name']; assert ad.startswith('/home/user/animasyon/') and '..' not in ad,ad
        p=os.path.join(k,ad.lstrip('/')); os.makedirs(os.path.dirname(p),exist_ok=True); sp.run(['ffmpeg','-v','error','-y','-i',f,'-map',f'0:a:{i}','-c:a','pcm_s16le',p],check=True); print(p)
else:
    out,L=sys.argv[1],[os.path.abspath(x) for x in sys.argv[2:]]; c=['ffmpeg','-v','error','-y','-f','lavfi','-i','color=black:s=640x360:r=10:d=10']
    for f in L: c+=['-i',f]
    c+=['-map','0:v']
    for i,f in enumerate(L): c+=['-map',f'{i+1}:a',f'-metadata:s:a:{i}',f'handler_name={f}']
    sp.run(c+['-c:v','libx264','-pix_fmt','yuv420p','-c:a','alac','-sample_fmt','s16p',out],check=True); print(out,os.path.getsize(out),len(L),'ses')
