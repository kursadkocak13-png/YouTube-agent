# python3 hikaye_plan.py <v_sN.mp4 dizini> > hik.json ; sonra pipeline/hikaye_gorsel.py hik.json
import json,sys; V=sys.argv[1]; v=lambda n:f'{V}/v_s{n}.mp4'
print(json.dumps({"05_Ocak_bogaz_dondu":[
 [v(1),3.0,"1_0900_merak",[["İstanbul Boğazı","b"],["baştan başa dondu","a"],["Sence bu gerçek mi?","k"]]],
 [v(0),3.4,"2_1500_anket",[["Buz çatlıyor…","b"],["Üsküdar karşıda","a"],["Yürür müydün, döner miydin?","k"]]],
 [v(2),2.0,"3_1930_reel",[["Bu akşam 21.00","a"],["Donmuş Boğaz'da yürüyenler Reels'te","b"]]]]},ensure_ascii=False))
