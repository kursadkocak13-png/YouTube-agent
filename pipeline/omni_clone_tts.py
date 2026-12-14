# omni_clone_tts.py <ref.wav> <text.txt> <out_prefix>  — OmniVoice (k2-fsa, VoiceStudio motoru) Türkçe klon ses.
# clone_tts.py ile AYNI arayüz/çıktı (out.wav + out.json + out_lines/ önbellek). 14 Ara kullanıcı: "çok iyi kalite".
# Referans metni: <ref.wav>.txt dosyası ya da REF_TEXT ortam değişkeni. Her cümle Whisper ile denetlenir, kötü çekim yeniden üretilir.
# Çalıştırma: PYTHONPATH=/tmp/tools/VoiceStudio /tmp/ovenv/bin/python pipeline/omni_clone_tts.py ...
import sys, os, json, re, difflib, torch, numpy as np, soundfile as sf, librosa
from omnivoice.models.omnivoice import OmniVoice
from omnivoice.utils.dtype import tts_dtype_name
from faster_whisper import WhisperModel
ref, txt, out = sys.argv[1:4]
RT = os.environ.get('REF_TEXT') or (open(ref + '.txt').read().strip() if os.path.exists(ref + '.txt') else None)
torch.set_num_threads(4)
m = OmniVoice.from_pretrained('k2-fsa/OmniVoice', device_map='cpu', dtype=getattr(torch, tts_dtype_name('cpu')), allow_tokenizer_fallback=True)
sr = m.sampling_rate; W = WhisperModel('small', device='cpu', compute_type='int8')
ON = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]; TE = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
def n2w(n):
    s = ""; th, n = divmod(n, 1000); h, n = divmod(n, 100); t, o = divmod(n, 10)
    if th: s += ("" if th == 1 else ON[th]) + "bin"
    if h: s += ("" if h == 1 else ON[h]) + "yüz"
    return s + TE[t] + ON[o]
def key(x):
    x = re.sub(r"\d+", lambda mm: n2w(int(mm.group())), x.replace("İ", "i").replace("I", "ı").lower())
    return re.sub(r"[^a-zçğıöşü]", "", x)
def say(x):   # OmniVoice rakamları bozuk okuyor ("13" -> "o müzik"): rakamları yazıya çevir (boşluklu)
    def w(n):
        r=[]; th,n=divmod(n,1000); h,n=divmod(n,100); t,o=divmod(n,10)
        if th: r+=([] if th==1 else [ON[th]])+["bin"]
        if h: r+=([] if h==1 else [ON[h]])+["yüz"]
        return ' '.join(r+[x for x in (TE[t],ON[o]) if x])
    x=re.sub(r"(\d+)'(de|da|te|ta)\b",lambda mm:w(int(mm.group(1)))+mm.group(2),x)
    return re.sub(r"\d+",lambda mm:w(int(mm.group())),x)
SPEED = float(os.environ.get('OV_SPEED', 0.92))   # OmniVoice varsayılanı hızlı; biraz yavaşlat (hikâye anlatımı)
parts = []; segs = []; t = 0.0
os.makedirs(f"{out}_lines", exist_ok=True)
for i, l in enumerate([l.strip() for l in open(txt) if l.strip()]):
    text, _, g = l.partition("|"); g = float(g) if g else 0.45
    cache = f"{out}_lines/{i:03d}.npy"; best = None
    if os.path.exists(cache) and open(cache + '.txt').read() == text: best = (0, np.load(cache)); print(f"{i} cached", flush=True)
    for seed in ([] if best else [int(x) for x in os.environ.get('OV_SEEDS', '7,11,23,42').split(',')][:int(os.environ.get('TAKES', 3))]):   # OV_SEEDS: bozuk satırı farklı tohumla yeniden üretmek için
        torch.manual_seed(seed)
        w = m.generate(text=say(text), language='tr', ref_audio=ref, ref_text=RT, speed=SPEED)[0]
        w = (w.squeeze().float().cpu().numpy() if hasattr(w, 'cpu') else np.asarray(w).squeeze()).astype(np.float32)
        nz = np.where(np.abs(w) > 0.003)[0]; w = w[max(0, nz[0] - 240):nz[-1] + 6000]
        sg = list(W.transcribe(librosa.resample(w, orig_sr=sr, target_sr=16000), language="tr", beam_size=5)[0])
        hyp = ' '.join(x.text for x in sg); lp = float(np.mean([x.avg_logprob for x in sg])) if sg else -2
        r = difflib.SequenceMatcher(None, key(text), key(hyp)).ratio(); sc = r + 0.25 * lp
        print(f"{i} seed{seed} ratio={r:.2f} lp={lp:.2f} score={sc:.3f} | {hyp.strip()}", flush=True)
        if best is None or sc > best[0]: best = (sc, w)
        if r >= float(os.environ.get('MINR', 0.93)) and lp > -0.3: break
    w = best[1]; print(f'{i} chose score={best[0]:.3f}', flush=True); np.save(cache, w); open(cache + '.txt', 'w').write(text)
    if i: parts.append(np.zeros(int(g * sr), np.float32)); t += g
    segs.append(dict(text=text, start=round(t, 3), end=round(t + len(w) / sr, 3))); parts.append(w); t += len(w) / sr
sf.write(out + ".wav", np.concatenate(parts), sr); json.dump(segs, open(out + ".json", "w"), ensure_ascii=False, indent=1); print("total", round(t, 2))
