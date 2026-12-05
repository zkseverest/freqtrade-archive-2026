#!/bin/bash
# combo3k(30) + prediction_proxy(20) = 50 фич: IS 2025 + OOS 2026.
cd /root/freqtrade-ai
mkdir -p logs/eth_ablation
RES=eth_combo4.txt
echo "=== combo4 (combo3k+prediction_proxy, 50ф) START $(date -u +%H:%M) ===" > $RES
for tag in combo4_is:20250101-20260101 combo4_oos:20260101-20260623; do
  name="eth_A_traj_s_${tag%%:*}"; tr="${tag##*:}"
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/eth_ablation/${name}.json" \
    --freqaimodel XGBoostRegressorMultiTarget --timerange "$tr" \
    > "logs/eth_ablation/${name}.log" 2>&1
  summ=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ')
  nfeat=$(grep -oiE "Training model on [0-9]+ features" "logs/eth_ablation/${name}.log" | head -1)
  echo "${name} | ${summ} | ${nfeat}" >> $RES
done
echo "=== COMBO4 DONE $(date -u +%H:%M) ===" >> $RES
