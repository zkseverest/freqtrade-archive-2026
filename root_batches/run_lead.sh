#!/bin/bash
cd /root/freqtrade-ai || exit 1
LOG=/root/freqtrade-ai/eth_lead.txt
: > "$LOG"
for id in \
  eth_A15_signed_is_microstructure eth_A15_signed_oos_microstructure \
  eth_A15_signed_is_trend eth_A15_signed_oos_trend \
  eth_A15_signed_is_swing_position eth_A15_signed_oos_swing_position \
  eth_A15_signed_is_macd_extended eth_A15_signed_oos_macd_extended; do
  rm -rf "models/${id}" 2>/dev/null
  t0=$(date +%s)
  docker compose run --rm -e OMP_NUM_THREADS=3 -e MKL_NUM_THREADS=3 \
    freqtrade-freqai backtesting --config "/freqtrade/user_data/configs/eth_ablation/${id}.json" \
    --freqaimodel XGBoostRegressorMultiTarget > "pblog_${id}.txt" 2>&1
  echo "done ${id} rc=$? $(( $(date +%s) - t0 ))s" >> "$LOG"
done
echo "ALL_DONE" >> "$LOG"
