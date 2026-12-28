import json; Q=__file__.rsplit('/',1)[0]; h=lambda k,s:f'{Q}/{k}/hd/{s}.png' if k=='takvim' else f'{Q}/{k}/hd/{s}_0000.png'
P={"28_Aralik_karinca":[[h('karinca','s1'),0,"1_0900_merak",[["Kanuni bir karınca","b"],["için fetva istedi","a"],["Cevap onu mahşere götürdü","k"]]],
 [h('karinca','s5'),0,"2_1500_anket",[["Sence kim haklı?","b"],["Padişah mı, karınca mı?","a"]]],
 [h('karinca','s6'),0,"3_1930_reel",[["Bu akşam 21.00","a"],["Karınca fetvası Reels'te","b"]]]],
"29_Aralik_gizli_sayi":[[h('gizli_sayi','s2'),0,"1_0900_merak",[["Kanuni tek satır yazdı","b"],["İçinde bir sayı gizliydi","a"]]],
 [h('gizli_sayi','s7'),0,"2_1500_anket",[["O satırı kim yazdı?","b"],["Baba mı, padişah mı?","a"]]],
 [h('gizli_sayi','s2'),0,"3_1930_reel",[["Bu akşam 21.00","a"],["Gizli sayı Reels'te","b"]]]],
"30_Aralik_kaftan":[[h('kaftan','s5'),0,"1_0900_merak",[["Yavuz'un kaftanına","b"],["çamur sıçradı","a"],["Herkes ceza bekliyordu","k"]]],
 [h('kaftan','s3'),0,"2_1500_anket",[["Sen olsan ne yapardın?","b"],["Affeder miydin?","a"]]],
 [h('kaftan','s8'),0,"3_1930_reel",[["Bu akşam 21.00","a"],["Çamurlu kaftan Reels'te","b"]]]],
"31_Aralik_kayip_13_gun":[[h('takvim','s0'),0,"1_0900_merak",[["15 Şubat'ta uyudu","b"],["1 Mart'ta uyandı","a"],["Ama yalnızca bir gece uyumuştu","k"]]],
 [h('takvim','s2'),0,"2_1500_anket",[["Doğum günün silinse?","b"],["Üzülür müydün, sevinir miydin?","a"]]],
 [h('takvim','s6'),0,"3_1930_reel",[["Bu akşam 21.00","a"],["İlk 1 Ocak yılbaşısı Reels'te","b"]]]],
"01_Ocak_kasikci_elmasi":[[h('elmas','s2'),0,"1_0900_merak",[["Çöpte bir taş buldu","b"],["Üç kaşığa verdi","a"]]],
 [h('elmas','s8'),0,"2_1500_anket",[["Asıl kaybeden kim?","b"],["Çöpteki adam mı, kaşıkçı mı?","a"]]],
 [h('elmas','s5'),0,"3_1930_reel",[["Bu akşam 21.00","a"],["Kaşıkçı Elması Reels'te","b"]]]]}
json.dump(P,open(Q+'/hik.json','w'),ensure_ascii=False)
