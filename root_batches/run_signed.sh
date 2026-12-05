#!/bin/bash
cd /root/freqtrade-ai || exit 1
LOG=/root/freqtrade-ai/eth_signed.txt
export LOG
run_one() {
  id="$1"; rm -rf "models/${id}" 2>/dev/null; t0=$(date +%s)
  docker compose run --rm -e OMP_NUM_THREADS=2 -e MKL_NUM_THREADS=2 -e NUMEXPR_NUM_THREADS=2 -e OPENBLAS_NUM_THREADS=2 \
    freqtrade-freqai backtesting --config "/freqtrade/user_data/configs/eth_ablation/${id}.json" \
    --freqaimodel XGBoostRegressorMultiTarget > "pblog_${id}.txt" 2>&1
  echo "done ${id} rc=$? $(( $(date +%s) - t0 ))s" >> "$LOG"
}
export -f run_one
IDS=$(ls configs/eth_ablation/eth_A15_signed_*.json | xargs -n1 basename | sed 's/.json$//')
echo "START signed $(printf '%s\n' $IDS | grep -c .) $(date)" > "$LOG"
printf "%s\n" $IDS | xargs -P 3 -I{} bash -c 'run_one "$@"' _ {}
echo "ALL_DONE $(date)" >> "$LOG"
