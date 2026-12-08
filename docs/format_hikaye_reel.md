# Format: Hikâye Reel (TikTok + Instagram Reels; şimdilik YouTube yok)
Referans: @teg_tarih "İngiliz Kemal" (2:43). Tek kişinin hayatı, kronolojik, merak hiç düşmeyen kısa belgesel.

## Format kuralları
- Süre 75–120 sn. Metin 170–260 kelime (anlatıcı ~2–2,3 kelime/sn). Sahne sayısı 18–28 (her sahne = metin.txt'de bir satır, ~4–6 sn).
- Cümle ritmi: kısa, tek fikirli (8–15 kelime). Her 5 sn bir dönüm noktası: kaçış, sahte kimlik, yakalanma, ihanet, yeniden kaçış. Tarih ders anlatımı yok, olay akışı var.
- Açılış formülü: ilk satır 3 zıt unsuru birleştirir ("Bir Türk, Amerikalı gazeteci kılığında Yunan başkomutanıyla röportaj yaptı."). Kendi satırında, tek cümle. Ekranda büyük başlık = meta.json title.
- Her sahnede üstte yer • yıl etiketi (meta.json scenes[].tag, ör. "İZMİR • 1921"); kesin yıl bilinmiyorsa onyıl ("1730'LAR"). Haritada noktalı rota; uygun yerde "anı" / "belge" kaynak etiketi.
- Dürüstlük: kahramanlığın yanında kusurlar da söylenir (kavgacı, kumarbaz, abartıcı). Kaynağı tek kişinin kendi anlatımı olan olaylar "anlatılır / yazar" ile verilir. Emin olunmayan tarih/iddia yazılmaz.
- Bitiş: sondan bir önceki satır pop kültür/ünlü bağlantısı; son satır iki seçenekli soru + "Sıradaki: <konu>. Kaçırmamak için takip et.|0.6". Saat/gün yok ("yarın" yazma).
- Ses: sakin kalın erkek anlatıcı, gerilimli alt müzik (mevcut Hicaz müzik), küçük efektler (sayfa çevirme, kilit, mühür).
- Yıllar metinde yazıyla ("bin yedi yüz otuz").

## Kanal kuralları (CLAUDE.md)
- Başlıkta/açıklamada/metinde bölüm numarası yok. Telifli müzik yok; Hicaz kalır. Ücretli araç yok.
- Dönem ve yaşa uygun görsel; emin değilsen arkadan. 1900 sonrası askerler uzak siluet; 1900 sonrası gemi kadrajda yok.
- Kanalda olan konular yapılmaz: Osman Gazi, Fatih, Genç Osman, III. Ahmed. İngiliz Kemal de yapılmaz (rakip yaptı).
- Klasör: episodes/H<NN>_<ad>/ → metin.txt (satır = sahne), meta.json (title, mood, scenes[title,sub,move,tag], end), prompts.json.

## Görsel stil (yerel SDXL)
Her sahne istemine ortak ek: `flat 2D vector illustration, clean shapes, muted warm palette, subtle paper texture, no text`
- Kişiler sade, yüzsüz/arkadan/uzaktan. Yakın plan nesne (mühür, mektup, anahtar, harita, kitap) ve sade arka plan tercih edilir.
- İstemde kaçınılacak kelimeler: palace, town, harbor, dome, window, ship, boat, lamp, flag. İstenmeyeni tarif etme; yalnız dönem nesnesini yaz.
- Modern nesne yok. Kıyafet dönemine uygun (örn. 1730 Osmanlı: sarık, kaftan; 1860 derviş: yamalı hırka, keçe külah).

## Pilot konular
1. H01_bonneval: Fransız kont Bonneval, Humbaracı Ahmed Paşa. Zıt unsur: Fransız/Avusturyalı/Osmanlı paşası; kaçış, ihanet, yeni kimlik; Casanova bağı.
2. H02_vambery: Macar Vámbéry, derviş kılığında Semerkant. Sahte kimlik + tehlike; Dracula/Van Helsing bağı; "abartılı olabilir" dürüstlüğü.
3. H03_georgius: Esir Georgius, yirmi yıl sonra kaçıp Roma'da kitap yazdı. Esaret + kaçış denemeleri; Luther'in önsözlü baskısı.
Gerekçe: üçü de tek kişi, belgeli (kendi kitabı/anıları), az bilinen, her biri kimlik veya mekân değiştiriyor; kaynak sınırları metinde "anlatılır" ile açık.

## 8 Ara kararı (kullanıcı)
- H05–H08 animasyonlu (vidIQ klip) bitirilir; sonraki videolar eski çizimli tarzda.
- Her videonun başına: kanca başlığı (2,5 sn, meta.json hook_title) + KRONİK AYAR introsu (2 sn) — pipeline/hook_intro.py. Her yerde (TikTok, IG, ileride YouTube).
- Öncelik TikTok + Instagram. YouTube kuyruğundaki hazır videolar bitene kadar yeni YouTube planlaması yok.
