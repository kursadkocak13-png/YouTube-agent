# pvs.sh "s0:3.1:0.1,0.6 s1:..." : PAR kadar paralel düşük kalite önizleme (SC ölçek, SPP örnek)
cd $(dirname $0); mkdir -p pv
printf "%s\n" $1 | xargs -P ${PAR:-2} -I{} bash -c 'IFS=: read n D ts <<< "{}"; /tmp/bpyenv/bin/python shots.py $n $D $ts ${SC:-.25} ${SPP:-4} $PWD/pv/${n}_ 2>&1 | grep -E "^T |Error|Traceback|  File" | grep -v CUEW'
