# assemble_cgi.py <plan.json> <cgi_dir> <out_frames> [fps=24]
# Each plan entry: set=<shot clip>, clip_off=<seconds into the clip>. Shots were rendered every 2nd frame;
# ffmpeg motion-interpolates them to full rate, then entries are laid on the timeline with short crossfades.
import sys, json, os, glob, subprocess, numpy as np
from PIL import Image
import film_grade
PLAN,CG,OUT=sys.argv[1:4]; FPS=int(sys.argv[4]) if len(sys.argv)>4 else 24; P=json.load(open(PLAN)); os.makedirs(OUT,exist_ok=True)
clips={}
for p in P:
    s=p['set']
    if s in clips: continue
    src=sorted(glob.glob(f"{CG}/seq_{s}/{s}_*.png")); tmp=f"{CG}/list_{s}.txt"
    open(tmp,"w").write("".join(f"file '{f}'\nduration {2/FPS}\n" for f in src))
    vid=f"{CG}/{s}_{FPS}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",tmp,"-vf",f"fps={FPS/2},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=720:1280:flags=lanczos,unsharp=5:5:0.6",
                    "-pix_fmt","rgb24","-f","rawvideo","-"],stdout=open(vid+".raw","wb"),check=True)
    a=np.fromfile(vid+".raw",np.uint8).reshape(-1,1280,720,3); clips[s]=a; os.remove(vid+".raw"); print(s,len(a),"frames",flush=True)
XF=0.3; N=int(P[-1]['end']*FPS)
def get(p,t):
    a=clips[p['set']]; i=int((t-p['start']+p.get('clip_off',0))*FPS); return a[min(max(i,0),len(a)-1)].astype(np.float32)
for f in range(N):
    t=f/FPS; k=next((j for j,p in enumerate(P) if p['start']<=t<p['end']),len(P)-1); fr=get(P[k],t)
    if k+1<len(P) and t>P[k]['end']-XF and P[k+1]['set']!=P[k]['set']:
        w=(t-(P[k]['end']-XF))/XF; w=w*w*(3-2*w); fr=fr*(1-w)+get(P[k+1],t)*w
    if os.environ.get('GRADE','1')=='1': fr=film_grade.grade(fr,f)
    Image.fromarray(fr.astype(np.uint8)).save(f"{OUT}/f{f:05d}.png",compress_level=1)
print("timeline frames",N)
