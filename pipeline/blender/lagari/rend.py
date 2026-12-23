# rend.py <shot...> : plan.json'a göre tam çözünürlük, 30 kare/sn; eksik kareleri tamamlar
import json,sys,os,math; from shots import *
P=json.load(open('plan.json')); D={'s0':P['HD'],**{k:d for k,a,d in P['shots']}}; SPP=int(os.environ.get('SPP','6')); part=os.environ.get('PART')
for n in sys.argv[1:]:
    N_=round(D[n]*30); T=[(i,i/30) for i in range(N_)]
    if part: a,b=map(int,part.split('/')); T=T[N_*a//b:N_*(a+1)//b]
    os.makedirs('fr/'+n,exist_ok=True)
    if len([f for f in os.listdir('fr/'+n) if f.endswith('.png') and len(f)==8])>=N_: continue
    go(n,D[n],T,1.0,SPP,os.getcwd()+'/fr/'+n+'/'+('' if not part else ''))
