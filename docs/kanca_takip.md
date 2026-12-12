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
| H12 Cem Sultan (v3) | 15 Ara | "Cem Sultan 13 yıl neden esir kaldı?" | 17 Ara ölçülecek |
| H13 Kösem Sultan (v3) | 15 Ara | "6 padişahı gören Kösem Sultan neden boğuldu?" | 17 Ara ölçülecek |
