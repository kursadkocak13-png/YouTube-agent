# 131 Paşanın zürafası — "tarih videosu istemi" yönteminin ilk örneği
Yöntem: docs/tarih_videosu_istemi.md. Modüller: zurafa.py (voksel heykel + numpy iskelet + 150–330 bin kıl + göz kapağı/kulak/dil + yağmurluk), kit.py (PBR doku, gökyüzü, deniz, yağmur, fener, saman, servi, insanlar), shots.py (9 çekim).
Kurulum: ../sinema/ph_indir.py ile gökyüzü/doku/model indir, dokuhaz.py çalıştır; ../kuyumcu takımındaki lib3, actor, at, croc, look vb. yanına kopyala; `echo {} > yazi.json; mkdir tex`.
Deneme karesi: `PAR=2 SPP=5 bash kare.sh "s0:3.8:1.9 ..."` (kare başına ~35–50 sn).
