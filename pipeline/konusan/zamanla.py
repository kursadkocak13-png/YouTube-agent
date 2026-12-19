"""Ses dosyasından ağız şekli zaman çizelgesi (viseme) çıkarır. Ücretsiz/yerel (faster_whisper).
Türkçe fonetik yazıldığı için harf -> ağız şekli eşlemesi yeterli.
Kullanım: /tmp/cbenv/bin/python zamanla.py <ses.wav> <cikti.json> [metin.txt]
Çıktı: {"fps":100, "open":[...], "width":[...], "env":[...], "dur":sn}  (10 ms adım)"""
import sys, json, os, subprocess, tempfile
import numpy as np, soundfile as sf

wav, out = sys.argv[1], sys.argv[2]
tmp = tempfile.mkdtemp(); w16 = os.path.join(tmp, 'a.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-ac', '1', '-ar', '16000', w16], check=True)
a = sf.read(w16, dtype='float32')[0]
dur = len(a) / 16000; FPS = 100; N = int(dur * FPS) + 1

# zarf (RMS, 10 ms)
hop = 160
rms = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(N)])
db = 20 * np.log10(rms + 1e-9)
env = np.clip((db - (np.percentile(db, 95) - 30)) / 30, 0, 1)

from faster_whisper import WhisperModel
m = WhisperModel(os.environ.get('WHISPER', 'small'), device='cpu', compute_type='int8')
segs, _ = m.transcribe(a, language='tr', word_timestamps=True, vad_filter=False)
words = [w for s in segs for w in (s.words or [])]

# harf -> (açıklık, genişlik)
V = {'a': (1.0, 1.0), 'â': (1.0, 1.0), 'e': (0.65, 1.12), 'ı': (0.45, 1.1), 'i': (0.42, 1.18), 'î': (0.42, 1.18),
     'o': (0.75, 0.72), 'ö': (0.6, 0.72), 'u': (0.5, 0.62), 'ü': (0.45, 0.62), 'û': (0.5, 0.62)}
C_CLOSED = set('mbp'); C_F = set('fv'); C_ROUND = set('ş');
op = np.zeros(N); wd = np.ones(N); have = np.zeros(N)
for w in words:
    t = w.word.strip().replace('İ', 'i').replace('I', 'ı').lower()
    t = ''.join(ch for ch in t if ch.isalpha())
    if not t: continue
    s0, s1 = w.start, max(w.end, w.start + 0.05)
    # ünlüler daha uzun sürer
    wts = [1.6 if ch in V else 1.0 for ch in t]; tot = sum(wts); acc = s0
    for ch, wt in zip(t, wts):
        d = (s1 - s0) * wt / tot
        i0, i1 = int(acc * FPS), max(int((acc + d) * FPS), int(acc * FPS) + 1)
        if ch in V: o, wi = V[ch]
        elif ch in C_CLOSED: o, wi = 0.0, 1.0
        elif ch in C_F: o, wi = 0.12, 1.0
        elif ch in C_ROUND: o, wi = 0.25, 0.75
        else: o, wi = 0.3, 1.0
        op[i0:i1] = o; wd[i0:i1] = wi; have[i0:i1] = 1
        acc += d

# kelime dışı: sessizse kapalı
op = np.where(have > 0, op, 0.0)
# ses yoksa ağız kapanır; ses varsa zarfa göre ölçekle
op = op * (0.35 + 0.65 * env) * (env > 0.08)

def smooth(x, ms):
    k = int(ms / 10) | 1; g = np.exp(-0.5 * (np.linspace(-2, 2, k)) ** 2); g /= g.sum()
    return np.convolve(np.pad(x, k // 2, mode='edge'), g, 'valid')
op = smooth(op, 70); wd = smooth(wd, 90)
json.dump({'fps': FPS, 'dur': dur, 'open': op.round(3).tolist(), 'width': wd.round(3).tolist(),
           'env': smooth(env, 150).round(3).tolist(), 'words': [[w.word, w.start, w.end] for w in words]},
          open(out, 'w'), ensure_ascii=False)
print('ok', len(words), 'kelime', round(dur, 2), 'sn')
