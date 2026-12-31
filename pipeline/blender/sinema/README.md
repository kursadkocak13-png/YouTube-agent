# Sinematik görünüm katmanı (31 Ara, kullanıcı yönü)
Kurulum: `python3 -I doku_indir.py` (Poly Haven, CC0, ücretsiz) → `/tmp/cbenv/bin/python dokuhaz.py` (paket harita) → `look.py` dosyasını sahne klasörüne kopyala.
shots.py: `import look; look.kur()` (ALL'dan önce); go() içinde sahne kurulduktan sonra `up0(0); look.uygula(sc,cam)`; her karede `up0(t); look.kamera(cam,t,sahne_no)`. İlk kare HER ZAMAN t=0 ile kurulmalı (doku konumu oradan alınır, yoksa parçalar arasında kayar).
Değerler: HDRI hayloft 0,05 · anahtar ışık 135 (soldan, sıcak) · dolgu 0,10 · hacim 0,010 · lens 35 · f/1,1 (yakın plan f/2,6) · kamera süzülmesi 0,1–0,4 Hz, ~1,5 cm. Gren: ffmpeg `noise=alls=5:allf=t+u`, YAZIDAN ÖNCE (altyazı ve etiket temiz kalır).
