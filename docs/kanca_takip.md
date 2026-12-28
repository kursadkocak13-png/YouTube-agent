# Kanca takibi — tutmayan modeli sil, yenisini bul (12 Ara, kullanıcı)

Kullanıcı: "Yeni kanca modelini sadece yeni videolarda kullan. Tutmayan modeli sil, yenisini bul, yenisiyle devam. Her gün paylaşılan videoları kontrol et, peşine düş."

## Geçerli model
- **AKTİF: v3** → docs/kanca_v3.md (12 Ara'dan sonra üretilen videolar). Zamanlı eski videolara dokunulmaz.

## Ölçüt (her sabah raporunda)
Taban (12 Ara analizi): IG medyan ~165, TikTok medyan ~283, YouTube Shorts medyan ~720.
Her video yayından 48 saat sonra değerlendirilir:
- TUTTU: IG ≥ 2× medyan (≥330) veya IG ilk 3 sn kaydırma < %45; TikTok ≥ 1,3× medyan (≥370).
- TUTMADI: IG < medyan (165) ve kaydırma > %55; TikTok < medyan (283).
Model kararı: aktif modelle çıkan **son 4 video** (en az 4 olunca):
- 3'ü TUTMADI ise → model SİLİNİR: kanca_vN.md başına "İPTAL (tarih, sonuç)" yazılır, CLAUDE.md'deki KANCA satırı yeni modelle değiştirilir.
- Yeni model: o haftanın patlayanları (docs/patlayanlar.md) + bizim en iyi 5 kancamız incelenir, eski modelden **tek** ana değişken farklı olan kanca_v(N+1).md yazılır (örn. soru → şok cümle, sayı → isim, ilk sahne → sonuç sahnesi). Kullanıcıya 2 satırla bildirilir.
- 2'si TUTTU ise model devam eder.

## Kayıt (her video bir satır)
| Tarih | Video | Platform | Model | Kanca | 48 sa izlenme | Kaydırma | Sonuç |
|---|---|---|---|---|---|---|---|
| 15 Ara | H12 Cem Sultan | TT+IG | v3 | "Cem Sultan 13 yıl neden esir kaldı?" | – | – | bekliyor |
| 15 Ara | H13 Kösem Sultan | TT+IG | v3 | "6 padişahı gören Kösem Sultan neden boğuldu?" | – | – | bekliyor |
| 14 Ara | H14 Piri Reis | TT+IG | v3 | "Piri Reis'in 500 yıllık haritası neyi gizliyor?" | – | – | bekliyor |
| 15 Ara | H15 Kanuni Zigetvar | TT+IG | v3 | "Kanuni'nin ölümü Zigetvar'da 48 gün neden gizlendi?" | – | – | bekliyor |
| 16 Ara | H16 Düzmece Mustafa | TT+IG | v3 | "Ankara'da kaybolan şehzade 13 yıl sonra nasıl döndü?" | – | – | bekliyor |
| 17 Ara | H17 Yavuz Çorlu | TT+IG | v3 | "8 yıl hüküm süren Yavuz'u Çorlu'da ne öldürdü?" | – | – | bekliyor |

Not (16 Ara 08:00 raporu): 48 saati dolan v3 video yine yok — ilk H14 Piri Reis 16 Ara 12:00Z'de dolar (TT), H15 17 Ara 12:00Z. vidIQ bakiyesi 2 kredi (3 Oca yenilenir), analitik çağrısı yapılamıyor; vidIQ gönderi listesi istatistik vermiyor. Karar: v3 devam (kural gereği ≥4 ölçülmüş video gerekir). Ölçüm kredi yenilenince ya da kullanıcı TT/IG uygulamasından sayıları iletirse.

Not (15 Ara sabah): 48 saati dolan v3 video yok (ilk H14 Piri Reis 14 Ara ~11Z, TT 280 izlenme ~17 sa). Model v3 devam; ilk ölçüm 16 Ara sabahı.

Not (13 Ara sabah): v3 ile henüz yayınlanan video yok (ilk: 14 Ara). Analitik çağrısı yapılmadı (10 kredi tasarruf); ilk ölçüm 16 Ara sabahı (H14).

## 22 Ara ölçüm (analiz 20 kr; TT ömür boyu izlenme, IG izlenme / izlenme oranı / atlama)
| Video | Model | TT | IG | Sonuç |
|---|---|---|---|---|
| Şehzade Mustafa (16 Ara) | v4 | 3.614 | 1.201 / %62 / %46 | TUTTU |
| Hasan Tahsin (17 Ara) | v4 | 1.615 | 149 / %23 / %37 | TT TUTTU, IG TUTMADI |
| Plevne (18 Ara) | v4 | 869 | 1.317 / %35 / %39 | TUTTU |
| Kınalı Kuzular (19 Ara) | v4 | 317 | 130 / %14 / %61 | TUTMADI |
| Cihangir (19–20 Ara) | v5 | 315 | 1.486 / %40 / %45 | IG TUTTU, TT orta |
| Yaralı Subay (20 Ara) | v4 | 320 | 130 / %20 / %62 | TUTMADI |
| Bayezid (21 Ara, <24 sa) | v4 | 321 | 1.006 / %37 / %52 | IG TUTTU (erken) |
Not: TT'de eski videolar 19→20 Ara aynı gün topluca sıçradı (Mustafa 626→3.612, Hasan 434→1.606, Plevne 400→865); son 4 video henüz ikinci dalga almadı. v4: son 4'ten 2'si TUTTU → model ölçülüyor, v5 tek video (Cihangir).

## 28 Ara ölçüm (IG izlenme / oran / atlama)
| Video | Model | TT | IG | Sonuç |
|---|---|---|---|---|
| İrlanda | v5 | 348 | 1.396 / %38 / %45 | IG TUTTU |
| Çeşnigir | v5 | 801 | 2.673 / %50 / %34 | TUTTU |
| Kudüs | v4 | 287 | 130 / %17 / %66 | TUTMADI |
| Lâgari | v5 | 274 | 1.349 / %43 / %37 | IG TUTTU |
| Nene Hatun | v4 | 290 | 575 / %26 / %57 | TUTMADI |
| Karınca | v5 | 276 | 28 Ara yayınlanacak | bekliyor |
| Timsah (<24 sa) | v5 | 796 | 1.943 / %43 / %34 | TUTTU (erken) |
Karar: v5 devam; en iyi kalıp "sahne cümlesi. Ama bu … değildi." v4 "Neden?" kancası yeni videolarda kullanılmaz.
