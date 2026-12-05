#!/bin/bash
# traj_slope КУРИРОВАННАЯ combo (30 фич: vol+sm+swing top-24 + ichimoku top-6): IS 2025 + OOS 2026.
cd /root/freqtrade-ai
mkdir -p logs/eth_ablation
RES=eth_combo3k.txt
echo "=== traj_slope combo3k (30 фич) START $(date -u +%H:%M) ===" > $RES
for tag in combo3k_is:20250101-20260101 combo3k_oos:20260101-20260623; do
  name="eth_A_traj_s_${tag%%:*}"; tr="${tag##*:}"
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/eth_ablation/${name}.json" \
    --freqaimodel XGBoostRegressorMultiTarget --timerange "$tr" \
    > "logs/eth_ablation/${name}.log" 2>&1
  summ=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ')
  nfeat=$(grep -oiE "Training model on [0-9]+ features" "logs/eth_ablation/${name}.log" | head -1)
  echo "${name} | ${summ} | ${nfeat}" >> $RES
done
echo "=== COMBO3K DONE $(date -u +%H:%M) ===" >> $RES
