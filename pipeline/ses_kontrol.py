# ses_kontrol.py <video.mp4> <metin.txt> [meta.json]   — bitmiş videoda SES kalitesi kontrolü (16 Ara, kullanıcı: "seste bozulma, kayma olmasın")
# /tmp/cbenv/bin/python ile çalıştır (faster_whisper). Çıkış 0 = GEÇTİ, 1 = HATA (paylaşma).
# Kontroller: ses/video süre farkı (kayma), örnekleme hızı, kırpılma (clipping), tık/patlama, ses yüksekliği (LUFS, true peak),
# konuşma ortasında kopma (uzun sessizlik), Whisper ile metin benzerliği (bozuk/yutulan kelime), satır bazında en kötü eşleşme.
import sys, json, re, subprocess, difflib, os, tempfile
import numpy as np, soundfile as sf
vid, txt = sys.argv[1], sys.argv[2]
meta = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
err, warn, info = [], [], []

def probe(sel, ent):
    return subprocess.run(['ffprobe', '-v', 'error', '-select_streams', sel, '-show_entries', ent, '-of', 'csv=p=0', vid], capture_output=True, text=True).stdout.strip()
vd = float(probe('v:0', 'stream=duration') or 0); ad = float(probe('a:0', 'stream=duration') or 0)
sr = probe('a:0', 'stream=sample_rate')
if not ad: err.append("ses akışı yok")
if abs(vd - ad) > 0.12: err.append(f"ses/video süre farkı {abs(vd-ad):.2f} sn (kayma)")
info.append(f"süre v={vd:.2f} a={ad:.2f} sr={sr}")
if sr not in ('44100', '48000'): warn.append(f"örnekleme hızı {sr}")

tmp = tempfile.mkdtemp(); wav = os.path.join(tmp, 'a.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-vn', '-ar', '48000', '-c:a', 'pcm_f32le', wav], check=True)
X, fs = sf.read(wav); X = X if X.ndim > 1 else X[:, None]
clip = int(np.sum(np.abs(X) >= 0.999)); info.append(f"kırpılan örnek {clip}")
if clip > 5: err.append(f"kırpılma (clipping) {clip} örnek")
from scipy.signal import medfilt
x = X.mean(1); r_ = np.abs(x - medfilt(x, 5)); loc = np.convolve(np.abs(x), np.ones(480) / 480, 'same') + 1e-4
k = np.where((r_ > 0.15) & (r_ > 6 * loc))[0]; groups = len(np.unique(k // int(fs * 0.05))) if len(k) else 0
info.append(f"tık/patlama {groups}")
if groups > 2: err.append(f"tık/patlama {groups} yerde (ör. {k[0]/fs:.2f} sn)")

lo = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', vid, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", lo); TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", lo)
if I:
    li = float(I[-1]); info.append(f"LUFS {li}")
    if not -19 <= li <= -12: err.append(f"ses yüksekliği {li} LUFS (hedef -16 ±3)")
if TP:
    tp = float(TP[-1]); info.append(f"true peak {tp} dBTP")
    if tp > -0.5: err.append(f"true peak {tp} dBTP (> -0,5, bozulma riski)")

from faster_whisper import WhisperModel
m = WhisperModel(os.environ.get('WHISPER', 'small'), device='cpu', compute_type='int8')
w16 = os.path.join(tmp, 'b.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-ac', '1', '-ar', '16000', w16], check=True)
segs, _ = m.transcribe(sf.read(w16, dtype='float32')[0], language='tr', word_timestamps=True, vad_filter=False)
W = [w for s in segs for w in (s.words or [])]
NUM = set("sıfır bir iki üç dört beş altı yedi sekiz dokuz on yirmi otuz kırk elli altmış yetmiş seksen doksan yüz bin milyon".split())
norm = lambda s: [t for t in re.sub(r"[^a-zçğıöşüâîû0-9 ]", " ", s.replace('İ', 'i').replace('I', 'ı').lower()).split() if not re.search(r"\d", t) and t not in NUM]
lines = [l.split('|')[0].strip() for l in open(txt, encoding='utf-8') if l.strip()]
hook = (meta.get('hook_say') or meta.get('hook_title') or '').strip()
ref = norm(' '.join(([hook] if hook else []) + lines)); hyp = norm(' '.join(w.word for w in W))
r = difflib.SequenceMatcher(None, ref, hyp).ratio(); info.append(f"metin benzerliği {r:.2f}")
if r < 0.82: err.append(f"Whisper metin benzerliği {r:.2f} (< 0,82: bozuk/yutulmuş kelime)")
# satır bazında: her satırın en iyi eşleşmesi
worst = (1, '')
for l in lines:
    lw = norm(l); n = len(lw)
    if n < 3: continue
    best = max((difflib.SequenceMatcher(None, lw, hyp[i:i + n]).ratio() for i in range(0, max(1, len(hyp) - n + 1))), default=0)
    if best < 0.6:   # Whisper birleşik adı bölebilir ("Ebussuud" -> "Ebu Suud"): boşluksuz harf benzerliği ≥0,90 ise satır anlaşılmış sayılır
        lj, hj = ''.join(lw), ''.join(hyp); k = len(lj)
        hb = max((difflib.SequenceMatcher(None, lj, hj[i:i + k], autojunk=False).ratio() for i in range(0, max(1, len(hj) - k + 1))), default=0)
        if hb >= 0.90: info.append(f"bölünmüş kelime: harf benzerliği {hb:.2f}"); best = max(best, 0.6)
    if best < worst[0]: worst = (best, l)
info.append(f"en kötü satır {worst[0]:.2f}")
if worst[0] < 0.6: err.append(f"satır anlaşılmıyor ({worst[0]:.2f}): {worst[1][:60]}")
# konuşma ortasında kopma: ardışık kelimeler arası > 1,6 sn boşluk (kanca→hikâye boşluğu hariç ilk 4 sn)
gaps = [(W[i].end, W[i + 1].start - W[i].end) for i in range(len(W) - 1) if W[i + 1].start - W[i].end > 1.6 and W[i].end > 4]
if gaps: warn.append("uzun sessizlik: " + ', '.join(f"{t:.1f} sn ({g:.1f})" for t, g in gaps[:3]))
if W and vd - W[-1].end < 0.3: err.append("son kelime sona çok yakın (kesik olabilir)")

print(' · '.join(info))
for w_ in warn: print("UYARI:", w_)
for e in err: print("HATA:", e)
print("SES:", "GEÇTİ" if not err else "KALDI"); sys.exit(1 if err else 0)
