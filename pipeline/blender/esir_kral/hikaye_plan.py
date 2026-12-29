# python3 hikaye_plan.py <v_sN.mp4 dizini> > hik.json ; sonra pipeline/hikaye_gorsel.py hik.json
import json,sys; V=sys.argv[1]; v=lambda n:f'{V}/v_s{n}.mp4'
print(json.dumps({"04_Ocak_esir_kral":[
 [v(3),1.4,"1_0900_merak",[["Fransa kralı","b"],["zindanda esirdi","a"],["Mektubu kime yolladı?","k"]]],
 [v(5),3.2,"2_1500_anket",[["Kanuni'nin cevabı:","b"],["“Atımız eyerlenmiş”","a"],["Sen olsan yardım eder miydin?","k"]]],
 [v(0),2.6,"3_1930_reel",[["Bu akşam 21.00","a"],["Esir kralın mektubu Reels'te","b"]]]]},ensure_ascii=False))
