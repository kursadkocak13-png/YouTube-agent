# python3 hikaye_plan.py <v_sN.mp4 dizini> > hik.json ; sonra pipeline/hikaye_gorsel.py hik.json
import json,sys; V=sys.argv[1]; v=lambda n:f'{V}/v_s{n}.mp4'
print(json.dumps({"03_Ocak_sessiz_saray":[
 [v(2),0.3,"1_0900_merak",[["Padişahın yanında","b"],["ses çıkarmak ayıptı","a"],["Peki nasıl anlaşıyorlardı?","k"]]],
 [v(3),1.4,"2_1500_anket",[["Bir gün hiç konuşmadan","b"],["durabilir misin?","a"],["Evet mi, hayır mı?","k"]]],
 [v(0),2.6,"3_1930_reel",[["Bu akşam 21.00","a"],["Sessiz saray Reels'te","b"]]]]},ensure_ascii=False))
