# kanca_kontrol.py <meta.json> [video.mp4]   — KANCA v3 kontrolü (docs/kanca_v3.md)
# Metin: formül/uzunluk/yasak kalıp. Video (varsa, faster_whisper gerekir → /tmp/cbenv/bin/python):
# kanca tam duyuluyor mu, kanca→hikâye boşluğu, son kelime kesik mi, süre ve çözünürlük.
# Çıkış kodu: 0 = GEÇTİ, 1 = HATA (paylaşma).
import sys, json, re, subprocess, difflib, os
meta = json.load(open(sys.argv[1])); vid = sys.argv[2] if len(sys.argv) > 2 else None
H = (meta.get('hook_title') or '').strip(); err, warn = [], []
DRAM = r"esir|kaç|idam|öldür|boğ|sürgün|sürül|ihanet|yan(dı|gın)|kayb|zehir|kardeş|isyan|kelle|gizli|yasak|neden|nasıl|kim"
w = H.split()
if not H: err.append("hook_title yok")
LIM = 10 if meta.get('kalip') == 'v4' else 8
if len(w) > LIM: err.append(f"kanca {len(w)} kelime (en fazla {LIM})")
if not H.endswith('?'): err.append("kanca soru işaretiyle bitmiyor")
if re.match(r"^\d{3,4}['’]?(de|da|te|ta|'de|'da|'te|'ta)?\b", H): err.append("yasak kalıp: kanca yılla başlıyor (yıl + olay)")
if meta.get('kalip') == 'v4':
    if not re.search(r"\bama\b|bile|yerine|rağmen|hiç|\bsen\b|borç|karşılık|kurtar|ağla|anne|düşman", H.lower()): warn.append("v4: kancada çelişki/duygu işareti yok")
elif not re.search(r"\d|bir |iki |üç |dört |beş |on |yüz |bin ", H.lower()): warn.append("kancada somut sayı yok")
if not re.search(DRAM, H.lower()): warn.append("kancada dram/merak kelimesi yok")
if meta.get('kalip') not in ('v3', 'v4'): warn.append('meta.json "kalip": "v3"/"v4" yok')
if vid:
    pr = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,r_frame_rate:format=duration', '-of', 'csv=p=0', vid], capture_output=True, text=True).stdout.split()
    wh, dur = pr[0], float(pr[-1])
    if not wh.startswith('1080,1920,30'): err.append(f"çözünürlük/fps {wh}")
    if dur > 37.05: err.append(f"süre {dur:.1f} sn (en fazla 37)")
    import soundfile as sf
    from faster_whisper import WhisperModel
    tmp = vid + '.kk.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-ac', '1', '-ar', '16000', tmp], check=True)
    a, _ = sf.read(tmp, dtype='float32'); os.remove(tmp)
    segs, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(a, language='tr', word_timestamps=True, beam_size=5)
    W = [x for s in segs for x in s.words]
    # Whisper müzik/sessizlikte bilinen uydurma altyazı satırları üretir ("Altyazı M.K."): bunları at
    HAL = ('altyazı', 'm.k', 'abone olmayı', 'izlediğiniz için')
    W = [x for x in W if not any(h in x.word.lower().strip(' .') or x.word.strip(' .').lower() in ('m', 'k') for h in HAL)]
    norm = lambda s: re.sub(r"[^a-zçğıöşü0-9 ]", "", s.replace('İ', 'i').replace('I', 'ı').lower())
    hk = norm(H).split(); got = [norm(x.word).strip() for x in W]
    best, bi = 0, 0
    for n in range(max(1, len(hk) - 2), len(hk) + 3):
        r = difflib.SequenceMatcher(None, ' '.join(hk), ' '.join(got[:n])).ratio()
        if r > best: best, bi = r, n
    if best < 0.75: err.append(f"kanca tam duyulmuyor (benzerlik {best:.2f}): '{' '.join(got[:bi])}'")
    elif bi < len(W):
        gap = W[bi].start - W[bi - 1].end
        if gap < 0.4: err.append(f"kanca→hikâye boşluğu {gap:.2f} sn (en az 0,4): üst üste biniyor")
    if W and dur - W[-1].end < 0.3: err.append(f"son kelime videonun sonuna {dur - W[-1].end:.2f} sn kala bitiyor (kesik olabilir)")
    print("SES:", ' '.join(f"{x.word.strip()}[{x.start:.1f}]" for x in W))
print("KANCA:", H)
for x in warn: print("UYARI:", x)
for x in err: print("HATA:", x)
print("SONUÇ:", "HATA — paylaşma" if err else "GEÇTİ"); sys.exit(1 if err else 0)
