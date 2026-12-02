# loop_end.py <in.mp4> <out.mp4> [sec=0.7]
# Shorts tekrar izlenme: videonun son anlarını açılış karesine eriterek dikişsiz döngü yapar.
# YouTube Shorts videoyu baştan tekrar oynattığında geçiş fark edilmez; izleyici videoyu ikinci kez izlemeye başlar.
import sys, subprocess
src, out = sys.argv[1], sys.argv[2]; X = float(sys.argv[3]) if len(sys.argv) > 3 else 0.7
D = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]).decode())
first = out + '.first.png'
subprocess.run(['ffmpeg','-v','error','-y','-ss','0.05','-i',src,'-frames:v','1',first], check=True)
st = D - X
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-loop','1','-t',f'{D:.3f}','-i',first,'-filter_complex',
  f"[1:v]format=rgba,fade=t=in:st={st:.3f}:d={X}:alpha=1[f];[0:v][f]overlay=0:0:shortest=1,format=yuv420p[v];"
  f"[0:a]afade=t=out:st={D-0.25:.3f}:d=0.25[a]",
  '-map','[v]','-map','[a]','-c:v','libx264','-crf','18','-preset','medium','-c:a','aac','-b:a','192k','-movflags','+faststart',out], check=True)
print('loop', out)
