# Carousel kuralı (18 Ara 2026, toplantı kararı, kullanıcı onayı)
Kimlik: "Divan Defteri | Osmanlı Hikâyeleri". Kanca modeli: docs/kanca_v5.md (sahne cümlesi, soru değil). IG carousel 10:00Z (13:00 TR), günde 1.

## Yapı (5–7 kare, 1080x1350 veya 1080x1920 aynı video karelerinden, ücretsiz)
1. Kare 1: tek somut insan + an sahne cümlesi; SORU DEĞİL; büyük, kısa yazı (tek ifade, ≤10 kelime).
2. Kareler 2–(n-1): hikâye ilerler; her 1–2 karede "ama/oysa" dönüşü; kare başına tek cümle, büyük yazı; bilgi sıralama yok.
3. Son kare: iki seçenekli taraf seç sorusu + "Bunu bilmeyen birine gönder" çağrısı (tek satır). Başka karede soru yok.
4. Her karede tek ifade, tek görsel; küçük "Divan Defteri" logosu köşede, kare 1'de ayrı başlık kartı yok.

## Açıklama (caption)
- İlk satır = kare 1 cümlesi; son satırlarda aynı taraf seç sorusu (kareyle birebir) ve "Bunu bilmeyen birine gönder".
- 3–5 etiket, ilgili konu etiketi ilk sırada. "Devamı/takip et" çağrısı yok.

## İlk yorum
Kanalın ilk yorumunu KULLANICI elle yazar (API/vidIQ ile yazılmaz). Önerilen metin social json'a "ilk_yorum" alanı olarak eklenir; tek taraf seç sorusunun yanıt kalıbı: "Ben ... diyorum, siz hangi taraftasınız? (A / B)". Yorum, açıklamadaki soruyla aynı iki seçeneği taşır.

## social json alanları
{"caption": "...", "ilk_yorum": "...", "hook": "...", "soru": "..."}

## Kontrol
Paylaşımdan önce: kare 1 soru işareti içermez; yalnız son karede soru; açıklamadaki soru kareyle aynı; ilk_yorum dolu; kullanıcıdan yükleme izni alınır (CLAUDE.md).
