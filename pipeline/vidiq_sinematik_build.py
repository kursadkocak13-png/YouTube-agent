import subprocess
D='.'; F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
clips=[('s1_yarin',4.45,1),('s2_tabanca',3.5,0),('s3_arkadas',4.45,1),('s4_ama',4.45,1),('s5_gemiler',3.5,0),('s6_kalabalik',3.5,0),('s7_vatan',4.45,1),('s8_fes',3.5,0)]
subs={'s1_yarin':'Yarın sabah bu şehre|düşman ayak basacak.','s3_arkadas':'Tek başına|ne yapabilirsin ki?','s4_ama':'Ama biri ilk|kurşunu atmalı.','s7_vatan':'Bu vatan|sahipsiz değil!'}
inp=[];fc=[];t=0;draw=[]
for i,(n,d,a) in enumerate(clips):
    inp+=['-i',f'{n}.mp4']
    fc.append(f'[{i}:v]trim=0:{d},setpts=PTS-STARTPTS,fps=30,scale=1098:1920:flags=lanczos,crop=1080:1920,setsar=1[v{i}]')
    if a: fc.append(f'[{i}:a]atrim=0:{d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[a{i}]')
    else: fc.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{d}[a{i}]')
    if n in subs:
        l1,l2=subs[n].split('|')
        for k,l in enumerate((l1,l2)):
            draw.append(f"drawtext=fontfile={F}:text='{l}':fontsize=64:fontcolor={'0xF0BE46' if k==0 else 'white'}:borderw=6:bordercolor=black:x=(w-tw)/2:y=1440+{k*84}:enable='between(t,{t+0.15:.2f},{t+d-0.1:.2f})'")
    t+=d
T=t
fc.append(''.join(f'[v{i}][a{i}]' for i in range(8))+'concat=n=8:v=1:a=1[vc][ac]')
hook=[('Ordu sustu, bir gazeteci','white',84,560),('ateş etti. Neden?','0xF0BE46',96,670)]
for s,c,fs,y in hook: draw.append(f"drawtext=fontfile={F}:text='{s}':fontsize={fs}:fontcolor={c}:borderw=8:bordercolor=black:x=(w-tw)/2:y={y}:enable='lt(t,2.4)'")
draw.append(f"drawtext=fontfile={F}:text='KRONİK AYAR':fontsize=34:fontcolor=0xF0BE46:borderw=3:bordercolor=black:x=(w-tw)/2:y=120:enable='lt(t,2.4)'")
draw.append(f"drawbox=x=0:y=150:w=1080:h=190:color=black@0.6:t=fill:enable='gt(t,{T-2:.2f})'")
draw.append(f"drawtext=fontfile={F}:text='ABONE OL':fontsize=80:fontcolor=0xF0BE46:x=(w-tw)/2:y=175:enable='gt(t,{T-2:.2f})'")
draw.append(f"drawtext=fontfile={F}:text='DEVAMI YARIN':fontsize=46:fontcolor=white:x=(w-tw)/2:y=270:enable='gt(t,{T-2:.2f})'")
fc.append('[vc]'+','.join(draw)+'[vo]')
fc.append(f'[ac]volume=1.0[vv];[8:a]atrim=0:{T},volume=-20dB,afade=t=out:st={T-1.5}:d=1.5[mu];[vv][mu]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]')
cmd=['ffmpeg','-v','error','-y']+inp+['-i','music.wav','-filter_complex',';'.join(fc),'-map','[vo]','-map','[ao]','-c:v','libx264','-crf','16','-preset','slow','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/user/animasyon/110_hasan_tahsin.mp4']
subprocess.run(cmd,check=True); print('T',T)
