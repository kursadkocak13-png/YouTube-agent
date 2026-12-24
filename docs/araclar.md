# Açık kaynak araç değerlendirmesi (13 Ara 2026)

| Araç | Karar | Neden |
|---|---|---|
| VoiceStudio (OmniVoice motoru) | KURULDU, deneniyor | Ücretsiz, yerel, Türkçe klon ses. Chatterbox'a alternatif. `pipeline/omni_tts.sh` |
| FewChat | Hayır | Cloudflare ücretli plan (5$/ay) → "ücretli yok" kuralı |
| EffectCraft | Hayır | Masaüstü GUI; otomatik hattımıza bağlanmıyor |
| Concat | Hayır (konteyner) | Masaüstü editör; kullanıcı kendi bilgisayarında elle düzenleme için kullanabilir |
| Lynote | Hayır | Toplantı notu, işimizle ilgisiz |
| Tuff | Hayır | Proje yönetimi; ajan ekibi + takvim zaten var |
| Suparagent | Hayır | Ajan ekibi ve zamanlanmış görevlerimiz aynı işi yapıyor |

## OmniVoice kurulumu (konteyner silinirse tekrar)
```
mkdir -p /tmp/tools && git clone -q --depth 1 https://github.com/debpalash/VoiceStudio.git /tmp/tools/VoiceStudio
uv venv -q /tmp/ovenv --python 3.13
VIRTUAL_ENV=/tmp/ovenv uv pip install --index-url https://download.pytorch.org/whl/cpu torch==2.10.0 torchaudio==2.10.0
VIRTUAL_ENV=/tmp/ovenv uv pip install "transformers>=5.10.0" accelerate soundfile librosa pydub audioop-lts numpy safetensors huggingface_hub
```
İlk çalıştırmada model (k2-fsa/OmniVoice, ~2,3 GB) Hugging Face'ten iner. CPU'da 3 cümle ≈ 3 dk.
Lisans: AGPL-3.0 (yalnız kendi kullanımımız; kodu dağıtmıyoruz).

## İlk test (13 Ara): aynı 3 cümle, refB referansı
- Chatterbox: 13,0 sn, Whisper birebir doğru.
- OmniVoice: 9,7 sn (daha hızlı tempo), "hapishaneye" → "kapishaneye" duyuldu.
- Karar kullanıcı dinledikten sonra: indir/ses_karsilastirma_1chatterbox_2omnivoice.mp3

## Watch eklentisi (claude-video, 14 Ara)
- Kurulum: `claude plugin marketplace add bradautomates/claude-video` + `claude plugin install watch@claude-video` (user scope).
- yt-dlp: ayrı ortam /tmp/ytenv (`pip install -U "yt-dlp[default,curl-cffi]"`), /usr/local/bin/yt-dlp bağlantısı. Python 3.13, ffmpeg 6.1 hazırdı.
- Yalnız yerel mod (`--engine local`); Gemini anahtarı kullanılmaz. Bulut ağında youtube.com kapalı → YouTube linki indirilemez; yerel videolar (animasyon/, indir/) çalışır.

## Konuşan karakter (19 Ara) — pipeline/konusan/
Tamamen yerel/ücretsiz, ticari lisans sorunu yok (SadTalker'ın BFM yüz modeli lisans riski taşıdığı için ana yol bu).
- `bash pipeline/konusan/konus.sh <karakter.png> <metin.txt> <cikti.mp4>` → 1080x1920 30fps, -16 LUFS.
- landmark.py: 68 yüz noktası (SadTalker klasöründeki yerel facexlib ağırlıkları). zamanla.py: faster_whisper kelime zamanı + Türkçe harf→ağız şekli + ses zarfı. kukla.py: tek remap ile çene düşmesi/ağız yuvarlama, ağız içi + diş, göz kırpma (kapak derisi kaydırma), kaş kalkması, baş eğilme/sallanma (gövde sabit), nefes. 1024 görsel ~20 sn, 2048 ~1 dk 40 sn (7,5 sn ses).
- En iyi sonuç: önden bakan, ağzı görünen karakter; 2048'e büyütülmüş görsel (upscale.py). HAREKET=1.0 baş hareketi şiddeti.
- GERÇEK AĞIZ ŞEKİLLERİ (19 Ara, kullanıcı: "daha gerçekçi"): viseme_uret.py karakterin 5 ağız şeklini (C/E/A/O/U) SDXL inpaint ile çizer (kukla karesi üstünden GUC=0.3). Kâtip hazır: indir/kimlik/karakter/katip_vis/ + katip_kp_2k.json + katip_konusan_2k.png. Kullanım: `VIS_DIR=indir/kimlik/karakter/katip_vis` ortamıyla kukla.py / katip_son.py / konus.sh. Mum ışığı titremesi varsayılan (MUM=0 kapatır).

## C++ 3D stiller (22 Ara deneme)
- Kaynak: github.com/petergpt/cpp-3d-styles (MIT, 630 stil). Güvenlik taraması temiz (ağ/sır/hook yok; "curl" = C++ curl-noise, subprocess yalnız ffmpeg/git). Kurulmadı; scratchpad'e klonlandı.
- `python3 -I styles.py find "<ipucu>"` → `extract <no> <klasör>` → `bash run.sh --start S --frames N --width 3424` (tek çekirdek ~9 sn/kare; 4 kopya klasörle paralel). Dikey: `crop=1080:1920`, `fps=30`, CRF 16.
- #480 Fars minyatürü (Osmanlı saray mutfağı görünümü) 6 sn deneme: animasyon/deneme_minyatur_480.mp4. Kendi hikâyemiz için C++ sahnesi uyarlanmalı.

## 3D modelleme videosu (Blender, 24 Ara; ilk örnek 117_lagari)
- Kod: `pipeline/blender/lagari/` (lib3 = model/ışık araçları, actor = insan/kanat/fişek/padişah, env = gökyüzü/deniz/saray/duman/ateş, shots = sahneler). Bütün modeller kodla özgün; ücretsiz, telifsiz.
- Çalıştırma: bpy ortamı `/tmp/bpyenv`. Sıra: ses (h.json, b.json, hm.wav, bm.wav) → `plan.py` (süreler) → `pv.sh` (küçük önizleme) → `all.sh` (tam kalite, kaldığı yerden sürer) → `mon.sh <cikti.mp4>` (efekt, müzik, altyazı, kanca).
- Süre: 1080x1920, 30 kare/sn, 4 çekirdekte kare başı 5–13 sn; 40 sn video yaklaşık 3 saat. Kareler sahne sahne silinir (disk ~1 GB yeter).
- `HOOK_Y`, `HOOK_DIM`: kanca yazısının yeri ve karartması. `sure_max` (meta.json): yalnız kullanıcı 37 sn'den uzun süre isterse.
- Kapanış sahnesi (24 Ara, kullanıcı): kitap KULLANMA, yanlış çağrışım yapıyor; minyatür fişek masanın üstünde uçar (mum, hokka, kamış kalem).
- YENİ ANLATICI SESİ "çok tok" (24 Ara, kullanıcı 4 ses içinden seçti; bu video için): OmniVoice ses tasarımı, gerçek kişi değil. `tasarla.py` (instruct "male, middle-aged, very low pitch", tohum 11, hız 0.92) referansı üretir → yerel kopya `/home/user/animasyon/ses/anlatici_cok_tok.wav`; `tam.py` satırları sabit sürede okutur (görüntü zamanları değişmez). Render ile aynı anda çalıştırma, ikisi de çok yavaşlar.
- Sinema tarzı ses denemesi (24 Ara): `pipeline/sinema_ses.sh`; 4 deneme gönderildi, kullanıcı "kalsın" dedi, kullanılmıyor.
