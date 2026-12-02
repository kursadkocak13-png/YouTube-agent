# music_hook.py <out.wav> <seconds> [variant=1|2|3] [seed]
# Akılda kalan (kulağa takılan) fon müziği: Hicaz makamında, tekrar eden kısa bir riff (kanun/bağlama benzeri
# tel sesi) + modern ritim (kick/snare/hi-hat) + darbuka süslemesi + sub bas + yaylı zemin.
# 8 ölçülük döngü birebir tekrarlar; parça sonu başına dikişsiz bağlanır (Shorts tekrar oynatınca kesilmez).
# Tamamen kodla sentezlenir, örnek ses/telif yok.
import sys, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
out = sys.argv[1]; DUR = float(sys.argv[2]); VAR = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 11)
SR = 44100
BPM = {1: 92, 2: 84, 3: 100}[VAR]; beat = 60 / BPM; s16 = beat / 4; bar = beat * 4
R = 146.83  # D3
f = lambda st: R * 2 ** (st / 12)
def lp(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc): return sosfilt(butter(2, fc, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)

# Tüm parça tek döngü: ölçü sayısını çift yap, tempoyu hafifçe ayarla ki parça sonu tam başa otursun
LOOPBARS = max(4, 2 * round(DUR / (2 * bar))); bar = DUR / LOOPBARS; beat = bar / 4; s16 = beat / 4
LN = int(round(DUR * SR))
L = np.zeros(LN + SR * 3); Rc = np.zeros_like(L)
def add(sig, at, pan=0.0, g=1.0):
    s = int(round(at * SR)) % LN; e = s + len(sig)
    if e > len(L): sig = sig[:len(L) - s]; e = len(L)
    L[s:e] += sig * g * (1 - pan) ** 0.5; Rc[s:e] += sig * g * (1 + pan) ** 0.5

def pluck(st, dur, bright=0.5):                  # Karplus–Strong tel (kanun/bağlama hissi)
    fr = f(st); n = int(dur * SR); p = max(2, int(SR / fr))
    buf = rng.uniform(-1, 1, p) * 0.8; y = np.zeros(n)
    for i in range(n):
        y[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * (0.996 + 0.003 * bright)
    return hp(y, 90) * np.minimum(1, np.arange(n) / 40)

# --- RİFF: 2 ölçülük motif (16'lık grid: (adım, yarım ton, uzunluk 16'lık)) — Hicaz: 0 1 4 5 7 8 10 12
RIFFS = {
 1: [(0,12,2),(2,13,1),(3,16,2),(5,17,1),(6,16,2),(8,13,1),(9,12,3),(12,7,2),(14,8,2),
     (16,12,2),(18,13,1),(19,16,2),(21,19,1),(22,17,2),(24,16,2),(26,13,2),(28,12,4)],
 2: [(0,7,3),(3,8,1),(4,12,4),(8,13,2),(10,12,2),(12,8,4),
     (16,7,3),(19,8,1),(20,12,2),(22,16,2),(24,13,4),(28,12,4)],
 3: [(0,12,1),(1,12,1),(2,16,2),(4,13,1),(5,12,1),(6,8,2),(8,7,2),(10,8,1),(11,12,1),(12,13,4),
     (16,12,1),(17,12,1),(18,16,2),(20,17,1),(21,16,1),(22,13,2),(24,12,2),(26,8,2),(28,7,4)],
}
riff = RIFFS[VAR]
for rep in range(LOOPBARS // 2):
    base = rep * 2 * bar
    if VAR != 2 and rep == 0: continue           # ilk 2 ölçü sadece ritim+bas: sonra riff girer ("kanca" beklentisi)
    for step, st, ln in riff:
        add(pluck(st, max(0.35, ln * s16 * 1.8), 0.6), base + step * s16, pan=-0.25, g=0.55)
        if rep >= 2: add(pluck(st + 12, max(0.3, ln * s16 * 1.4), 0.3), base + step * s16 + 0.012, pan=0.35, g=0.18)  # oktav katmanı

# --- SUB BAS: tonik ağırlıklı, riff ile kilitli
for b in range(LOOPBARS):
    root = ([0, 0, 1, 0, 0, 0, -2, 1] if VAR != 3 else [0, 1, 0, -2, 0, 1, 0, 0])[b % 8]
    for o, ln in ((0, 3), (3, 1), (6, 2), (10, 2), (12, 4)):
        n = int(ln * s16 * SR); tt = np.arange(n) / SR; fr = f(root - 12) / 2
        sig = np.tanh(1.6 * np.sin(2 * np.pi * fr * tt)) * np.exp(-tt * 2.5) * np.minimum(1, tt / 0.005)
        add(lp(sig, 220), b * bar + o * s16, g=0.55)

# --- DAVUL: kick / snare / hi-hat + darbuka (düm-tek)
def kick():
    tt = np.arange(int(0.35 * SR)) / SR; return np.sin(2 * np.pi * (48 + 90 * np.exp(-tt * 40)) * tt) * np.exp(-tt * 9)
def snare():
    tt = np.arange(int(0.25 * SR)) / SR
    return bp(rng.standard_normal(len(tt)), 1500, 7000) * np.exp(-tt * 18) * 0.6 + np.sin(2 * np.pi * 185 * tt) * np.exp(-tt * 25) * 0.4
def hat(open_=False):
    tt = np.arange(int((0.18 if open_ else 0.05) * SR)) / SR; return hp(rng.standard_normal(len(tt)), 7000) * np.exp(-tt * (12 if open_ else 70))
def tek():
    tt = np.arange(int(0.12 * SR)) / SR; return bp(rng.standard_normal(len(tt)), 800, 3500) * np.exp(-tt * 45) + np.sin(2 * np.pi * 420 * tt) * np.exp(-tt * 40) * 0.5
KP = {1: [0, 7, 10], 2: [0, 8], 3: [0, 3, 8, 11]}[VAR]
for b in range(LOOPBARS):
    t0 = b * bar
    for k in KP: add(kick(), t0 + k * s16, g=0.9)
    add(snare(), t0 + 4 * s16, g=0.55); add(snare(), t0 + 12 * s16, g=0.55)
    for h in range(16):
        if VAR == 2 and h % 2: continue
        add(hat(open_=(h == 14)), t0 + h * s16, pan=0.3, g=0.16 if h % 2 else 0.22)
    if b % 2 == 1:                                 # darbuka süsü her 2 ölçüde
        for h in (13, 14, 15): add(tek(), t0 + h * s16, pan=-0.4, g=0.28)

# --- YAYLI ZEMİN (alçak, sıcak)
for b in range(0, LOOPBARS, 2):
    n = int(2 * bar * SR); tt = np.arange(n) / SR; sig = np.zeros(n)
    for st in ((0, 7, 12) if b % 4 == 0 else (1, 5, 8)):
        for det in (-0.1, 0.1):
            ph = 2 * np.pi * f(st) * 2 ** (det / 12) * tt
            sig += sum(np.sin(h * ph) / h for h in range(1, 6)) * 0.05
    e = np.minimum(1, tt / 0.6) * np.minimum(1, (2 * bar - tt) / 0.6)
    add(lp(sig, 1200) * e, b * bar, g=0.35)

# --- döngüyü kapat: taşan kuyruğu başa sar (dikişsiz), reverb, istenen süre kadar döşe
L[:SR * 3] += L[LN:LN + SR * 3]; Rc[:SR * 3] += Rc[LN:LN + SR * 3]; L = L[:LN]; Rc = Rc[:LN]
n = int(1.8 * SR); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 3.2); ir = lp(ir, 5000); ir /= np.abs(ir).sum() ** 0.5 * 9
def circ_rev(x): y = fftconvolve(np.concatenate([x, x]), ir)[LN:2 * LN]; return x + 0.35 * y
L, Rc = circ_rev(L), circ_rev(Rc)
st = np.stack([L, Rc], 1)
st = np.tanh(st / np.abs(st).max() * 1.3) / np.tanh(1.3) * 0.9
sf.write(out, st, SR); print("hook music", out, DUR, "s var", VAR, round(240 / bar), "bpm", LOOPBARS, "bars")
