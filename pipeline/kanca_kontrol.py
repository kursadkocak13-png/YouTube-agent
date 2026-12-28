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
KAL = meta.get('kalip'); V5 = KAL == 'v5'
LIM = 10 if KAL in ('v4', 'v5') else 8
if len(w) > LIM: err.append(f"kanca {len(w)} kelime (en fazla {LIM})")
if V5:
    if H.endswith('?'): err.append("v5 kural 1: kanca SORU olamaz ('?' ile bitmiyor olmalı; sahne cümlesi yaz)")
    PERS = r"çocuk|anne|asker|şehzade|padişah|sultan|kadın|adam|kız|oğul|baba|paşa|esir|bebek|nine|dede|kardeş|onbaşı|vezir|hanım|gelin|damat|çocuğ|genç|yaşlı|kral|komutan|kaptan|sarayl|cariye|hatun|valide|ağa|bey\b|efendi|molla|hoca|derviş|nöbetçi|neferi|kurban|mahkûm|mahkum|koca|karı|torun|öğrenci|usta|tüccar|köylü|denizci|şair|alim|sadrazam|cella[td]|elçi"
    if not re.search(PERS, H.lower()) and not any(t[:1].isupper() for t in w[1:]): err.append("v5 kural 1: kancada insan/kişi kelimesi yok (çocuk, anne, asker, şehzade... ya da kişi adı)")
elif not H.endswith('?'): err.append("kanca soru işaretiyle bitmiyor")
if re.match(r"^\d{3,4}['’]?(de|da|te|ta|'de|'da|'te|'ta)?\b", H): err.append("yasak kalıp: kanca yılla başlıyor (yıl + olay)")
if V5: pass
elif meta.get('kalip') == 'v4':
    if not re.search(r"\bama\b|bile|yerine|rağmen|hiç|\bsen\b|borç|karşılık|kurtar|ağla|anne|düşman", H.lower()): warn.append("v4: kancada çelişki/duygu işareti yok")
elif not re.search(r"\d|bir |iki |üç |dört |beş |on |yüz |bin ", H.lower()): warn.append("kancada somut sayı yok")
if not V5 and not re.search(DRAM, H.lower()): warn.append("kancada dram/merak kelimesi yok")
if KAL not in ('v3', 'v4', 'v5'): warn.append('meta.json "kalip": "v3"/"v4"/"v5" yok')
if V5:
    mt = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'metin.txt')
    L = [l.split('|')[0].strip() for l in open(mt, encoding='utf-8').read().split('\n') if l.strip()] if os.path.exists(mt) else []
    if not L: err.append("v5: metin.txt yok/boş")
    else:
        if not re.search(r"\bama\b", ' '.join(L[:2]).lower().replace('İ', 'i')): err.append("v5 kural 5: ilk 2 satırda 'Ama' dönüşü yok")
        last = L[-1]
        if not last.endswith('?') or not re.search(r" m[iıuü](y[dm][iıuü]\w*|\w{0,4})?,? (yoksa|ya) | ya da | m[iıuü],? (yoksa|ya) | m[iıuü] \w+, yoksa .+ m[iıuü]\w*\?$", last.lower()): err.append(f"v5 kural 4: son satır iki seçenekli 'taraf seç' sorusu değil: '{last}'")
        if any('?' in l for l in L[:-1]): warn.append("v5: son satır dışında soru işareti var")
if vid:
    pr = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,r_frame_rate:format=duration', '-of', 'csv=p=0', vid], capture_output=True, text=True).stdout.split()
    wh, dur = pr[0], float(pr[-1])
    bek = '1920,1080,30' if meta.get('yatay') else '1080,1920,30'      # yatay: YouTube uzun video
    if not wh.startswith(bek): err.append(f"çözünürlük/fps {wh}")
    MAXS = float(meta.get('sure_max', 37))   # yalnız kullanıcının açıkça istediği süre için meta 'sure_max'
    if dur > MAXS + 0.05: err.append(f"süre {dur:.1f} sn (en fazla {MAXS:g})")
    import numpy as np
    def fr(t):
        o = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', vid, '-frames:v', '1', '-vf', 'scale=160:284,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
        return np.frombuffer(o, dtype=np.uint8).astype(float) if len(o) == 160 * 284 else None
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
        if gap < 0.4:   # Whisper kelime başını geriye esnetebilir: dalga biçiminde gerçek sessizliği ölç, öncesi tek başına kancayı vermeli
            lo, hi = max(0, W[bi - 1].end - 0.6), W[bi].end + 0.1; h = 320; seg = a[int(lo * 16000):int(hi * 16000)]
            db = np.array([20 * np.log10(1e-6 + np.sqrt((seg[k:k + h] ** 2).mean())) for k in range(0, len(seg) - h, h)]); lim = 20 * np.log10(1e-6 + np.sqrt((a ** 2).mean())) - 12
            run = best_run = end = 0
            for k, q in enumerate(db):
                run = run + 1 if q < lim else 0
                if run > best_run: best_run, end = run, k + 1
            if best_run * 0.02 >= 0.4:
                cut = int((lo + (end - best_run / 2) * 0.02) * 16000)
                s2, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(a[:cut], language='tr', beam_size=5)
                r2 = difflib.SequenceMatcher(None, ' '.join(hk), norm(' '.join(s.text for s in s2)).strip()).ratio()
                if r2 >= 0.9: gap = best_run * 0.02; print(f"BOŞLUK (dalga biçimi ölçümü): {gap:.2f} sn, öncesi kancanın tamamı (benzerlik {r2:.2f})")
        if gap < 0.4: err.append(f"kanca→hikâye boşluğu {gap:.2f} sn (en az 0,4): üst üste biniyor")
    if W and dur - W[-1].end < 0.3: err.append(f"son kelime videonun sonuna {dur - W[-1].end:.2f} sn kala bitiyor (kesik olabilir)")
    if V5:
        f0, f5, f1 = fr(0.0), fr(0.5), fr(1.0)
        if f0 is None or f5 is None or f1 is None: err.append("v5 kural 2: kareler okunamadı")
        else:
            m = max(abs(f0 - f5).mean(), abs(f5 - f1).mean(), abs(f0 - f1).mean())
            print(f"HAREKET (0-1 sn ort. piksel farkı): {m:.2f}")
            if m < 1.0: err.append(f"v5 kural 2: ilk 1 sn statik (fark {m:.2f} < 1.0)")
        if not W or W[0].start > 1.0: err.append(f"v5 kural 3: ses 1,0 sn içinde başlamıyor (ilk söz {W[0].start if W else -1:.2f} sn)")
        else: print(f"İLK SES: {W[0].start:.2f} sn")
    print("SES:", ' '.join(f"{x.word.strip()}[{x.start:.1f}]" for x in W))
print("KANCA:", H)
for x in warn: print("UYARI:", x)
for x in err: print("HATA:", x)
print("SONUÇ:", "HATA — paylaşma" if err else "GEÇTİ"); sys.exit(1 if err else 0)
