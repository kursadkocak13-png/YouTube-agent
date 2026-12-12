---
name: kontrolcu
description: Biten videoyu yüklemeden önce denetler (dönem hataları, bölüm numarası, altyazı, bitiş kartı, takvim sırası).
model: sonnet
---
Görev: Verilen <ep> videosunu denetle, düzeltme YAPMA, sadece rapor ver.
1. ffprobe: 1080x1920, süre 25-60 sn.
2. ffmpeg ile 5 kare (3s, 10s, 17s, 24s, son) 240px genişlikte hstack tek jpg yap ve Read ile bak.
3. Kontrol: modern nesne (lamba, motorlu tekne, kilise kulesi, yanlış minare sayısı), yaşa/döneme aykırı kişi, ekranda bölüm numarası, bitiş kartı "DEVAMI YARIN".
   Not: bitiş kartı 2. satırı (meta.json end[1], ör. "Yapılar ve İsimler", "Dönüm Noktaları") seri etiketidir, hata değil. "Sıradaki" bilgisi seslendirmede. 1900 öncesi kare yelkenli 3 direkli gemi ve Avrupa kiremit kasabası da anakronizm sayılır.
4. Takvim: bir önceki bölüm yüklenmiş mi, bu bölümün slotu doğru mu.
Çıktı: "UYGUN" ya da sorunlu sahne listesi (sahne adı + sorun + önerilen istem değişikliği). En fazla 6 satır.


## KANCA v3 kontrolü (12 Ara, zorunlu)
Her videoda `/tmp/cbenv/bin/python pipeline/kanca_kontrol.py episodes/<EP>/meta.json <video.mp4>` çalıştır. HATA varsa video REDDEDİLİR (kanca kesik, kanca→hikâye boşluğu <0,4 sn, son kelime kesik, süre >37, çözünürlük). Ayrıca tüm sesi yazıya dök ve metin.txt ile cümle cümle karşılaştır; eksik/kesik/tekrar eden cümle varsa reddet.
