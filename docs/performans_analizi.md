# Performans analizi — 12 Ara 2026 (başlangıçtan bugüne, @kronikayar)

Kaynak: vidIQ user_videos (YouTube), tiktok_my_post_analytics, instagram_my_post_analytics, social_post_list (ücretsiz). Harcanan kredi: 15 (3 çağrı x 5; bakiye 122 -> 107). Rakamlar ömür boyu toplam; YouTube/TikTok izlenme süresi veya tutma vermiyor (TikTok API vermiyor, YouTube için analytics çağrısı yapılmadı, bütçe). Eski tutma verisi için docs/tutma_raporu.md ve docs/youtube_rapor.md.

## 1) Sayım ve toplam izlenme
| Platform | Yayınlanan video | Toplam izlenme | Medyan | En yüksek | Not |
|---|---|---|---|---|---|
| YouTube | 41 (39 Shorts + 2 uzun) | 34.082 (808 beğeni) | ~720 | 1.702 | uzun video 2 adet: 70 ve 10 izlenme |
| TikTok | 40 | ~12.250 | ~283 | 519 | hiçbiri 520'yi geçmedi |
| Instagram | 31 Reel (+1 carousel) | ~17.400 | ~165 | 1.690 | iki küme: 866–1.690 ve 15–200 |
| Toplam | 112 | ~63.700 | | | |
- vidIQ social_post_list yalnızca vidIQ üzerinden gönderilen 5 Ara sonrası yayınları gösterir (TikTok 23, IG 23 satır, hepsi completed, 0 failed). Toplam sayılar analytics çağrılarından (source_exhausted).
- 12 Ara Hezarfen IG Reel'i henüz analytics'te yok; TikTok'ta 8 Ara 13:00Z "Karlofça" postu postUrl'siz görünüyor (listede yok, sayıya katılmadı). Vámbéry ve Paris iki kez paylaşılmış, TikTok'ta ikincileri listede.

## 2) En iyi / en kötü 5
### YouTube (izlenme · beğeni · süre)
| | Video | İzlenme | Beğeni | Süre |
|---|---|---|---|---|
| En iyi | Mimar Sinan "Bir köyden doğdu..." | 1.702 | 32 | 27 sn |
| | Sakarya "Ankara'nın kaderi pamuk ipliğine bağlıydı" | 1.603 | 44 | 33 sn |
| | Ayasofya "Dünyanın En Büyük Kilisesi Nasıl Cami Oldu?" | 1.410 | 55 | 30 sn |
| | 1453 "29 Mayıs 1453..." | 1.393 | 41 | 32 sn |
| | Alamut "Dünyanın En Güvenli Kalesi Neden Düştü?" | 1.351 | 28 | 26 sn |
| En kötü | Uzun: Saltanattan Hilafete (11 Ara, 1 gün) | 10 | 0 | 4:09 |
| | Uzun: Hanedan Neden Sürgün Edildi? | 70 | 1 | 4:32 |
| | "Taht Oyunları: I. Mustafa ve Genç Osman" (#shorts) | 87 | 0 | 36 sn |
| | Bu paketi açmalı mısın? (niş dışı) | 188 | 3 | 46 sn |
| | Şişli Etfal (11 Ara 20:00Z, <1 gün) | 192 | 4 | 32 sn |
Not: Şişli ve Çeşme (333) çok yeni, hâlâ büyüyor. Kalıcı en kötü Shorts: I. Mustafa 87, paket 188, Çeşme 333, satranç 357, Avcı Mehmed 372.

### TikTok (izlenme · beğeni · yorum)
| | Video / kanca | İzlenme | Beğeni | Yorum |
|---|---|---|---|---|
| En iyi | Ayasofya "1453'te İstanbul fethedildiğinde..." | 519 | 31 | 0 |
| | III. Murad "Osmanlı doğuda en geniş sınıra kiminle ulaştı?" | 508 | 13 | 1 |
| | Osman Ağa "12 yıl esir kalan Osmanlı askeri nasıl kaçtı?" (H09) | 478 | 19 | 1 |
| | Kanuni "46 yıl tahtta kalan padişah kimdi?" | 421 | 28 | 3 |
| | Sakarya | 404 | 11 | 0 |
| En kötü | Nizamülmülk "Bir hançer, koca bir imparatorluğu nasıl sarstı?" | 91 | 2 | 0 |
| | Patrona 48 sn | 212 | 6 | 0 |
| | "Daha fazlası için takip eder misiniz!" (50 sn) | 219 | 0 | 0 |
| | Hanedan sürgün / Şişli Etfal (H11) | 228 / 235 | 11 / 5 | 0 / 1 |
| | Çeşme "1770'te Çeşme'de donanma yandı" | 234 | 9 | 0 |
Paylaşım toplamı 3 (2 + 1). TikTok bandı çok dar: 211–519.

### Instagram (izlenme · ort. izleme · skip)
| | Reel | İzlenme | Ort. izleme | İzlenen % | Skip % |
|---|---|---|---|---|---|
| En iyi | Osman Ağa (H09, 37 sn) | 1.690 | 14,2 sn | %38 | %36,7 |
| | Sultan İbrahim "Hanedanda tek erkek kalmıştı" (29 sn) | 1.435 | 11,6 sn | %40 | %48,7 |
| | Kanuni (35 sn) | 1.422 | 12,4 sn | %35 | %36,5 |
| | Vámbéry derviş (45 sn, animasyon) | 1.375 | 13,1 sn | %29 | %46,6 |
| | Alamut Part 1 (29 sn) | 1.342 | 9,0 sn | %31 | %53,2 |
| En kötü | Alamut Part 2 (24 saat sonra, ayrı) | 15 | 10,9 sn | %43 | %37,5 |
| | En düşük gerçek Reel'ler: Ahmed2 130, Şişli 130, I. Murad 138, Söğüt 139, Çelebi 139, Avcı Mehmed 147 | 130–147 | 8–10 sn | %26–37 | %45–61 |
| | Patrona 48 sn (özel durum) | 136 | 4,9 sn | %10 | %78,7 |
Not: IG'de ort. izleme süresi 8–17 sn bandında, video 24 sn de olsa 45 sn de olsa; süre uzadıkça yüzde düşüyor. Yahudiler 1492 (32 sn) %85 izlenen, 27,3 sn ile tutmada en iyi, 1.222 izlenme.

## 3) Format karşılaştırması (uyarı: render sürümü kayda geçmedi, dosya/tarih/commit ve tutma raporundan çıkarıldı; her grupta n küçük)
| Format | Grup | n | IG izlenme (ort./medyan) | TikTok izlenme (ort.) | Yorum |
|---|---|---|---|---|---|
| Eski v1 (intro kartı + outro kartı, soru/uzun caption) | Padişah 1–12 + Kasım serisi, 5–7 Ara | IG 11, TT ~20 | 667 / 197 (5 Reel >1.190, 6 Reel 124–197) | ~300 | iki küme, IG'de bir kısmı dışarı itildi |
| Animasyon (H01–H04, vidIQ klipli KARMA) | Bonneval, Vámbéry, Georgius, Paris | IG 4, TT 4 | 935 / 1.100 | 271 | IG'de 3/4 video 866–1.375, TikTok'ta eski tarzla aynı |
| v2 kanca (kanca soruyla başlar, intro kartı yok, outro bandı) | Osman Ağa H09 (en yakın), Şişli H11, Hezarfen H10 | IG 2 (+Hezarfen veri yok) | 1.690 ve 130 | 478 ve 235 | n çok az; karar vermek için erken |
Sonuç: IG'de animasyon 4 videonun 3'ünde 5–8 kat izlenme aldı ama izlenen % değişmedi (%29–38); TikTok'ta fark yok. v2 için henüz kanıt yok; Hezarfen ve sonraki 6–8 v2 video gelmeden hüküm verme.

## 4) Kanca cümleleri x performans (TikTok caption ilk satırı / video kancası)
| Kanca tipi | Örnek | TikTok ort. | IG ort. | Gözlem |
|---|---|---|---|---|
| Soru + "Cevap" (5–7 Ara) | "46 yıl tahtta kalan padişah kimdi?", "Kıbrıs'ı hangi padişah aldı?" | 366 (n=7) | v1 tarzı: Kanuni 1.422, Murad2 1.311, Murad4 1.197 | en iyi TikTok grubu; yaşı da büyük (yaş karışık etken) |
| Kısa şok cümle / olay cümlesi (8–12 Ara, "📍 yıl") | "Savaş içinde 4 yıl tahtta kaldı", "Altı yaşında padişah oldu" | 283 (n=8) | 130–165, tek istisna İbrahim 1.435 | düşük; şok cümle tek başına yetmiyor |
| Merak boşluğu + isim saklı + 😳 | "Avrupa'dan kaçan Fransız kont... Osmanlı paşası oldu 😳" | 258–291 (n=4) | 164–1.375 | TikTok'ta orta; IG'de 3/4 yüksek (animasyon etkisi karışık) |
| Sayı + kaçış/esaret/ölüm tehlikesi | "12 yıl esir kalan Osmanlı askeri nasıl kaçtı?", "Yakalansa idam edilecekti..." | 478 / 283 | 1.690 / 1.375 | aynı anda en iyi IG ve 3. TikTok |
| Yıl ile başlayan sade olay | "1783'te Kırım Rusya'ya katıldı", "1770'te Çeşme'de donanma yandı" | 234–259 | 130 | en zayıf kanca |
| Ünlü yer/olay + merak | "1453'te İstanbul..." (Ayasofya), Sakarya, Mimar Sinan | 395–519 | 162–168 (Kasım) | konu ünlü olduğunda başlık kalıbından bağımsız en iyi |

### Kanca için ne öğrendik (5)
1. Konu kancadan büyük: TikTok'ta en iyi 5'in 3'ü ünlü yer/olay/isim (Ayasofya, III. Murad doğu sınırı, Kanuni, Sakarya); bilinmeyen padişah + "yıl" cümlesi 234–274'te kaldı.
2. Sayı + hayatta kalma/esaret/kaçış ("12 yıl esir... nasıl kaçtı?", "idam edilecekti") hem TikTok hem IG'de zirvede; Osman Ağa 3 platformun en iyi yeni videosu (IG 1.690, skip %36,7).
3. Soru kancası ("... kimdi?", "...kiminle ulaştı?") TikTok'ta şok cümleden iyi (366 vs 283); şok cümle ("19 kardeşi öldürüldü", "Altı yaşında padişah oldu") IG'de dört tanesi 130–165'te kaldı. İstisna İbrahim 1.435, aynı şablon farklı sonuç: IG dağıtımında şans payı büyük.
4. İsmi açık yazan, "bilmeyen etiketle" kapanışlı eski quiz başlığı artık işe yaramıyor gibi; yeni kalıp "📍 yer • yıl" caption TikTok'ta 235–382 arası, düşüşte (yaş etkisi var, 1 günlük).
5. IG'de skip düşükse (%36–37: Osman Ağa, Kanuni) izlenme 1.400+; skip %55 ve üstü olan 7 Reel'in 6'sı 130–200 izlenmede (istisna Alamut P1 1.342). Skip her zaman izlenmeyi açıklamıyor (Bonneval %39 skip, 164 izlenme) ama yüksek skip neredeyse hep düşük erişim demek.

## 5) Öneriler (5) — uygulamayı yönetici kararına bırak
1. Kanca kalıbı: [sayı] + [tehlike/kaçış/esaret] + soru ("12 yıl esir kaldı, nasıl kaçtı?"). Her 3 videodan 2'si bu kalıbı taşıyan hayatta kalma/dram hikâyesi olsun; sade "yıl + olay" kancasını bırak.
2. Konu seçimi: ünlü yer/olay önce (Mohaç, Preveze, Topkapı, Viyana, Çanakkale kuyruğu zaten var; bunları kuyruğun öne çekmek öneri). Az bilinen padişah ancak dram açısı varsa (II. Mustafa Karlofça gibi) ve kancası sayılı ise.
3. IG'de ilk 3 sn skip'ini ölç: skip <%40 hedefi; kanca 1 sn'de hareket + ses vuruşu, soru yazısı ekranda (v2 zaten bunu yapıyor). Hezarfen + sonraki 6–8 v2 videosunu IG skip ve ort. izleme ile v1/animasyonla kıyasla; karar 17–19 Ara.
4. TikTok'u düşük yatırımlı tut: 40 videoda hiçbir izlenme 520'yi geçmedi, format/saat/kanca farkı bu bantta ölçülemiyor. Animasyon TikTok'ta etkisiz (271 vs ~300), IG'de fayda var: animasyon kredisini (750 sınırı) yalnızca IG'de iyi giden konulara harca.
5. YouTube için uzun video öncelikli: 2 uzun video 70 ve 10 izlenme; Shorts'tan uzun videoya köprü yok. Shorts'a "ilgili video" olarak haftanın uzun videosunu bağla, sabit yorum "Cuma 20:00", uzun başlığı arama sorgusu olarak kur. Ayrıca YPP için 500 abone ara hedefi; Shorts izlenmesi yalnızca ~34 bin, 10M eşiği yok sayılabilir.

## Sınırlar
- İzlenme süresi/tutma sadece IG'de var; YouTube analytics (tutma, abone) bu raporda çağrılmadı (5 kredi, bütçe). TikTok yok.
- Videoların render sürümü (v1/v2/animasyon) metaya yazılmıyor; sınıflama tarih+commit+dosya adına dayanıyor. Öneri: meta.json'a "kalip" alanı ekle.
- Yaş karışıklığı: son 2 günün videoları henüz olgunlaşmadı.

- 15 Ara sabah: TikTok son 7 gün 14 video, en çok izlenen 10'unun toplamı 2.750 (en yüksek: Osman Ağa 489; medyan ~280); H14 Piri Reis (v3) 280 izlenme (~17 sa, 48 sa dolmadı). IG ve takipçi çağrılmadı (kredi 37, <40 koruma).
- 16 Ara: ölçüm yapılamadı — vidIQ bakiyesi 2 kredi (3 Oca yenilenir); TT/IG analitik çağrıları (10 kr) atlandı.

## 17 Ara akşam analizi (15 kredi; kullanıcı analize izin verdi)
- TikTok medyan ~290 izlenme. Patlayanlar: Karlofça 5.996 (13 Ara 21:30, 42 sn, "nerede kaybetti?"), Piri Reis 1.711 (14 Ara 15:01), Cem Sultan 672, Gülhane 579. Şehzade Mustafa 380 / 32 beğeni (%8,4 beğeni oranı, en yüksek).
- IG: Reel'ler ya ~1.200–1.700 (algoritma itti) ya ~130–170 (itmedi). Rekor: III. Osman demir çivi 3.434 (6 paylaşım). İzlenme oranı: Şehzade Mustafa %62 (duygusal seri, en iyi), Osman Ağa %38, Kösem %40; Piri Reis %15 (atlama %74, kanca IG'de tutmadı).
- Hasan Tahsin (ilk saatler): IG 142 izlenme / %24 / atlama %35,9 (atlama en düşük → kanca çekiyor, gövde tutmuyor); TT 55 (1 saat). 48 sa sonra kesin.
- IG takipçi 23→30 (12–17 Ara). TT takipçi verisi API onayı bekliyor.
- Sonuç: duygusal tek-karakter dram (Şehzade Mustafa) tutmada açık ara önde; kayıp/toprak/"nerede" soruları TT'de patlıyor; 21:30–21:40 TT en iyi saat.

## 21 Ara haftalık toplantı (kredisiz)
- Büyüme: 17 Ara analizinden sonra yeni ölçüm yok (kullanıcıdan TT/IG ekran görüntüsü bekleniyor). En güçlü sinyal: duygusal tek-karakter dram (Şehzade Mustafa %62 izlenme oranı), TT'de "nerede/kayıp" soruları.
- Öneriler: 1) v5 + kâtip kapanışını (115 İrlanda, 22 Ara) eski v5 ile 48 sa sonra kıyasla; 2) duygusal seri sürsün (Cihangir, Bayezid, Nene Hatun); 3) TT kullanıcı adı değişimi 22 Ara sonrası.
- Maliyet: bakiye 531 (3 Oca yenilenir). 20 Ara 13:00–13:48Z başka bir MCP istemcisi ~145 kredi harcadı (video üretim/compose/edit) — bu oturum değil; kullanıcıya soruldu.
- YouTube stok: Shorts 8 Oca'ya kadar zamanlı (~18 gün), uzun L6 8 Oca; L7 15 Oca "hazırlanıyor". 9 Oca'dan itibaren günde 1 yeni kalıp (onaylı plan bekliyor).

## 22 Ara kapsamlı analiz (20 kredi)
- IG ikiye bölünmüş: saray/şehzade dramı ~1.000–1.500 (Cihangir 1.486, Karlofça 1.406, Plevne 1.317, Kösem 1.310, Zigetvar 1.240, Mustafa 1.201, Bayezid 1.006), Çanakkale/Milli Mücadele ~130–150 (Kınalı, Yaralı Subay, Hasan Tahsin). IG takipçi 28→33 (16–21 Ara).
- TT: savaş/kahramanlık TT'de iyi (Hasan Tahsin 1.615, Sarıkamış 1.081), şehzade dramı da (Mustafa 3.614). İkinci dalga 2–3 gün sonra geliyor.
- YouTube: abone 43→63, izlenme 27,7 bin→44,5 bin (8–22 Ara, ~1,26 bin/gün); stok 8 Oca'ya kadar.
- TT/IG stok: 22 İrlanda, 23 Kudüs; 24 Ara'dan itibaren boş (112 Nene Hatun hazır, izin bekliyor).
- Kredi: 20 Ara 12:54–13:48Z başka MCP istemcisi 145 kr (ses ayırma 15, video üretimi 84, birleştirme 36, kırpma ~10) — bu oturum değil.

## 28 Ara haftalık ölçüm (25 kredi; kaynak: vidIQ analiz, 28 Ara 07:17Z)
**Instagram (22–28 Ara):** 9.403 izlenme, 7.452 erişim, takipçi 34→37. Paylaşma 1, yorum 0, kaydetme 8 → asıl sorun erişim değil, takip/paylaşmaya dönmemesi.
| Reel | Stil | İzlenme | İzlenme oranı | Atlama |
|---|---|---|---|---|
| Çeşnigir (22 sn) | gravür | 2.673 | %50 | %34 |
| Timsah (35 sn, 13 saatlik) | 3D | 1.943 | %43 | %34 |
| İrlanda (36 sn) | çizim | 1.396 | %38 | %45 |
| Lâgari (40 sn) | 3D | 1.349 | %43 | %37 |
| Timur'un Fili (59 sn) | çizgi film | 1.342 | %38 (22 sn, en uzun) | %24 (en düşük) |
| Nene Hatun (32 sn) | çizim | 575 | %26 | %57 |
| Kudüs (33 sn) | çizim | 130 | %17 | %66 |
**TikTok:** Çeşnigir 801, Timsah 796 (15 saatte) öne çıktı; kalan 250–350. Çizgi film 252 (TT'de tutmadı).
**YouTube:** 14–20 Ara 7.055 izlenme (günde ~1.008), 21–25 Ara 5.353 (günde ~1.071); 26–27 Ara verisi henüz yok. Abone 14–25 Ara: +16 / −2. En iyiler: Evliya Çelebi 1.177 (3 abone), Piri Reis 1.125, Pargalı 1.055 (2 günde, 2 abone), Kapalıçarşı 1.050. Uzun videolar zayıf: L3 96, L4 16 (ilk gün).
**Haftalık karar**
1. Sürdür: "sahne cümlesi + Ama bu … değildi" kancası (Çeşnigir, Timsah, Lâgari: atlama %34–37). Stil de değiştiği için kesin sebep değil, güçlü işaret.
2. Bırak: tek başına "… Neden?" kancası (atlama %53–66, Plevne %39 ve Hasan Tahsin %37 hariç); IG'de Çanakkale/Kudüs cephe konuları.
3. Dene (tek değişken): 20–24 sn'ye inmiş 3D video. Çeşnigir 22 sn ile en çok izlenen ve en yüksek oran.
4. Ölçüt: 100 izlenmede paylaşma + kaydetme (şu an ~0,1).
Maliyet: hafta içinde bu oturumun harcaması yalnız analiz; 27 Ara'daki 122 kredi kullanıcının kendi işi.

## 30 Ara — "Patlayan videolar neden patladı?" (3 platform, 50 kredi; vidIQ sahip verisi, 30 Ara 13:40Z)
**TikTok** (67 video; en çok izlenen 50'de medyan 362): Yavuz'un kaftanı 16.436 (22 saat, 349 beğeni, 19 kaydetme, 1 paylaşma), Karlofça 6.003, Kanuni gizli sayı 4.763 (2 gün), Şehzade Mustafa 3.635 (201 beğeni, 10 paylaşma), Piri Reis 1.725, Hasan Tahsin 1.666, Sarıkamış 1.116, Timsah 1.070.
- İki tür: (a) gecikmeli dalga: Karlofça + Piri Reis 15→16 Ara, Mustafa + Hasan Tahsin + Sarıkamış 19→20 Ara aynı gün sıçradı, sonra durdu (platform dalgası, tek başına videoya bağlanamaz); (b) ilk günde büyüyen: Timsah, Kanuni, Yavuz (son 4 günün 3D'leri).
- Yavuz: ünlü padişah + beklenmedik davranış; açıklama sonucu saklıyor ("Herkes ceza bekliyordu ama…"); yorumlar "ilme saygı" değerinde. Aynı formatlı Karınca 278, Lâgari 276 → 3D tek başına yetmiyor.
- Saat ve "Neden?" kancası medyanda fark göstermiyor.
**Instagram** (50 Reel, medyan 302; 23'ü ≥800): demir çivi 3.434 (6 paylaşma = aylık 11'in yarısından çoğu), Çeşnigir 2.679, Timsah 2.034, Osman Ağa 1.692. Atlama <%40: 9'un 7'si ≥800; %60+: 14'ün 2'si. 16:00–20:00: medyan 1.310 (n15), 20:00 sonrası 320 (n17) → konu karışık, deneme gerekir. Takipçi 38; 39.215 izlenme, 11 paylaşma, 2 yorum.
**YouTube** (74 Short, medyan 812, en yüksek 1.716 = gerçek patlama yok): Timur'un Fili çizgi filmi 4 günde 1.716, kalan izleyici %63 (medyan %44). 5 Ara sonrası: 1914–22 cephe konuları medyan 147 (n12), diğerleri 916 (n39). Abone getiren: Yıldırım–Timur 5, 1492 Yahudiler 5, Ayasofya 4. Trafiğin ~%94'ü Shorts akışı. Uzun videolar 32–128.
**Karar:** 1) yeni videolar: ünlü padişah + beklenmedik insani davranış, 2) açıklama sonucu saklar, 3) YT/IG'de 1914–22 cephe konusu yok (TT'de olabilir), 4) IG'de 19:00 denemesi, 5) çizgi film YT'de tekrar denenir.
