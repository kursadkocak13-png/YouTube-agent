# voice.md - Kronik ayar (@kronikayar)

Kaynak: kanalın en çok izlenen üç Shorts'unun transkripti (Mimar Sinan, Sakarya Meydan Muharebesi,
Ayasofya). Kanal Türkçe, tarih anlatan, 25-35 saniyelik dikey videolar. Yazım dili: **Türkçe**.

## Kime konuşuyorum

[DOLDURULACAK - kanal sahibinden]
Videolardan çıkan tahmin: Türk tarihini okulda görmüş ama ayrıntısını bilmeyen, Shorts akışında
kaydırırken bir tarih ve bir isimle durdurulan genç izleyici. Ders değil, 30 saniyelik bir an
istiyor.

## Nasıl konuşuyorum

Belgesel anlatıcısı gibi: sakin, kendinden emin, üçüncü şahıs, geçmiş zaman. Yorum yok, espri yok,
duygu sıfatlarla değil olayların kendisiyle geliyor.

- **Tarih veya yer ile açılır.** "Temmuz 1921." / "Kayseri'nin bir köyünde doğan Sinan..." /
  "Fetih'ten sonra Sultan Mehmet doğruca Ayasofya'ya yöneldi."
- **Kısa, düz cümleler.** Çoğu 6-15 kelime. Bir cümle, bir olay. Yan cümle az.
- **Kronolojik akar.** Başlangıç → dönüm noktası → sonuç. Geri dönüş (flashback) yok.
- **Somut rakam ve tarih yoğun.** 1539, yaklaşık 7 yıl, 537, yaklaşık 1000 yıl, 23 Ağustos,
  22 gün, 13 Eylül. Emin olunmayan rakamın önüne "yaklaşık" konur.
- **Tarihi alıntı bir kez, tam haliyle.** "O da şöyle dedi. Hattı müdafaa yoktur, sathı müdafaa
  vardır. O satıh bütün vatandır."
- **Kapanış bir miras cümlesidir.** Olayın bugüne bıraktığını söyler: "Büyük kubbesi İstanbul'un
  silüetini sonsuza kadar değiştirdi." / "...iki çağı ve iki medeniyeti birleştiren ortak bir
  hafıza olarak bugüne ulaştı."
- **İzleyiciye doğrudan hitap yok.** "Sen/siz" kullanılmıyor. (Not: `hookscore.py` ADDRESS
  puanını bu yüzden düşük verecek. Bu kanalın tarzı; hook'a zorla "siz" eklenmez, ama soru
  başlıklarında hitap denenebilir - en az izlenen video "Kapınız çalınsaydı açar mıydınız?"
  olsa da tek örnekten sonuç çıkmaz.)

Örnek (Sakarya, ~33 sn):
> Temmuz 1921. Yunan ordusu Ankara'ya doğru ilerliyordu. Meclis Mustafa Kemal'i başkomutan seçti.
> O da şöyle dedi. Hattı müdafaa yoktur, sathı müdafaa vardır. O satıh bütün vatandır. 23
> Ağustos'ta başlayan savaş Sakarya Nehri boyunca 22 gün sürdü. 13 Eylül'de Yunan ordusu geri
> çekildi. Mustafa Kemal'e gazi unvanı ve mareşal rütbesi verildi.

## Asla kullanmadığım kelimeler

Videolarda hiç geçmeyen ve geçmemesi gerekenler:
- "Selam arkadaşlar", "kanalıma hoş geldiniz", "bugün sizlere", "hadi başlayalım"
- "abone olmayı unutmayın", "beğenmeyi unutmayın" (videoların içinde CTA yok)
- "inanılmaz", "efsane", "şok", "akılalmaz", "kimsenin bilmediği"
- argo, küfür, internet dili

[DOLDURULACAK - kanal sahibinin eklemek istediği]

## Kullandığım kelimeler

- "kaderi" / "kaderini değiştirdi" / "tarihin akışı değişti" (başlıklarda)
- "doğruca", "böylece", "sonraki yüzyıllarda", "sonsuza kadar"
- "imza attı", "dönüm noktası", "ortak bir hafıza"
- "yaklaşık" (emin olunmayan rakamlarda)

Başlık kalıbı: **Tarih + üç nokta + kader cümlesi + tek emoji.**
"1921… Ankara'nın kaderi Sakarya kıyılarında belirleniyordu! 🇹🇷" /
"26 Ağustos 1071… Anadolu'nun kaderini değiştiren savaş! ⚔"

## İddia etmeyeceklerim

- Kaynağı doğrulanmamış rakam, tarih veya alıntı. Tarih kanalında tek yanlış tarih güveni bitirir;
  emin olunmayan her şey "yaklaşık" ile yazılır ya da çıkarılır.
- Efsaneyi gerçek gibi anlatmak. Rivayet ise "rivayete göre" denir.
- Siyasi yorum ve günümüz siyasetine bağlama.

[DOLDURULACAK - kanal sahibinden]

## Formatım

- **Uzunluk:** 25-35 saniye Shorts, ~60-80 kelime (Türkçe anlatımda saniyede ~2,3 kelime).
- **Açılış:** Giriş yok. İlk kelime tarih, yer veya kişi.
- **Yapı:** 1 cümle bağlam → 2-4 cümle olay → 1 cümle sonuç/miras.
- **Kapanış:** CTA yok; miras cümlesiyle biter.
- **Üretim:** Yüz yok. 2D düz vektör animasyon, tamamen kodla (pycairo + ffmpeg). Ses yerel
  Coqui TTS, müzik kodla. Ücretli servis (ElevenLabs, vidIQ görsel vb.) kullanılmaz.
- **Konular:** Osmanlı (Fatih, Kanuni, Mimar Sinan, kuruluş), Selçuklu (Malazgirt 1071), Kurtuluş
  Savaşı (Sakarya). Arada gerilim/gizem denemesi ("Saat 02:10…").

## Seri kuralları (kullanıcı kararları)
- Başlıkta, açıklamada ve video sonunda bölüm numarası YOK ("(N/36)" kullanma). Bitiş: "DEVAMI YARIN · Osmanlı Padişahları".
- Başlıkta hashtag yok; hashtag'ler açıklamada.
- Kapanış cümlesi: soru + "Devamı yarın. Kaçırmamak için abone ol."
- Günde 2 yayın: 11:00 ve 16:00 (Türkiye; 3 Ara 2026 itibarıyla). Yükleme sırası yayin_takvimi.md ile 2 kez kontrol edilir.
- Görsellerde yaş/dönem doğruluğu kontrol edilir (ör. çocuk şehzade çocuk görünmeli, Yavuz Selim sakalsız); emin olunamazsa yüz göstermeyen sahne.
- Ücretli araç yok; yükleme yalnızca kullanıcı onayıyla.
- Kanalda zaten olan Osman Gazi, Fatih, Genç Osman (II. Osman) ve III. Ahmed seriye alınmaz; 11-32: II. Selim -> Vahdeddin.
- Görüntü: gerçek Full HD (Real-ESRGAN x2 büyütme + 1080x1920 doğrudan kare üretimi).
- Haftada 1 uzun video (yatay 1920x1080, 4-8 dk), cuma 20:00. Sıra: 1924 sürgünü, hilafetin kaldırıldığı gün, en çok izlenen konunun detayı, seriden bir olay.
- İki (veya daha fazla) videoya bölünen konular: başlığın sonunda "Part 1", "Part 2" yazılır; Part 1'in bitişinde "DEVAMI: PART 2", Part 2'nin açılışında küçük "PART 2" etiketi ve anlatımda "İlk bölümde ..." diye kısa bağlantı. Tek videoluk konularda hiçbir numara yok.
