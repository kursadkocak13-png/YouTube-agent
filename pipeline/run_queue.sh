#!/bin/bash
# Sıralı üretim kuyruğu: bash pipeline/run_queue.sh S:33_canakkale1 L:L03_canakkale S:37_nusret ...
#   S: = build_series.sh (Shorts), L: = build_long.sh (uzun). Öneksiz öğe S kabul edilir.
# Her öğe ayrı süreçte derlenir; hata olursa zincir durmaz, sonrakine geçer.
# Gerekli env: REF, W_ROOT, MODELS. İsteğe bağlı: OUTDIR (varsayılan /home/user/animasyon).
# Çıktı: $W_ROOT/../uretim.log (ayrıntı), $W_ROOT/../uretim_olay.txt (HAZIR/HATA satırları).
set -u
R=$(cd "$(dirname "$0")/.." && pwd)
OUTDIR=${OUTDIR:-/home/user/animasyon}
export REF W_ROOT MODELS OUTDIR
LOG="$W_ROOT/../uretim.log"
OLAY="$W_ROOT/../uretim_olay.txt"
echo "$(date '+%F %T') KUYRUK BASLADI: $*" >> "$LOG"
for item in "$@"; do
  kind=S; ep=$item
  case "$item" in
    S:*) kind=S; ep=${item#S:} ;;
    L:*) kind=L; ep=${item#L:} ;;
  esac
  if [ "$kind" = L ]; then script="$R/build_long.sh"; else script="$R/build_series.sh"; fi
  ITEMLOG="$W_ROOT/../item_${ep}.log"
  echo "$(date '+%F %T') == $ep ($kind)" >> "$LOG"
  bash "$script" "$ep" > "$ITEMLOG" 2>&1
  rc=$?
  cat "$ITEMLOG" >> "$LOG"
  if [ $rc -eq 0 ] && [ -f "$OUTDIR/$ep.mp4" ]; then
    echo "HAZIR $ep" >> "$OLAY"
  else
    echo "HATA $ep (rc=$rc)" >> "$OLAY"
    echo "--- $ep son 20 satir ---" >> "$OLAY"
    tail -20 "$ITEMLOG" >> "$OLAY"
  fi
done
echo "$(date '+%F %T') KUYRUK BITTI" >> "$LOG"
echo "KUYRUK BITTI" >> "$OLAY"
