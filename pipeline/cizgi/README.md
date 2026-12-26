# 2B çizgi film motoru
- `cizgi.py`: kontur + düz renk + tek gölge çizim araçları; insan (Hoca, Timur, 5 köylü), fil, eşek, toz. Tamamı kodla özgün çizim, ücretsiz.
- `sahne.py`: arka planlar (köy, otağ, çadır, taht) ve ilk denemenin sahneleri.
- `film121.py`: anlatıcısız film. `PL` listesi = planlar (sayı: sessiz oyun, ad: konuşma, `@`: yalnız uzun sürüm, demet: (kısa, uzun) süre).
  - `film121.py <iş> kisa|uzun plan` süreler · `kare <plan> <sn> <png>` tek kare (eksi sn = sondan) · `render <plan…>` · `efekt <efekt.json> <metin.txt>`
- Sıra: `diyalog.txt` → `ses.py` + `ek.py` (karakter sesleri, kahkaha/imdat) → `render` (4 süreç) → ffmpeg concat → `pipeline/gercek_ses.py` → kanca + ses kontrolü.
- Ağız hareketi satırın ses şiddeti + tınısından gelir. Kontur titremesi 8 poz/sn.
- Yatay (YouTube uzun): `film121.py <iş> yatay …`; `YK` tablosu plan başına (yakınlık, dikey kayma), `GEN` arka planları iki yana uzatır.
