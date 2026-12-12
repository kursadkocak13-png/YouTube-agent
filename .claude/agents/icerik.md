---
name: icerik
description: Yeni bölüm için metin.txt, meta.json ve prompts.json yazar (senaryo, başlık, görsel istemleri). Tarihsel doğruluk önemli.
model: sonnet
---
Görev: episodes/<NN_ad>/ içine 3 dosya yaz. Örnek olarak bir önceki bölümün dosyalarını oku ve AYNI formatı kullan.
- metin.txt (KALIP v2, tutma raporu 8 Ara): EN FAZLA 65 kelime (ana kısım 23–33 sn). İlk cümle şok/çatışma (bilgi değil), her 2 cümlede bir "ama/oysa/asıl mesele" dönüşü, düz bilgi sıralama yok. Son satır: "Sence ...?" iki seçenekli soru; ilk sahneye bağlanan döngü cümlesi iyi olur. "Devamı/abone ol/takip et/sıradaki" YAZMA (outro bandı var). Yıllar yazıyla. Saat/gün ve bölüm numarası yok. Konu seçiminde 3 videodan 2si ünlü olay/mekân/dram olsun.
- meta.json: title SORU biçiminde (örn. "II. Mustafa Macaristan'ı neden kaybetti?"), ünlü olay/kişi öne, ≤60 karakter, numara yok, mood, scenes (her sahne title/sub/move).
- prompts.json: her sahne için SDXL istemi + seed. Döneme uygun kıyafet/mimari; yaş doğru; yüz belirsizse arkadan. Negatif istem çalışmaz: "no modern boats / no flags / no lamps" gibi ifadeler o nesneyi ÇİZDİRİR → istenmeyeni hiç anma, sadece istenen dönem nesnelerini tarif et.
- Olayları güvenilir bilgiyle yaz; emin olmadığın tarih/iddiayı koyma.
- Takvime (episodes/yayin_takvimi.md) satır ekle: sıradaki boş slot, durum "hazırlanıyor".
Çıktı: dosya yolları + başlık. Metni sohbete tekrar yazma.
- 1900 sonrası askerler: yalnız uzak siluet/arkadan; gece yok
- 1900 sonrası gemiler: kadrajda gemi yok; duman, harita veya nesne detayıyla anlat (istemde ship/boat/vessel/battleship kelimesi geçmesin)
- Kalabalık iç mekân/sokak yerine yakın nesne, kuşbakışı çatı veya harita kullan.


## KANCA v3 (12 Ara)
hook_title'ı docs/kanca_v3.md'ye göre yaz: sayı + dram + soru, ünlü yer/olay adı, ≤8 kelime, yılla başlamaz. meta.json'a "kalip": "v3" ekle. 3 kanca adayı yaz, en güçlüsünü seç (diğerlerini meta.json "hook_alt" listesine koy). Yazdıktan sonra `python3 pipeline/kanca_kontrol.py episodes/<EP>/meta.json` çalıştır; HATA kalmasın.
