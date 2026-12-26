s=open('ses.py').read(); a=s.index("D=[l.strip()"); b=s.index("for ad,_,k,t in sorted("); s=s[:a]+s[a:b]+'''
for ad,k,t,sp in (('kahkaha','timur','Ha ha ha ha! Ha ha ha ha!',1.15),('gulus','hoca','He he he he! Ha ha ha!',1.1),('imdat','koylu','İmdat! İmdat!',1.1)):
    f='/home/user/animasyon/efekt/ses_%s.wav'%ad; r,rt=R[k]; print('EK',ad,flush=True); sf.write(f,canli(t,(23,42),ref_audio=r,ref_text=rt,speed=sp),sr)
print('EKBITTI')
'''; exec(s)
