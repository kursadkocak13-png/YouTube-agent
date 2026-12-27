# all2.sh : her sahne 36 karelik taze süreçlerle (uzun süreçte malzeme bozulmasını önler)
cd $(dirname $0); export SPP=5
for n in ${SIRA:-s0 s1 s2 s3 s4 s5 s6 s7 s8}; do [ -f v_$n.mp4 ] && continue
  N=$(python3 -c "import json;P=json.load(open('plan.json'));D={'s0':P['HD'],**{k:d for k,a,d in P['shots']}};print(round(D['$n']*30))")
  for a in $(seq 0 36 $((N-1))); do b=$((a+35)); [ $b -ge $N ] && b=$((N-1)); for k in 1 2 3; do /tmp/bpyenv/bin/python rendfix.py $n $a $b > r_$n.log 2>&1 && break; done; done
  [ $(ls fr/$n/????.png | wc -l) = $N ] && bash enc.sh $n >> all.log 2>&1 && rm -rf fr/$n || echo "EKSIK $n" >> all.log
done; echo DONE >> all.log
