cd $(dirname $0)
for n in s0 s5 s2 s1 s3 s4 s6 s7; do
  [ -f v_$n.mp4 ] && continue
  case $n in s1|s3|s4) q=4;; s5) q=2;; *) q=${GQ:-3};; esac
  for k in 1 2 3; do SPP=$q /tmp/bpyenv/bin/python rend.py $n > r_$n.log 2>&1 && break; done
  bash enc.sh $n >> all.log 2>&1 && rm -rf fr/$n
done; echo DONE >> all.log
