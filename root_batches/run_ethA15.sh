#!/bin/bash
# Раннер solo15: per-group IC на 15m, 4 таргета × 17 групп × is/oos = 136. P=3 (мелкие группы).
cd /root/freqtrade-ai || exit 1
PARALLEL="${1:-3}"
LOG=/root/freqtrade-ai/eth_A15.txt

run_one() {
  id="$1"
  rm -rf "models/${id}" 2>/dev/null
  t0=$(date +%s)
  docker compose run --rm \
    -e OMP_NUM_THREADS=2 -e MKL_NUM_THREADS=2 -e NUMEXPR_NUM_THREADS=2 -e OPENBLAS_NUM_THREADS=2 \
    freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/eth_ablation/${id}.json" \
    --freqaimodel XGBoostRegressorMultiTarget \
    > "pblog_${id}.txt" 2>&1
  echo "done ${id} rc=$? $(( $(date +%s) - t0 ))s $(date +%H:%M:%S)" >> "$LOG"
}
export -f run_one

IDS=$(ls configs/eth_ablation/eth_A15_*.json | xargs -n1 basename | sed 's/.json$//')
N=$(printf '%s\n' $IDS | grep -c .)
echo "START A15 P=${PARALLEL} ${N} конфигов (15m per-group) $(date)" > "$LOG"
printf "%s\n" $IDS | xargs -P "$PARALLEL" -I{} bash -c 'run_one "$@"' _ {}
echo "ALL_DONE $(date)" >> "$LOG"
echo "done: $(grep -c '^done' "$LOG")  rc!=0: $(grep -oE 'rc=[0-9]+' "$LOG" | grep -vc 'rc=0')" >> "$LOG"
