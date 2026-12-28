# Yedek ve geri kurma (27 Ara; kullanıcı: "Bir çözüm bul tekrar aynı şeylerin yaşanmaması için")
Bulut bilgisayar her an yenilenebilir; o zaman yalnız GitHub ve vidIQ kitaplığı kalır.
**Geri kurma (≈5 dk):** 1) `bash pipeline/yedek/kur.sh` 2) yedekler.json'daki her `uploadId` için `vidiq_video_upload {uploadId}` (0 kredi) → `videoUrl` → curl ile indir 3) `python3 pipeline/yedek/paketle.py --ac ses_yedek.mp4` (sesler eski yerine açılır; `refB.wav.txt` = docs/refB_metin.txt).
**Kural (her üretimde):**
- Kod, metin, plan.json: yazılır yazılmaz commit + push.
- Biten her sahne videosu (v_sN.mp4), bitmiş seslendirme ve final video: hemen vidIQ kitaplığına (0 kredi) yüklenir, uploadId yedekler.json'a yazılır. Ses dosyaları GitHub'a konmaz.
- Yayındaki kendi videolarımız da geri iner: `vidiq_video_upload {url: YouTube/TikTok bağlantısı}` (0 kredi).
- Yükleme: araçtan adres al, `bash pipeline/yukle.sh <dosya> <bayt> "$(printf '%b' "$RAW")"`, sonra uploadId ile "ready" doğrula. Bu yedekler YAYINLANMAZ.

## Eski videolardan kare / hikâye görseli (28 Ara'da denendi)
`pipeline/blender/{karinca,gizli_sayi,kaftan,elmas}` sahneleri `takvim` kitinin üstüne kopyalanınca çalışır: `cp takvim/*.py takvim/pvs.sh <dizin>/; cp <kit>/* <dizin>/; echo {} > <dizin>/yazi.json`; tam kare: `PAR=1 SC=1 SPP=12 bash pvs.sh "s1:3:1.5"` (~20 sn). TikTok'tan geri alınan kopya 576x1024'tür, kullanılmaz (HD kuralı). gizli_sayi'nin yazılı sahneleri ayrıca font/ (Nastaliq, Amiri) + `yazi.py` ister.
Metin planı örneği: `pipeline/blender/hikaye_plan_ornek.py`. vidIQ'ya yüklenen her finalin TAM uploadId'si yedekler.json'a yazılır (kısa numara ile geri indirilemez).
