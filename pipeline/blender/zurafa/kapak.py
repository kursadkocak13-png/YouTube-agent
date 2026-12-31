# kapak.py : yağmurluklu sahneden kapak (1080x1920), üstte tek ifade
import sys,subprocess,cairo,numpy as np; sys.path.insert(0,'/home/user/youtube-agent/pipeline')
from anim_lib import PAL,text,rgb
from PIL import Image
subprocess.run("ffmpeg -v error -y -i v_s4.mp4 -vf \"select='eq(n,54)',eq=gamma=1.16:saturation=1.12:contrast=1.04\" -frames:v 1 kp.png",shell=True,check=True)
a=np.array(Image.open('kp.png').convert('RGB')); b=np.dstack([a[...,2],a[...,1],a[...,0],np.full(a.shape[:2],255,np.uint8)]).copy()
s=cairo.ImageSurface.create_for_data(memoryview(b),cairo.FORMAT_ARGB32,1080,1920); c=cairo.Context(s); c.scale(1.5,1.5)
text(c,'41',215,400,230,PAL['gold'],serif=True,stroke=14); text(c,'GÜN',215,530,120,PAL['cream'],serif=True,stroke=11)
b=np.ndarray((1920,1080,4),np.uint8,s.get_data()); Image.fromarray(b[...,[2,1,0]]).save('kapak.png'); Image.fromarray(b[...,[2,1,0]]).resize((540,960)).save('kapak_k.png')
