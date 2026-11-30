# film_grade.py - cinematic finish for a frame (float RGB 0..255): teal/orange grade, S-curve, bloom, halation, CA, grain, vignette
import numpy as np
from PIL import Image, ImageFilter
H,W=1280,720; gy,gx=np.mgrid[0:H,0:W].astype(np.float32); nx,ny=gx/W-0.5,gy/H-0.5
VIG=(1-0.55*np.clip((nx**2*1.2+ny**2)*2.0,0,1)**1.6)[...,None]
rng=np.random.default_rng(11)
def grade(fr,i):
    x=np.clip(fr/255.0,0,1); lum=(0.2126*x[...,0]+0.7152*x[...,1]+0.0722*x[...,2])[...,None]
    sh=(1-lum)**2; hi=lum**2
    x=x+sh*np.array([-0.035,0.01,0.045])+hi*np.array([0.05,0.015,-0.04])           # teal shadows / warm highlights
    x=np.clip(x,0,1); x=x*x*(3-2*x)*0.35+x*0.65                                      # gentle S-curve
    x=lum+(x-lum)*0.92                                                               # slight desaturation
    img=Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8))
    br=np.asarray(img.point(lambda v: max(0,v-185)*3).filter(ImageFilter.GaussianBlur(18)),np.float32)/255
    x=x+br*np.array([0.55,0.32,0.18])*0.6                                            # bloom with warm halation
    r=np.roll(x[...,0],1,axis=1); b=np.roll(x[...,2],-1,axis=1); x=np.stack([r*0.5+x[...,0]*0.5,x[...,1],b*0.5+x[...,2]*0.5],-1)   # mild chromatic aberration
    x=x*VIG
    g=rng.normal(0,0.022,(H//2,W//2)).astype(np.float32); g=np.asarray(Image.fromarray(g).resize((W,H),Image.BILINEAR))[...,None]
    x=x+g*(0.6+0.4*(1-lum))                                                          # film grain, stronger in shadows
    return np.clip(x*255,0,255)
