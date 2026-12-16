# KANCA v4 — "gelişmiş kanca" (16 Ara 2026, kullanıcı: "Gelişmiş kanca kullan")
Dayanak: docs/patlayanlar.md (patlayan rakip kancaları) — "Kaçabilirlerdi ama kaçmadılar" (121K), "Düşmanının bile kılıcını geri verdiği" (152K), "Bir gecede kaç kardeşinizi öldürebilirsiniz?" (197K). Ortak nokta: soru listesi değil, ÇELİŞKİ/PARADOKS + duygu.
v3'ten fark: v3 = sayı + dram + soru. v4 = ÇELİŞKİ İDDİASI + kısa merak sorusu (sayı isteğe bağlı) + 2. saniyede yeniden kanca.

## Yazım (meta.json hook_title, kalip "v4")
1. Kalıplardan biri:
   A) Çelişki: "<beklenen> ama/yerine <tersi>. Neden?" → "Diploma yerine ellerine kına yaktılar. Neden?"
   B) Paradoks: "Düşman bile ... . Neden?" → "Düşman bile kılıcını ona geri verdi. Neden?"
   C) Duygusal karşılık/borç: "<kişi/millet> <iyilik>, <karşılığı> nasıl/kim?" → "Japonlar 69 Türk'ü kurtardı, borç nasıl ödendi?"
   D) Sen-sorusu: "Sen olsan ... mıydın?" (yalnız ahlaki ikilemde)
2. En fazla 10 kelime, ≤3 sn okunuş; soru işaretiyle biter. Yılla başlamaz ("yıl + olay" yasak sürer).
3. Ünlü yer/olay/kişi adı ya da evrensel duygu (anne, baba-oğul, düşman, borç).
4. Metin: ilk hikâye cümlesi kancadaki çelişkinin bağlamını 3 sn içinde verir, 2. cümle "Ama…" ile YENİDEN KANCA atar (izleyiciyi 5. saniyede tutar). Cevap son 1/3'te; son cümle kancaya döner (döngü).
5. Görüntü: kanca, hikâyenin en duygusal/çarpıcı sahnesi üstünde (hook_scene), hareket 0,3 sn'de; kanca sesi kesilmez, hızlanmaz (v3 kuralları 7–9 aynen).

## Kontrol
`/tmp/cbenv/bin/python pipeline/kanca_kontrol.py episodes/<EP>/meta.json [video]` → kalip v4 ise ≤10 kelime + çelişki/duygu işareti (ama|bile|yerine|rağmen|hiç|sen|borç|…) uyarısı. GEÇTİ olmadan paylaşılmaz.

## Ölçüm
docs/kanca_takip.md ölçütleri aynen; v4 ilk 4 video ölçülünce karar.
