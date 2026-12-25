cd $(dirname $0)   # tek işlem (iki işlem hız kazandırmıyor); deniz sahnesi 2, iç mekân 3-4 örnek + gürültü giderme
for n in ${SHOTS:-s0 s7 s5 s3 s6 s4 s2 s1 s8}; do
  [ -f v_$n.mp4 ] && continue
  case $n in s2|s4) q=4;; s6) q=3;; *) q=2;; esac
  for k in 1 2 3; do SPP=$q /tmp/bpyenv/bin/python rend.py $n > r_$n.log 2>&1 && break; done
  bash enc.sh $n >> all.log 2>&1 && rm -rf fr/$n
done; echo DONE >> all.log
