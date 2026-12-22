# Çeşnigir stil denemeleri (22 Ara)
github.com/petergpt/cpp-3d-styles (MIT) motorları üstüne özgün sahne. Her dosya ilgili çalışma klasörünün yerine konur:
- 480 minyatür: study klasöründe `bash run.sh --solo shot.cpp --preview N --width W`
- 340 barok: src/30/knave.hpp yerine · 305 gravür: src/29/a.hpp yerine · 567 siluet: src/142/main.cpp yerine
Çıkarma: `python3 -I styles.py extract <no> <dir>`; dikey: 3424 genişlik → 1080x1920 kesim.

## gravur/ — 116 Çeşnigir gravür videosu (çalışan sürüm)
s305 çalışma klasöründeki *.hpp dosyalarını bir klasöre kopyala, a.hpp'yi buradakiyle değiştir, gravur.cpp'yi ekle:
`clang++ -O3 -std=c++20 -ffast-math -fno-math-errno gravur.cpp -o render`, sonra `./rshot.sh <H|1|2|3|4> <kare> out.mp4` (1080x1920, 30 fps, 4 çekirdekte ~1 dk/çekim).
Not: çok büyük tek parça yüzeyler kamera arkasına taşınca düşer → s.grid ile böl.
