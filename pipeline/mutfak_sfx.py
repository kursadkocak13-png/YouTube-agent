# mutfak_sfx.py <plan.json> <out.wav> — saray mutfağı ses tasarımı (prosedürel, telifsiz, ücretsiz)
# plan.json: {"dur": 21.0, "cuts": [4.8, 10.2], "hits": [0.9, 2.9]}
#  - ambiyans: ocak çıtırtısı + alçak oda tonu (sesin altında, -30 dB civarı)
#  - cuts: sahne geçişinde yumuşak kumaş/sayfa "swish"
#  - hits: portakalın ele/küreğe değdiği an — tahta "tok" + hafif bakır çınlaması
import sys, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
P = json.load(open(sys.argv[1])); SR = 48000; N = int((P['dur'] + 0.5) * SR)
L = np.zeros(N); R = np.zeros(N); rng = np.random.default_rng(116)
bp = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
lp = lambda x, f: sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def add(t0, s, g, pan=0.0):
    a = int(max(0, t0) * SR); n = min(len(s), N - a)
    if n > 0: L[a:a+n] += s[:n] * g * (1 - pan); R[a:a+n] += s[:n] * g * (1 + pan)
# 1) oda tonu: çok alçak, yavaş dalgalanan gürültü
room = lp(rng.standard_normal(N), 220) * (0.85 + 0.15 * np.sin(np.arange(N) / SR * 0.4))
add(0, room, 0.05)
# 2) ocak çıtırtısı: rastgele kısa çıtlar + alçak alev uğultusu (solda, ocak tarafı)
add(0, lp(rng.standard_normal(N), 160), 0.05, -0.3)
t = 0.0
while t < P['dur']:
    t += rng.exponential(0.11); n = int(rng.uniform(0.002, 0.008) * SR)
    c = bp(rng.standard_normal(n), 1500, 7000) * np.exp(-np.arange(n) / (n / 4))
    add(t, c, rng.uniform(0.03, 0.10), rng.uniform(-0.6, 0.0))
# 3) geçişler
for c in P.get('cuts', []):
    n = int(0.45 * SR); x = np.arange(n) / SR; w = rng.standard_normal(n)
    add(c - 0.22, (bp(w, 1200, 5000) * 0.6 + bp(w, 250, 800) * 0.4) * np.sin(np.pi * x / 0.45) ** 2, 0.16)
# 4) temas vuruşları
for h in P.get('hits', []):
    n = int(0.35 * SR); x = np.arange(n) / SR
    thud = np.sin(2 * np.pi * 180 * x) * np.exp(-x * 38) + bp(rng.standard_normal(n), 400, 1800) * np.exp(-x * 70) * 0.5
    ring = (np.sin(2 * np.pi * 1320 * x) + 0.5 * np.sin(2 * np.pi * 2140 * x)) * np.exp(-x * 9)
    add(h, thud, 0.22); add(h, ring, 0.035, 0.2)
# yumuşak giriş/çıkış, tepe sınırı
fade = np.ones(N); f = int(0.3 * SR); fade[:f] = np.linspace(0, 1, f); fade[-f:] = np.linspace(1, 0, f)
out = np.stack([L * fade, R * fade], 1); pk = np.abs(out).max()
if pk > 0.5: out *= 0.5 / pk
sf.write(sys.argv[2], out.astype(np.float32), SR)
print('ok', sys.argv[2], round(N / SR, 2))
