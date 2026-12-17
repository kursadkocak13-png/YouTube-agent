import subprocess
D='.'; F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
clips=[('s7_vatan',3.7,2),('s1_yarin',4.45,1),('s2_tabanca',3.3,0),('s3_arkadas',4.45,1),('s4_ama',4.45,1),('s5_gemiler',3.3,0),('s6_kalabalik',3.3,0),('s7_vatan',4.45,1),('s8_fes',3.3,0)]
subs={'s1_yarin':'Yarın sabah bu şehre|düşman ayak basacak.','s3_arkadas':'Tek başına|ne yapabilirsin ki?','s4_ama':'Ama biri ilk|kurşunu atmalı.','s7_vatan':'Bu vatan|sahipsiz değil!'}
N=len(clips);inp=[];fc=[];t=0;draw=[]
for i,(n,d,a) in enumerate(clips):
    inp+=['-i',f'{n}.mp4']
    fc.append(f'[{i}:v]trim=0:{d},setpts=PTS-STARTPTS,fps=30,scale=1098:1920:flags=lanczos,crop=1080:1920,setsar=1[v{i}]')
    if a==2: fc.append(f'[{N+1}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{d}[a{i}]')
    elif a: fc.append(f'[{i}:a]atrim=0:{d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[a{i}]')
    else: fc.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{d}[a{i}]')
    if n in subs and a==1:
        l1,l2=subs[n].split('|')
        for k,l in enumerate((l1,l2)):
            draw.append(f"drawtext=fontfile={F}:text='{l}':fontsize=64:fontcolor={'0xF0BE46' if k==0 else 'white'}:borderw=6:bordercolor=black:x=(w-tw)/2:y=1440+{k*84}:enable='between(t,{t+0.15:.2f},{t+d-0.1:.2f})'")
    t+=d
T=t
fc.append(''.join(f'[v{i}][a{i}]' for i in range(N))+f'concat=n={N}:v=1:a=1[vc][ac]')
hook=[('Ordu bile sustu,', 'white', 86, 520), ('bir gazeteci ateş etti.', 'white', 82, 632), ('Neden?', '0xF0BE46', 104, 740)]
for s,c,fs,y in hook: draw.append(f"drawtext=fontfile={F}:text='{s}':fontsize={fs}:fontcolor={c}:borderw=8:bordercolor=black:x=(w-tw)/2:y={y}:enable='lt(t,3.6)'")
fc.append('[vc]'+','.join(draw)+'[vo]')
fc.append(f'[ac]volume=1.0,asplit[vv][sc];[{N}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{T},volume=-9dB,afade=t=out:st={T-1.5}:d=1.5[mu0];[mu0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[mu];[vv][mu]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]')
cmd=['ffmpeg','-v','error','-y']+inp+['-i','/home/user/animasyon/muzik/lyria_hicaz_epik_37s.mp3','-i','hook/h.wav','-filter_complex',';'.join(fc),'-map','[vo]','-map','[ao]','-c:v','libx264','-crf','16','-preset','slow','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/user/animasyon/110_hasan_tahsin.mp4']
subprocess.run(cmd,check=True); print('T',T)
