# 123 Kaşıkçı Elması sahneleri
- `shots.py` (s0–s8), `gem.py` (ham taş, kesilmiş elmas + 49 taşlık çember, kaşık, akçe), `hazirla.py` (satırlar → plan.json, b.json, hm.wav), `efekt_yaz.py` (plan → efekt.json).
- `all2.sh`: her sahneyi 36 karelik TAZE süreçlerle çizer (uzun süreçteki siyah malzeme hatasını önler). `SIRA="s5 s6" bash all2.sh`; bitmiş v_sN.mp4 atlanır.
- `gizli_isik`: alan ışıkları kameraya görünmez (beyaz dikdörtgen lekeyi önler). Ortak dosyalar (kshots, lib3, rend, enc, mon) önceki kitlerden.
- Sıra: TTS → hazirla.py → önizleme (pvs.sh) → all2.sh → `HOOK_Y=855 bash mon.sh pre_out.mp4 123_kasikci_elmasi` → efekt_yaz.py → `pipeline/gercek_ses.py` → kanca_kontrol + ses_kontrol.
- Ders: OmniVoice (refB) satır başındaki "Bugün"ü "Üngey" gibi okuyor; satırı başka kelimeyle başlat.
