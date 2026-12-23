# pv.sh "s0:4.3:0,2,4 s1:..." [scale] [spp]
cd $(dirname $0); mkdir -p pv; for a in $1; do IFS=: read n D ts <<< $a; rm -f pv/${n}_*; /tmp/bpyenv/bin/python shots.py $n $D $ts ${2:-.33} ${3:-8} $PWD/pv/${n}_ 2>&1 | grep -E "^T |Error|Traceback|  File" ; done
