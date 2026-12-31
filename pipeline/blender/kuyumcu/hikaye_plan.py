# python3 hikaye_plan.py <v_sN.mp4 dizini> > hik.json ; sonra pipeline/hikaye_gorsel.py hik.json
import json,sys; V=sys.argv[1]; v=lambda n:f'{V}/v_s{n}.mp4'
print(json.dumps({"07_Ocak_kuyumcu":[
 [v(0),1.2,"1_0900_merak",[["Usta, çırağına","b"],["değneği kaldırdı","a"],["Çırak kim, biliyor musun?","k"]]],
 [v(2),2.6,"2_1500_anket",[["Annesi bin altın getirdi","a"],["Usta kabul eder mi?","b"],["Evet mi, hayır mı?","k"]]],
 [v(1),3.0,"3_1830_reel",[["Bu akşam 19.00","a"],["Kanuni'nin ustası, Reels'te","b"]]]]},ensure_ascii=False))
