# python3 hikaye_plan.py <v_sN.mp4 dizini> > hik.json ; sonra pipeline/hikaye_gorsel.py hik.json
import json,sys; V=sys.argv[1]; v=lambda n:f'{V}/v_s{n}.mp4'
print(json.dumps({"06_Ocak_paravan":[
 [v(0),1.0,"1_0900_merak",[["Paravanın arkasında","b"],["bir bıçak kalktı","a"],["Sence kim?","k"]]],
 [v(3),2.4,"2_1500_anket",[["Sherlock Holmes","a"],["sarayda da dinlendi","b"],["Okudun mu, izledin mi?","k"]]],
 [v(4),2.4,"3_1930_reel",[["Bu akşam 21.00","a"],["Holmes'un yazarı İstanbul'da, Reels'te","b"]]]]},ensure_ascii=False))
