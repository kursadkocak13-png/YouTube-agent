# 2B çizgi film motoru
- `cizgi.py`: kontur + düz renk + tek gölge çizim araçları; insan (Hoca, Timur, 5 köylü), fil, eşek, toz. Tamamı kodla özgün çizim, ücretsiz.
- `sahne.py`: 121 "Timur'un fili" sahneleri. `sahne.py <iş> kare s3 0.5 out.png` tek kare, `sahne.py <iş> s0 s1` tam sahne (~0,3 sn/kare).
- Sıra: `ses.py` (anlatıcı refB + karakter sesleri) → `hazirla.py` → `plan.py` → `sahne.py` → `mon.sh` → `pipeline/gercek_ses.py` → kanca + ses kontrolü.
- Ağız hareketi satırın ses şiddetinden gelir; hareket saniyede 15 poz, kontur titremesi 8 (elle çizilmiş hissi).
