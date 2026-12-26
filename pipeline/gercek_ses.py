# gercek_ses.py <efekt.json> <satir_klasoru> <muzik.wav> <video.mp4> <cikti.mp4>
# Videonun görüntüsünü AYNEN korur (yeniden sıkıştırma yok); sesi baştan kurar: anlatıcı satırları + müzik + GERÇEK kayıt efektler.
# efekt.json: satir=[her satırın başlangıç sn'si], yatak=[[kayıt,baş,son,RMS dB,(kayıt içi baş)]], vurus=[[kayıt,an,tepe dB]]
# esik: baş/son kırpma eşiği (önceden kırpılmış satırlarda 1e-6 ver, yumuşak 's' kesilmesin).
# Kayıtlar: /home/user/animasyon/efekt/*.wav (yerel, commit edilmez). Anlatıcı hızlandırılmaz; satır sığmazsa hata verir.
import json,os,re,subprocess as sp,sys,tempfile,numpy as np,soundfile as sf
SR=48000; K='/home/user/animasyon/efekt/'; P=os.path.dirname(os.path.abspath(__file__)); cfg,ln,mus,vid,out=sys.argv[1:]; C=json.load(open(cfg)); T=tempfile.mkdtemp()
ff=lambda *a:sp.run(['ffmpeg','-v','error','-y',*a],check=True)
def rd(f): return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
D=float(sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',vid],capture_output=True,text=True).stdout.split(',')[0]); n=int(D*SR)
def fade(x,i,j): i,j=min(int(i*SR),len(x)//2),min(int(j*SR),len(x)//2); x[:i]*=np.linspace(0,1,i)[:,None]; x[len(x)-j:]*=np.linspace(1,0,j)[:,None]; return x
def add(o,x,t): s=int(t*SR); q=min(len(x),n-s); o[s:s+q]+=x[:q]
v=np.zeros((n,2),np.float32); st=C['satir']
for i,t in enumerate(st):
    w=np.load(f'{ln}/{i:03d}.npy'); sf.write(T+'/w.wav',w,24000 if len(sys.argv)<7 else int(sys.argv[6])); x=rd(T+'/w.wav'); a=np.where(np.abs(x[:,0])>C.get('esik',.012))[0]; x=x[max(0,a[0]-480):min(len(x),a[-1]+7200)]; son=t+(a[-1]-max(0,a[0]-480))/SR; sinir=st[i+1] if i+1<len(st) else D
    if son>sinir-.12: sys.exit(f'satır {i} sığmıyor: {son:.2f} > {sinir:.2f}')
    add(v,fade(x[:int((sinir-t)*SR)],.004,.12),t); print('satır',i,round(t,2),round(son,2),'boşluk',round(sinir-son,2))
sf.write(T+'/v.wav',v,SR); sp.run(['bash',P+'/master_voice.sh',T+'/v.wav',T+'/m.wav'],check=True)
o=np.zeros((n,2),np.float32)
for f,a,b,db,*r in C['yatak']:
    k=rd(K+f+'.wav'); x=k[int((r[0] if r else 0)*SR):]; m=int((b-a)*SR); c=int(.8*SR); w=np.linspace(0,1,c)[:,None]
    while len(x)<m: x=np.concatenate([x[:-c],x[-c:]*np.sqrt(1-w)+k[:c]*np.sqrt(w),k[c:]])
    x=x[:m]*10**(db/20)/np.sqrt((x[:m]**2).mean()); q=C.get('yumusat'); x=q*np.tanh(x/q) if q else x; add(o,fade(x,.18,.25),a)   # yumusat: çıtırtı gibi sivri tepeler tık yapmasın
for f,t,db in C['vurus']:
    x=rd(K+f+'.wav'); p=np.abs(x).max(); s=np.where(np.abs(x).max(1)>p*.12)[0][0]; add(o,fade(x[max(0,s-240):].copy(),.004,.2)*10**(db/20)/p,t)
sf.write(T+'/f.wav',o,SR); ff('-i',T+'/f.wav','-i',T+'/m.wav','-i',mus,'-filter_complex',f"[1:a]aformat=channel_layouts=stereo,deesser=i=0.35:m=0.5:f=0.5:s=o,treble=g=-2.5:f=6500,apad=whole_dur={D},atrim=0:{D},asplit=3[v][k][k2];[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{D},volume={C.get('muzik',-11)}dB[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=60:release=600[m];[0:a][k2]sidechaincompress=threshold=0.03:ratio=2:attack=40:release=400[f];[v][m][f]amix=inputs=3:duration=first:normalize=0,afade=t=out:st={D-.6}:d=0.6",'-ar','48000','-c:a','pcm_f32le',T+'/x.wav')
e=sp.run(['ffmpeg','-hide_banner','-i',T+'/x.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
ff('-i',vid,'-i',T+'/x.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={-16-I}dB,alimiter=limit=0.79:attack=3:release=80:level=false,apad=whole_dur={D}','-c:a','aac','-b:a','256k','-ar','48000','-t',str(D),'-movflags','+faststart',out); print('tamam',round(D,2),'sn, ölçülen',I,'LUFS -> -16')
