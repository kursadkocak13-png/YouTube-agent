cd $(dirname $0)
for n in s0 s7 s5 s3 s6 s4 s2 s1 s8; do
  [ -f v_$n.mp4 ] && continue
  case $n in s2|s4) q=5;; *) q=4;; esac
  for k in 1 2 3; do SPP=$q /tmp/bpyenv/bin/python rend.py $n > r_$n.log 2>&1 && break; done
  bash enc.sh $n >> all.log 2>&1 && rm -rf fr/$n
done; echo DONE >> all.log
