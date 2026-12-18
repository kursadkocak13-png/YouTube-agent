# 18 Ara ekip toplantısı — karar ve yol haritası
Kaynak: docs/buyume_analizi.md + 9 ajan raporu. Kullanıcı: "ne yapılması gerekiyorsa onu yapalım".

## Teşhis (tek cümle)
İzleniyoruz (30 günde ~90K) ama takip edilmiyoruz (~1/1000): açılış zayıf, kimlik yok, video çok ve benzer, bilgi var hikâye yok, yorum/paylaşım çağrısı yok, ses/görüntü tek düze.

## Yapıldı (18 Ara)
- Kimlik: "Divan Defteri | Osmanlı Hikâyeleri" — IG @divandefteritr, YouTube @divandefteri; TikTok kullanıcı adı 22 Ara (hatırlatıcı kurulu). Bio'da "kurgusal" yok.
- YouTube banner + profil görselleri (indir/kimlik/), karakterli profil seçenekleri çiziliyor.
- Toplantı/rapor düzeni: sesli + yazılı toplantı sayfası (CLAUDE.md TOPLANTI kuralı).

## Uygulanıyor
| İş | Sorumlu | Durum |
|---|---|---|
| KANCA v5: soru değil sahne cümlesi (insan+an+gerilim), ilk 1 sn hareket, ses ≤1 sn, son satır iki seçenekli soru | icerik (docs/kanca_v5.md) + kontrolcu (kanca_kontrol.py) | yazılıyor |
| Carousel kuralı: 1. kare sahne cümlesi, son kare taraf seç + "bilmeyen birine gönder" | icerik + kapakci (docs/carousel_kurali.md) | yazılıyor |
| Kanal ilk yorumu (iki seçenekli soru) — vidIQ TT/IG yorum yazamıyor | kullanıcı elle; metni ajan hazırlar | her paylaşımda |
| Anlatıcı karakter (Divan kâtibi/meddah) — profil + videolarda konuşan anlatıcı (ağız hareketli, yerel/ücretsiz; SadTalker benzeri, kurulum öncesi güvenlik kontrolü) | uretici | karakter seçimi sonrası 5 sn pilot |
| Harita animasyonu formatı (yerel) | uretici | pilot |

## Kurallar (sonraki her video)
1. Günde platform başına 1 güçlü video (az ama iyi).
2. Tek insan, tek an, tek gerilim; padişah tanıtımı yok.
3. Kanca v5 + kontrol GEÇTİ, ses kontrolü GEÇTİ, kare şeridi kullanıcıya, paylaşım öncesi izin.
4. Ölçüm: her sabah raporunda yeni kalıp videoların ilk 3 sn kaydırma oranı + takipçi/1000 izlenme; 7 gün sonra (25 Ara) eski kalıpla kıyas.

## Kullanıcı kararı bekleyenler
- 22 Ara slotu: 112 Nene Hatun paylaşılsın mı?
- YouTube zamanlı stok 8 Ocak'ta bitiyor: sonrası kapatılsın mı / yeniden planlansın mı?
- Anlatıcı karakter seçimi (4 seçenek gönderilecek).

## Hedef
İlk hedef 1.000 takipçi (TT önde). Para kazanma eşiği şimdilik uzak; 1 Şubat 2027 sonrası YPP eşiği yükseliyor (gelir ajanı notu, doğrulanacak).
