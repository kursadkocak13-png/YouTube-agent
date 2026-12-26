# 122 Çamurlu kaftan sahneleri
- `shots.py` (s0–s8), `at.py` (at, çamur sıçraması, kaftan kumaşı), `hazirla.py` (TTS satırlarından plan.json, b.json, hm.wav).
- Ortak dosyalar (kshots.py, lib3.py, rend.py, enc.sh, mon.sh) önceki bölümlerin (timsah/gizli) kitinden gelir.
- UYARI: uzun tek süreçte çizim ~65–85 kareden sonra kaftan kumaşını siyah çizdi (s5 68–98, s6 87–100). Taze süreçte doğru çıkıyor.
  Her sahne bitince kareleri gözle tara; bozuk aralığı `rendfix.py <sahne> <ilk> <son>` ile en çok 12 karelik parçalar hâlinde yeniden çiz.
- Ses: `pipeline/gercek_ses.py` + `episodes/122_camurlu_kaftan/efekt.json`.
