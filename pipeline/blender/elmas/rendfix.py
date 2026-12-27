# rendfix.py <shot> <ilk> <son> : yalnız EKSİK kareleri taze süreçte çizer (yarıda kalan çizim kaldığı yerden sürer)
import json,sys,os
n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); os.makedirs('fr/'+n,exist_ok=True); K=[i for i in range(a,b+1) if not os.path.exists(f'fr/{n}/{i:04d}.png')]
if K:
    from shots import *
    P=json.load(open('plan.json')); D={'s0':P['HD'],**{k:d for k,a,d in P['shots']}}
    go(n,D[n],[(i,i/30) for i in K],1.0,5,os.getcwd()+'/fr/'+n+'/')
