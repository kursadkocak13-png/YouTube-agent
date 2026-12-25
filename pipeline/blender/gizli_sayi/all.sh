cd $(dirname $0)
for n in ${SIRA:-s0 s1 s2 s3 s4 s5 s6 s7}; do
  [ -f v_$n.mp4 ] && continue
  case $n in s1|s3|s4|s5) q=5;; *) q=4;; esac
  for k in 1 2 3; do SPP=$q /tmp/bpyenv/bin/python rend.py $n > r_$n.log 2>&1 && break; done
  bash enc.sh $n >> all.log 2>&1 && rm -rf fr/$n
done; echo DONE >> all.log
