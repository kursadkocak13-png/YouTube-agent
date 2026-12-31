# 130 Kuyumcunun çırağı — sahne ve kaynak notu
Sahneler: s0 usta değneği tezgâha indirir (kanca) · s1 çırağın gölgesi padişaha dönüşür · s2 valide (arkadan, tüllü) altınları döker · s3 usta başını sallar, altını çırağın önüne sürer · s4 hadde: altın tel çekilir · s5 altın demet çizme tabanına iki kez dokunur · s6 bir elde altın, öbür elde değnek; değnek yine kalkar (döngü).
Kaynak: Evliya Çelebi, Seyahatname 1. kitap (kuyumcular esnafı). Rivayet olarak sunulur ("Evliya Çelebi anlatır").
Şehzade ve valide yalnız arkadan görünür. Ceza sahnesi yumuşak ve mizahi: vuruş değil, dokunuş.

## DURUM (31 Ara 18.10 TR)
Seslendirme, efekt planı ve metin hazır. Eski görünümde s1 ve s2 tam (yedekte 130_s0_s3 içinde), s0/s5 yarım; s3, s4, s6 yeniden çizilmeli. Çizim durduruldu: kullanıcı iki örnek dosya gönderecek, önce onlar incelenip bir örnek çıkarılacak; 130 hangi görünümle bitecek ona göre belli olacak.
Yeni (sinematik) görünüm: pipeline/blender/sinema/look.py + pipeline/blender/kuyumcu/shots_sinema.py. Kalan ince ayar: takke soluk, yakın planda yüz fazla parlak, hareketli kamera denenmedi. Yayın yuvası: TT 6 Oca 15:30Z, IG 7 Oca 16:00Z, YT 12 Oca 18:00Z.

## GÜNCEL (31 Ara 23.35 TR)
Karar: eski tarz + sinematik görünüm (look.py). Yeni yuva: TT 7 Oca 15:30Z, IG 8 Oca 16:00Z, YT 12 Oca 18:00Z (6 Oca yuvasını 131 zürafa aldı).

## Hızlı kip (1 Oca, kullanıcı: "Düşürebilirsin")
s1–s5: hacimli pus Blender'da çizilmez (kare 38 sn → 12 sn), örnek 5 → 3; pus montajda `pus_sN.png` + `pus.json` ile eklenir (pus.py: bench2.py'nin puslu/pussuz örnek karelerinden uydurur, enc_sinema.sh uygular, hqdn3d zaman süzgeci titremeyi eski düzeye indirir). s0 ve s6 yarılanmıştı, eski ayarla biter. Yeni 3D bölümlerde varsayılan yöntem bu olsun: çözünürlük ve dokular değişmez.
