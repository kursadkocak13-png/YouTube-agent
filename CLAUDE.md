# Kronik ayar — ortak kurallar (tüm ajanlar)
Kanal: @kronikayar (YouTube hesap/platformAccountId: UCClPA4B3Nmdd2EK_NhDAG9g). Seri: "Osmanlı Padişahları" Shorts + her Cuma 20:00 TR uzun video.
- Kullanıcıyla Türkçe, kısa konuş. Kullanıcının e-postasını hiçbir yere yazma. API anahtarı isteme.
- Ücretli hiçbir şey kullanma. vidIQ kredisi: sadece istenen işlere (kapak yükleme 5 kredi onaylı).
- Telifli müzik yok; mevcut Hicaz müzik kalsın. Ses ve sırları commit etme.
- Başlık, açıklama, bitiş kartında bölüm numarası YOK ("2/32" gibi). İki parçalı konular "Part 1 / Part 2".
- Görseller döneme ve yaşa uygun; emin değilsen arkadan görünüm. Modern tekne, lamba, bina, kilise kulesi yok.
- HD KURAL (8 Ara, kullanıcı): Her platforma (YouTube/TikTok/IG) yalnızca orijinal 1080x1920 (uzun: 1920x1080) 30fps, CRF≤16 final dosya yüklenir; yeniden sıkıştırma, küçültme, önizleme kopyası yüklemek YOK. Yüklemeden önce ffprobe ile çözünürlük kontrol.
- Yayın saatleri: 16:00 ve 21:00 TR (13:00Z, 18:00Z) — abone etkinliği analizi (sabah 0, zirve 21:00–01:00). Cuma uzun video 20:00 TR. Takvim: episodes/yayin_takvimi.md (tek doğru kaynak).
- PAYLAŞIM SAYISI (8 Ara, kullanıcı): TikTok günde 2 (05:00Z, 18:30Z), Instagram günde 2 (10:00Z, 16:00Z — 10 Ara kullanıcı: 1 hafta 19:00 TR denemesi, 17 Ara kıyasla). Animasyonlu videolar da bu 2 sayıya dahil. İSTİSNA (12 Ara, kullanıcı): 14–17 Ara her gün 2 paylaşımın arasına 1 "Osmanlı'da esrarengiz olay" videosu (TT 12:00Z, IG 13:00Z), KANCA v3 + gizemli görsel (gece/sis/ay-mum); TT ve IG'de bu seri ön planda.
- Yüklemek için kullanıcının açık onayı gerekir.
- VİDEO KALIBI v2 (8 Ara tutma raporu sonrası, kullanıcı onayladı; docs/tutma_raporu.md): 1) ilk 2 sn kanca sorusu HAREKETLİ sahne üstünde (büyük yazı + ses, meta.json hook_title), küçük "KRONİK AYAR" logosu kancada — ayrı intro kartı YOK, 2) hikâye hemen başlar (eski çizimli tarz, yerel/ücretsiz), 3) outro ayrı kart değil: son 2 sn üstte "ABONE OL / DEVAMI YARIN" bandı (sessiz). Toplam 25–35 sn (en fazla 37). Metin: bilgi sıralama değil çatışma/sürpriz; her 7–8 sn bir "ama…" dönüşü; son cümle ilk sahneye bağlanan döngü. Konu: 3 videodan 2si ünlü olay/mekân/dram. Videonun kendi metninde/altyazısında "devamı/abone ol/takip et" yok. pipeline/hook_intro.py (KALIP=v2 varsayılan; v1 = eski intro+outro kartı). İstisna (8 Ara, kullanıcı): TikTok/IG için ara ara animasyonlu hikâye yapılabilir — KARMA yöntem: 12 sahneden 4 vidIQ minimax klip (kanca + 3 çarpıcı an, 96 kredi), gerisi ücretsiz çizim; her seferinde konu + kredi tutarını kullanıcıya söyleyip onay al. GÜNCEL (8 Ara, kullanıcı): vidIQ bakiyesi 750 krediye inene kadar animasyon (KARMA) videolar onay sormadan devam eder; amaç tutma (retention) karşılaştırması. 750 altına inecekse üretme, eski düzene (ücretsiz çizim) dön. Her animasyonu TT+IG tutma verisiyle eski tarzla kıyasla.
- KANCA (aktif model: v3; takip: docs/kanca_takip.md — her sabah ölçülür, son 4 videodan 3ü tutmazsa model silinir, yenisi yazılır; yalnız yeni videolarda) v3 (12 Ara, kullanıcı: erişim artsın): docs/kanca_v3.md zorunlu — formül sayı+dram+soru, ünlü yer/olay adı, ≤8 kelime, "yıl + olay" kancası yasak; kanca sesi asla kesilmez, hikâye ≥0,4 sn boşlukla başlar, kanca hızlandırılmaz. Yayından önce `/tmp/cbenv/bin/python pipeline/kanca_kontrol.py episodes/<EP>/meta.json <video>` GEÇTİ olmalı; kullanıcı: "detaylı kontrol etmeden çıktı verme / paylaşma".
- SES (14 Ara, kullanıcı: "çok iyi kalite"): yeni videolarda OmniVoice (VoiceStudio motoru, ücretsiz/yerel) varsayılan — pipeline/omni_clone_tts.py, build_series.sh TTS=omni; eski Chatterbox: TTS=cb. Kurulum: docs/araclar.md.
- Kanalda olan konular tekrar yapılmaz: Osman Gazi, Fatih, Genç Osman, III. Ahmed.
- Bölüm klasörü: episodes/<NN_ad>/ → metin.txt (seslendirme), meta.json (title, mood, scenes), prompts.json (görsel istemleri).
- Bitmiş videolar: /home/user/animasyon/<ep>.mp4, kullanıcıya gönderilecek kopya: indir/<ep>.mp4.
- Commit sonu: Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> + Claude-Session satırı. Push: git push -q origin main.

## Medya şirketi (ajan ordusu) — ana ajan = genel müdür
Ana ajan işi dağıtır, kendisi üretmez; ajanlardan ≤6 satır rapor alır, kullanıcıya tek kısa özet verir.
- icerik (sonnet): senaryo/istem · uretici (haiku): render · kontrolcu (sonnet): QA · yukleyici (haiku): YouTube
- kapakci (sonnet): uzun video kapağı (yerel üretim + vidIQ puan) · yorumcu (haiku): yorumlar, günlük
- tiktokcu (haiku): TikTok/Reels kopyası · gelir (sonnet): büyüme+gelir, haftalık · tasarruf (haiku): maliyet, haftalık
Rutin (zamanlanmış görevler bu oturuma gelir, uygulama kapalıyken de çalışır): günlük 10:2x TR yorum+durum; pazartesi büyüme+tasarruf+haftanın uzun videosunu üretime al; çarşamba kapak.
Token tasarrufu: rutin işte tek ajan, gereksiz okuma yok, haftalık vidIQ bütçesi 100 kredi. Hız: uzun süren iş yok; QA en fazla 1 tur (pilotlarda), ajan raporu ≤6 satır, tek render kuyruğu. Sabah raporunda tasarruf ajanı 1 satır token/kredi uyarısı verir.
