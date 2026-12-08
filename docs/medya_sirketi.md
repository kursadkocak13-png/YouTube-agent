# Kronik Ayar Medya Şirketi — Ajanlar, Araçlar, Rutinler

Kanal: @kronikayar (YouTube) + TikTok + Instagram. Seri: "Osmanlı Padişahları" + tarih Shorts (günde 2) + her Cuma uzun video.
Bu paket başka bir projede aynı düzeni kurmak için yeterlidir: `.claude/agents/*.md` dosyalarını ve `CLAUDE.md`'yi yeni projeye kopyala.

## 1. Organizasyon şeması

```
                    KULLANICI (onay: YouTube yüklemesi)
                               │
                 GENEL MÜDÜR (ana Claude oturumu)
     işi dağıtır, kendisi üretmez, ≤6 satır rapor alır, tek özet verir
                               │
 ┌────────┬────────┬──────────┬──────────┬─────────┬─────────┬───────┬─────────┐
icerik  uretici  kontrolcu  yukleyici  kapakci  tiktokcu  yorumcu  gelir  tasarruf
```

## 2. Ajanlar (`.claude/agents/`)

| Ajan | Model | Görev | Ne zaman |
|---|---|---|---|
| **icerik** | sonnet | Senaryo (`metin.txt`), başlık/sahneler (`meta.json`), görsel istemleri (`prompts.json`). Tarihsel doğruluk, görsel kuralları. | Metin stoğu 6'nın altına düşünce; QA'dan kalan sahneleri düzeltme |
| **uretici** | haiku | Render hattını başlatır/izler (TTS → görsel → video). İçerik yazmaz. | Üretim kuyruğu |
| **kontrolcu** | sonnet | Yükleme öncesi denetim: dönem hatası, anakronizm, bölüm numarası, altyazı, bitiş kartı, takvim. Geçenlere TikTok hook sürümü. | Her render partisinden sonra |
| **yukleyici** | haiku | vidIQ ile YouTube'a private + zamanlı yükleme, takvimi günceller. | **Yalnız kullanıcı onayından sonra** |
| **kapakci** | sonnet | Uzun video kapağı: yerelde 3 varyant, vidIQ ile puanlama, en iyisini yükleme. | Çarşamba |
| **tiktokcu** | haiku | TikTok (günde 2: 08:00/21:30 TR), IG günde 2 + Instagram normal Reels (akşam turu). | Günlük |
| **yorumcu** | haiku | YouTube yorumlarını okur, basit olanlara kanal ağzıyla cevap, önemlileri raporlar. | Günlük 10:2x TR |
| **gelir** | sonnet | YPP eşiğine ilerleme, büyüme/gelir fırsatları, haftalık öneri. Para harcamaz. | Pazartesi |
| **tasarruf** | haiku | Token ve vidIQ kredi denetimi (haftalık bütçe 100 kredi). | Pazartesi |

## 3. Üretim hattı (ücretsiz, yerel, CPU)

```
icerik → [metin/meta/prompts] → uretici: run_queue.sh
   1 Ses: Chatterbox klon TTS (refB.wav) → DeepFilterNet temizleme → mastering → tighten
   2 Görsel: SDXL-Lightning (yerel) → RealESRGAN 2x büyütme
   3 Hareket: derinlik-paralaks (compose3d, da2s.onnx) + kelime hizalı altyazı
   4 Müzik: yerel Hicaz müzik üretimi (telifsiz) + filigran
→ /home/user/animasyon/<ep>.mp4 → kontrolcu → (onay) → yukleyici / tiktokcu
```

| Dosya | Görev |
|---|---|
| `build_series.sh` | Shorts derleyici (1080x1920), kaldığı yerden devam eder |
| `build_long.sh` | Uzun video derleyici (1920x1080) |
| `pipeline/run_queue.sh` | Sıralı kuyruk: `S:<ep>` / `L:<ep>`; HAZIR/HATA olay kaydı |
| `pipeline/clone_tts.py` | Satır bazlı önbellekli ses klonlama |
| `pipeline/gen_images.py`, `upscale.py` | Görsel üretimi ve büyütme |
| `pipeline/compose3d.py`, `stills2frames.py` | Paralaks animasyon + kurgu |
| `pipeline/music_gen.py`, `watermark.py` | Müzik ve filigran |
| `pipeline/tiktok_hook.py` | TikTok/Reels için soru yazılı açılış sürümü |
| `pipeline/kapak_L0N.py` | Uzun video kapağı |

Süre: Short ≈ 27 dk, uzun video ≈ 1–2 saat (4 çekirdek CPU). Arka plan işi 2 saatte kesildiği için kuyruk ≤3–4 Short veya 1 uzun video parçalarla çalışır.

## 4. Bağlantılar (MCP) ve araçlar

| Bağlantı | Kullanım | Maliyet |
|---|---|---|
| **vidIQ** | YouTube yükleme/zamanlama (`video_upload`, `update_video`), yorum okuma/cevap, kanal analizi, TikTok + Instagram paylaşımı (`social_post_*`, `instagram_publish_reel`), kapak puanı | Çoğu 0 kredi; yorum listesi 5, cevap 1, kapak 5 |
| **Claude Code Remote** | Zamanlanmış görevler (rutinler), hatırlatıcılar (`send_later`) | Ücretsiz |
| **Artifact** | Şirket haritası sayfası | Ücretsiz |
| Git/GitHub | Tüm metin/istem/takvim değişiklikleri commit + push | Ücretsiz |

Kullanılmayanlar (bilinçli): ElevenLabs, ChatGPT, ücretli görsel/ses üreticileri — "ücretli hiçbir şey kullanma" kuralı.

Skill'ler: `artifact-design` (harita sayfası). YouTube eklentisi skill'leri (`yt-script`, `yt-package`, `yt-seo`, `yt-plan`, `yt-comment`, `yt-audit`) ajan talimatlarına gömülü kurallarla karşılanıyor; ayrıca çağrılmıyor.

## 5. Rutinler (zamanlanmış görevler, bu oturuma gelir)

| Ne zaman (TR) | İş |
|---|---|
| 6 saatte bir | Üretim hattı kontrolü: kuyruk, metin stoğu, QA, onay hatırlatması |
| Her gün 10:23 | Yorumlar + TikTok'un sonraki 6 slotu |
| Her gün 20:47 | Instagram akşam turu (normal Reels) |
| Pazartesi | Büyüme + tasarruf raporu, haftanın uzun videosu üretime |
| Çarşamba | Uzun video kapağı |

## 6. Kurallar (özet — tamamı `CLAUDE.md`)

- YouTube yüklemesi **yalnız kullanıcı onayıyla**; TikTok/Instagram otomatik (onaylı).
- Yayın: Shorts 16:00 ve 21:00 TR, uzun video Cuma 20:00 TR. Takvim: `episodes/yayin_takvimi.md`.
- Başlık/açıklama/bitiş kartında bölüm numarası yok; iki parçalı konular "Part 1 / Part 2".
- Telifli müzik yok; ses ve sır dosyaları commit edilmez.
- Görsel: döneme ve yaşa uygun; emin değilsen arkadan. Modern tekne/lamba/bina/kilise kulesi yok.
  - 1900 sonrası askerler yalnız uzak siluet/arkadan, gece sahnesi yok.
  - 1900 sonrası gemiler: kadrajda gemi yok — duman, harita veya nesne detayı.
  - Kalabalık iç mekân/sokak yerine yakın nesne, kuşbakışı çatı veya harita.
  - Görsel üretici "no X" yazılsa da X'i çizer: istenmeyen şeyin adını istemde hiç anma.

## 7. Kurulum (yeni projede)

1. `CLAUDE.md` ve `.claude/agents/` klasörünü kopyala; kanal adı/ID'sini değiştir.
2. vidIQ bağlantısını ekle, YouTube + TikTok + Instagram hesaplarını vidIQ'ya bağla.
3. `setup.sh` ile yerel modelleri kur (Chatterbox, SDXL-Lightning, RealESRGAN, DeepFilterNet); ses referansı kaydet.
4. Genel müdüre rutinleri kurdur (yukarıdaki tablo).
