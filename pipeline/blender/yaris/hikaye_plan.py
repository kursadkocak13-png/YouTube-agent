# python3 hikaye_plan.py <v_sN.mp4 dizini> > hik.json ; sonra pipeline/hikaye_gorsel.py hik.json
import json,sys; V=sys.argv[1]; v=lambda n:f'{V}/v_s{n}.mp4'
print(json.dumps({"02_Ocak_sadrazam":[
 [v(1),0.1,"1_0900_merak",[["Sadrazam celladıyla","b"],["yarışa tutuştu","a"],["Ödül kendi canıydı","k"]]],
 [v(2),4.9,"2_1500_anket",[["Sana hangisi gelsin?","b"],["Beyaz mı, kırmızı mı?","a"],["Biri af, biri ölüm demekti","k"]]],
 [v(0),2.6,"3_1930_reel",[["Bu akşam 21.00","a"],["Ölüm yarışı Reels'te","b"]]]]},ensure_ascii=False))
