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
