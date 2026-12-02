# signature.py — "Kronik ayar" imza melodisi (kodla bestelendi, Hicaz makamı, ücretsiz, örnek ses yok)
#   python3 signature.py demo <out_dir>                 -> intro.wav, outro.wav
#   python3 signature.py mix <music.wav> <out.wav>      -> fon müziğinin başına intro, sonuna outro işler
# Motif: ney D–Eb–F#–G … F#–Eb–D (Hicaz'ın karakteristik artık ikilisi Eb→F#), altında bendir "düm" ve derin drone.
import sys, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
SR = 44100
R = 293.66  # D4
f = lambda st: R * 2 ** (st / 12)
rng = np.random.default_rng(1453)

def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)

def ney(st, dur, glide_from=None, amp=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    fr = np.full(n, f(st))
    if glide_from is not None:                       # ney'e özgü yumuşak kayış
        g = np.clip(tt / 0.09, 0, 1); fr = f(glide_from) * (1 - g) + f(st) * g
    vib = 1 + 0.007 * np.sin(2 * np.pi * 5.0 * tt) * np.clip((tt - 0.15) / 0.3, 0, 1)
    ph = 2 * np.pi * np.cumsum(fr * vib) / SR
    tone = np.sin(ph) + 0.22 * np.sin(2 * ph) + 0.07 * np.sin(3 * ph)
    breath = bp(rng.standard_normal(n), f(st) * 0.9, f(st) * 3.2) * 0.4
    a = min(n, int(0.07 * SR)); r = min(n - a, int(min(0.25, dur * 0.45) * SR))
    e = np.ones(n); e[:a] = np.linspace(0, 1, a); e[-r:] = np.linspace(1, 0, r) ** 1.5
    return (tone + breath) * e * amp

def dum(n_sec=1.2, amp=1.0):
    n = int(n_sec * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * (55 + 45 * np.exp(-tt * 28)) * tt) * np.exp(-tt * 4.5)
            + bp(rng.standard_normal(n), 120, 600) * np.exp(-tt * 40) * 0.25) * amp

def drone(dur, amp=0.25):
    n = int(dur * SR); tt = np.arange(n) / SR
    d = np.sin(2 * np.pi * f(-24) * tt) + 0.5 * np.sin(2 * np.pi * f(-17) * tt) + 0.25 * np.sin(2 * np.pi * f(-12) * tt)
    e = np.clip(tt / 0.5, 0, 1) * np.clip((dur - tt) / 0.9, 0, 1)
    return lp(d, 600) * e * amp

def place(buf, sig, at):
    s = int(at * SR); e = min(len(buf), s + len(sig)); buf[s:e] += sig[:e - s]

def reverb(x, sec=2.2):
    n = int(sec * SR); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 2.8); ir = lp(ir, 4500)
    ir /= np.abs(ir).sum() ** 0.5 * 7
    return x + 0.55 * fftconvolve(x, ir)[:len(x)]

def build(kind):
    # (yarım ton, süre, başlangıç) — intro yükselir, outro tona çözülür
    if kind == 'intro':
        notes = [(0, .32, None), (1, .22, 0), (4, .30, 1), (5, .95, 4)]; total = 2.6
    else:
        notes = [(7, .30, None), (5, .22, 7), (4, .26, 5), (1, .26, 4), (0, 1.25, 1)]; total = 3.2
    L = np.zeros(int(total * SR) + SR)
    place(L, dum(amp=0.9), 0.0)
    place(L, drone(total, 0.22), 0.0)
    t = 0.08
    for st, d, g in notes:
        place(L, ney(st, d + 0.06, g, 0.55), t); t += d
    if kind == 'outro': place(L, dum(amp=0.6), t - 1.25)    # son notada ikinci düm
    L = reverb(L)[:int(total * SR)]
    Rr = np.roll(L, int(0.009 * SR))
    st = np.stack([L, Rr], 1)
    fade = np.clip((total - np.arange(len(L)) / SR) / 0.6, 0, 1)[:, None]
    st = st * fade; return st / np.abs(st).max() * 0.9

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'demo':
        import os; os.makedirs(sys.argv[2], exist_ok=True)
        for k in ('intro', 'outro'): sf.write(f"{sys.argv[2]}/{k}.wav", build(k), SR)
    elif mode == 'mix':
        m, sr = sf.read(sys.argv[2]); assert sr == SR
        if m.ndim == 1: m = np.stack([m, m], 1)
        intro, outro = build('intro'), build('outro')
        gm = np.ones(len(m))                               # fon müziği imza sırasında geri çekilir
        a = len(intro); gm[:a] = np.clip(np.arange(a) / a * 1.6 - 0.6, 0.15, 1)
        b = len(outro); gm[-b:] = np.minimum(gm[-b:], np.clip(1 - np.arange(b) / (b * 0.35), 0.1, 1))
        m = m * gm[:, None]
        m[:a] += intro * 0.85
        m[-b:] += outro[:min(b, len(m))] * 0.85
        m = m / np.abs(m).max() * 0.9
        sf.write(sys.argv[3], m, SR); print('signature mixed', sys.argv[3])
