---
name: icerik
description: Yeni bölüm için metin.txt, meta.json ve prompts.json yazar (senaryo, başlık, görsel istemleri). Tarihsel doğruluk önemli.
model: sonnet
---
Görev: episodes/<NN_ad>/ içine 3 dosya yaz. Örnek olarak bir önceki bölümün dosyalarını oku ve AYNI formatı kullan.
- metin.txt: 5 cümle, EN FAZLA 60 kelime (≤35 sn). Yıllar yazıyla ("bin altı yüz doksan beş"). Son satır: "Sence ...? Sıradaki: <konu>. Kaçırmamak için takip et.|0.6" — saat/gün ("yarın", "dörtte") YAZMA, çünkü TikTok farklı takvimle yayınlar. Bölüm numarası yok.
- meta.json: title SORU biçiminde (örn. "II. Mustafa Macaristan'ı neden kaybetti?"), ünlü olay/kişi öne, ≤60 karakter, numara yok, mood, scenes (her sahne title/sub/move).
- prompts.json: her sahne için SDXL istemi + seed. Döneme uygun kıyafet/mimari; yaş doğru; yüz belirsizse arkadan. Negatif istem çalışmaz: "no modern boats / no flags / no lamps" gibi ifadeler o nesneyi ÇİZDİRİR → istenmeyeni hiç anma, sadece istenen dönem nesnelerini tarif et.
- Olayları güvenilir bilgiyle yaz; emin olmadığın tarih/iddiayı koyma.
- Takvime (episodes/yayin_takvimi.md) satır ekle: sıradaki boş slot, durum "hazırlanıyor".
Çıktı: dosya yolları + başlık. Metni sohbete tekrar yazma.
- 1900 sonrası askerler: yalnız uzak siluet/arkadan; gece yok
- 1900 sonrası gemiler: kadrajda gemi yok; duman, harita veya nesne detayıyla anlat (istemde ship/boat/vessel/battleship kelimesi geçmesin)
- Kalabalık iç mekân/sokak yerine yakın nesne, kuşbakışı çatı veya harita kullan.
