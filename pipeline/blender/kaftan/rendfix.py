# rendfix.py <shot> <ilk> <son> : yalnız verilen kareleri taze süreçte çizer
import json,sys,os; from shots import *
P=json.load(open('plan.json')); D={'s0':P['HD'],**{k:d for k,a,d in P['shots']}}; n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); os.makedirs('fr/'+n,exist_ok=True)
go(n,D[n],[(i,i/30) for i in range(a,b+1)],1.0,5,os.getcwd()+'/fr/'+n+'/')
