# KANCA v3 (12 Ara 2026, kullanıcı isteği; dayanak: docs/performans_analizi.md)

Amaç: ilk 3 sn'de kaydırmayı (IG skip) %40'ın altına indirmek, erişimi artırmak.

## Yazım kuralları (meta.json → hook_title)
1. FORMÜL: **somut sayı + dram (esaret/kaçış/idam/sürgün/ihanet/yangın) + soru**.
   Örn. "12 yıl esir kaldı, nasıl kaçtı?" · "19 kardeşi bir gecede öldürüldü, neden?"
2. Ünlü yer/olay/kişi adı kancada geçsin (Ayasofya, Galata, Topkapı, Mohaç, Mimar Sinan…).
   Az bilinen padişah ancak dram açısıyla: isim değil olay öne.
3. YASAK: "Yıl + olay" düz cümle ("1783'te Kırım Rusya'ya katıldı" — en zayıf kalıp, 234–259 izlenme).
   Yıl kancaya girmez; yıl ekrandaki 📍 etiketinde kalır.
4. En fazla 8 kelime, sesli okunuşu ≤ 2,8 sn. Soru işaretiyle biter.
5. Kanca, hikâyenin cevabını vermez; cevap son 1/3'te gelir, son cümle kancaya döner (döngü).
6. TikTok/IG açıklamasının ilk satırı = kanca sorusuyla aynı fikir (birebir aynı olmak zorunda değil).

## Görüntü ve ses
7. Kanca görseli hikâyenin EN ÇARPICI sahnesi (ilk sahne değil): hareket ilk 0,3 sn'de başlar.
8. Kanca yazısı 0,5 sn içinde tamamı ekranda; ses vuruşu 0. sn'de.
9. Kanca sesi asla kesilmez: kanca süresi = ses + 0,65 sn (pipeline/hook_intro.py otomatik).
   Hikâye kancadan sonra en az 0,4 sn boşlukla başlar. Toplam ≤ 37 sn; sığmazsa yalnızca hikâye kısmı en fazla 1,1x hızlanır, kanca hiç hızlanmaz.

## Zorunlu kontrol (yayından önce, kontrolcu)
`python3 pipeline/kanca_kontrol.py episodes/<EP>/meta.json [video.mp4]`
- Metin kuralları (1–4) + videoda: kanca cümlesi tam duyuluyor mu, kanca ile hikâye arası boşluk ≥ 0,4 sn mi, son kelime kesik mi, süre/çözünürlük.
- HATA varsa video paylaşılmaz. Kullanıcı (12 Ara): "Detaylı kontrol etmeden çıktı verme."

## Ölçüm
meta.json'a `"kalip": "v3"` yaz. 17–19 Ara: v3 videolarının IG skip ve ort. izleme süresini v1/v2 ile kıyasla (gelir).
