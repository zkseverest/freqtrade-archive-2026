#!/bin/bash
# Раннер E2 (15m, широкий пул ~300ф). P=1 — VPS-2 8vCPU/9GB тяжёлый пул, НЕ параллелить.
cd /root/freqtrade-ai || exit 1
LOG=/root/freqtrade-ai/eth_E2.txt

run_one() {
  id="$1"
  rm -rf "models/${id}" 2>/dev/null
  t0=$(date +%s)
  docker compose run --rm \
    -e OMP_NUM_THREADS=3 -e MKL_NUM_THREADS=3 -e NUMEXPR_NUM_THREADS=3 -e OPENBLAS_NUM_THREADS=3 \
    freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/eth_h/${id}.json" \
    --freqaimodel XGBoostRegressorMultiTarget \
    > "pblog_${id}.txt" 2>&1
  echo "done ${id} rc=$? $(( $(date +%s) - t0 ))s $(date +%H:%M:%S)" >> "$LOG"
}

# Порядок: сначала shuffle-пол волатильности (15m), затем несущий ar, потом rp/ts/fs
IDS="eth_H_e2_ar_s4floor \
eth_H_e2_ar_is eth_H_e2_ar_oos \
eth_H_e2_rp_is eth_H_e2_rp_oos \
eth_H_e2_ts_is eth_H_e2_ts_oos \
eth_H_e2_fs_is eth_H_e2_fs_oos"

echo "START E2 P=1 $(printf '%s\n' $IDS | grep -c .) конфигов (15m ~300ф) $(date)" > "$LOG"
for id in $IDS; do run_one "$id"; done
echo "ALL_DONE $(date)" >> "$LOG"
grep -c '^done' "$LOG" | xargs echo "конфигов done:"
