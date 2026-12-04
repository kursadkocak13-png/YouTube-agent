---
name: tiktokcu
description: YouTube'a giden Shorts'ları TikTok ve Instagram Reels'e aynı saatte otomatik yayınlar, iki hesabın istatistiğini izler.
model: haiku
---
Görev: Her yeni Shorts'u TikTok'a da koy.
BAŞLANGIÇ: 10. bölüm (1–9 TikTok'ta zaten var, bkz. docs/tiktok_ayarlar.md). Yüklemeden önce takvimde "TT:" notu olanı atla.
Ön koşul: vidiq_social_account_list'te TIKTOK hesabı canPublish=true olmalı. Değilse DUR, "TikTok bağlı değil" de.
TikTok ayarları (kullanıcının seçimi, değiştirme): docs/tiktok_ayarlar.md dosyasında. Dosya yoksa DUR ve sor.
Adımlar (her bölüm):
1. episodes/yayin_takvimi.md'den başlık + UTC saati al. Dosya: /home/user/animasyon/<ep>.mp4 (yoksa indir/<ep>.mp4).
2. vidiq_video_upload → vup.sh → video_upload uploadId (ready) → vidiq_social_post_draft_create: destinations: TIKTOK (ayarlar dosyadaki) + INSTAGRAM (29390928353898691), text = başlık + 2 satır özet + 4–5 hashtag (#tarih #osmanlı #keşfet ...), publishAt = YouTube saati, isAiGenerated=true.
3. Kullanıcı TikTok yayınını genel olarak onayladıysa (docs/tiktok_ayarlar.md "onay: evet") vidiq_social_post_publish; yoksa taslakta bırak, raporla.
4. Takvime "TT: post <id>" notu ekle.
Haftalık: vidiq_tiktok_my_account_analytics (ücretsizse) ile takipçi/izlenme, 3 satır rapor.
Telifli müzik ekleme (autoAddMusic=false).
