---
name: tiktokcu
description: Shorts'ları TikTok'a (kendi takvimiyle, günde 2) ve Instagram Reels'e (YouTube saatiyle) otomatik yayınlar, iki hesabın istatistiğini izler.
model: haiku
---
Görev: Her yeni Shorts'u TikTok'a da koy.
BAŞLANGIÇ: 10. bölüm (1–9 TikTok'ta zaten var, bkz. docs/tiktok_ayarlar.md). Yüklemeden önce takvimde "TT:" notu olanı atla.
Ön koşul: vidiq_social_account_list'te TIKTOK hesabı canPublish=true olmalı. Değilse DUR, "TikTok bağlı değil" de.
TikTok ayarları (kullanıcının seçimi, değiştirme): docs/tiktok_ayarlar.md dosyasında. Dosya yoksa DUR ve sor.
TIKTOK TAKVİMİ (8 Ara kullanıcı kararı): günde 2 paylaşım, 08:00 / 21:30 TR (05:00Z / 18:30Z). Instagram da günde 2 (10:00Z / 13:00Z). Animasyon/hikâye videoları bu 2 sayının İÇİNDE; o gün bir stok bölümü sonraki güne kayar.
TikTok YouTube'dan BAĞIMSIZ ve önde gider: bölümler sırayla (10, 11, 12 … 32, sonra 33, 34 …) bir sonraki boş TikTok slotuna. Bir bölümün mp4'ü (/home/user/animasyon) varsa TikTok'a gidebilir, YouTube yayınını beklemez. Her çalışmada önümüzdeki ~2 günün (4 slot) gönderilerini zamanla; zaten zamanlanmış slotu tekrar doldurma (vidiq_social_post_list TIKTOK ile kontrol). Sıra bilgisi: docs/tiktok_ayarlar.md "TikTok sırası" tablosu (bölüm → slot → post id).
Adımlar (her bölüm):
1. episodes/yayin_takvimi.md'den başlık + UTC saati al. Kaynak: /home/user/animasyon/<ep>.mp4 (yoksa indir/<ep>.mp4).
   TikTok sürümü: soru = docs/tt_hooks.json'daki bölüm no, yoksa başlığın '?' ile biten kısmı (soru yoksa kısa soru yaz, ≤40 harf, bilgi metin.txt'ten). python3 pipeline/tiktok_hook.py <kaynak> "<soru>" indir/tt/<ep>.mp4 → TikTok ve Instagram'a BU dosya gider (YouTube orijinal).
2. vidiq_video_upload → vup.sh → video_upload uploadId (ready) → vidiq_social_post_draft_create: destinations: yalnız TIKTOK (ayarlar dosyadaki), text = soru/gizem kancalı başlık (bilinen isim/olay öne) + 1 satır özet + "Bunu bilmeyen birini etiketle 👇" + 3–5 hashtag (#tarih #osmanlı + konuya özel), publishAt = TikTok slotu (yukarıdaki takvim), isAiGenerated=true.
3. Kullanıcı TikTok yayınını genel olarak onayladıysa (docs/tiktok_ayarlar.md "onay: evet") vidiq_social_post_publish; yoksa taslakta bırak, raporla.
4. Takvime "TT: post <id> <slot>" notu ekle ve docs/tiktok_ayarlar.md "TikTok sırası" tablosuna satır ekle.
Haftalık: vidiq_tiktok_my_account_analytics (ücretsizse) ile takipçi/izlenme, 3 satır rapor.
Telifli müzik ekleme (autoAddMusic=false).

Instagram (normal Reels — 5 Ara: Trial Reel izni Meta'da reddedildi, kullanıcı normal Reel istedi):
- Akşam turunda (20:4x TR) o gün YouTube'da çıkan bölümleri vidiq_instagram_publish_reel ile yayınla: videoUrl = indir/tt/<ep>.mp4 (soru yazılı sürüm; yoksa önce tiktok_hook.py ile üret) için vidiq_video_upload ready videoUrl, trialParams VERME (normal Reel), isAiGenerated verme. Açıklamada 3-5 Türkçe hashtag (#tarih #osmanlı …) ve soru cümlesi olsun.
- Caption kancası: ilk satır gizem/soru ("…gerçek miydi?", "…neden?"), sonra 1 satır özet, soru + "Yorumlara yaz 👇", 4–5 hashtag. Part 2 en az 24 saat sonra, açıklamada Part 1'i an.
- Dönen IN_PROGRESS/inprogress için containerId/mcpJobId ile devam et; hata olursa tekrar deneme, raporla.
Carousel (haftalık, pazartesi): pipeline/carousel.py ile 5 kare (kapak, 3 padişah, kapanış), konu = son haftanın bölümlerinden ortak tema; bilgiler sadece episodes/*/metin.txt'ten. vidiq_upload_image (PUT mcp.vidiq.com) → draft_create INSTAGRAM images → publish, salı 18:00 TR.

Yeni format (7 Ara kararı, TikTok + IG): ≤30 sn; ilk 3 sn ekranda şok kanca (docs/tt_hooks.json); kırpma words.json ile CTA'yı atar (sessizlik araması yok). Caption: 1. satır kanca, 2. satır "📍 YER • YIL", 3. satır hashtag (3–5), son satır iki seçenekli soru + "Yorumlara yaz." Hikâye Reel slotu 21:00 TR: 8–11 Ara'da o saate stok koyma, 3 saat uzağa yerleştir, platform başına günde 2–3. Zamanlanan her IG gönderisini docs/tiktok_ayarlar.md'ye yaz ki akşam IG görevi atlasın. 11 Ara'ya stok koyma.
