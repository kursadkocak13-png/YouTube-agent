# 124 Kayıp 13 gün (31 Aralık / yılbaşı özel) sahneleri
- `yaprak_png.py` (takvim yaprakları: büyük rakam + Osmanlıca ay; Avrupa yaprağı Fransızca), `tk.py` (Takvim, uçan yaprak, fesli memur `bey`, gecelikli kâtip, oda, pencere, kar, hediye), `shots.py` (s0–s8).
- Ortak dosyalar (kshots, gshots, gem, croc, env, actor, lib3, all2.sh, rendfix.py, hazirla.py) `../elmas` ve önceki kitlerden.
- Bilgi: 15 Şubat 1332 = 28 Şubat 1917; ertesi gün iki takvimde de 1 Mart. 1333 on ay sürdü, 1334 1 Ocak 1918'de başladı.

## Kapsayıcı silinirse sıfırdan kurulum (27 Ara'da denendi)
Bu klasör artık TEK BAŞINA yeterli (bütün ortak dosyalar burada).
1. `uv venv /tmp/bpyenv --python 3.13` + `VIRTUAL_ENV=/tmp/bpyenv uv pip install bpy numpy pillow soundfile`
2. `uv venv /tmp/cbenv --python 3.12` + `faster-whisper soundfile numpy scipy librosa pillow`; OmniVoice: docs/araclar.md (+ `faster-whisper`).
3. Klasörü çalışma dizinine kopyala, `echo {} > yazi.json; mkdir tex; python3 yaprak_png.py`, önizleme `PAR=3 bash pvs.sh "s0:3.77:0.1,1.0"`, tablo `python3 sh.py x.png s0`.
4. `SIRA="s0 s1" bash all3.sh` (18 karelik taze süreç: siyah malzeme hatası olmaz; kshots.go ısınma karesi: ilk karede bayat duruş olmaz).
GitHub'da olmayanlar: anlatıcı örneği refB.wav, müzik mus.wav, gerçek efekt kayıtları (efektler vidIQ ses araması ile ücretsiz iner).
