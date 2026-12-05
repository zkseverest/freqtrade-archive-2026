#!/bin/bash
# traj_slope a-priori комбинация (volatility+smart_money+swing_position): IS 2025 + OOS 2026.
cd /root/freqtrade-ai
mkdir -p logs/eth_ablation
RES=eth_combo3.txt
echo "=== traj_slope combo3 (vol+sm+swing) START $(date -u +%H:%M) ===" > $RES
for tag in combo3_is:20250101-20260101 combo3_oos:20260101-20260623; do
  name="eth_A_traj_s_${tag%%:*}"; tr="${tag##*:}"
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/eth_ablation/${name}.json" \
    --freqaimodel XGBoostRegressorMultiTarget \
    --timerange "$tr" > "logs/eth_ablation/${name}.log" 2>&1
  summ=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ')
  nfeat=$(grep -oiE "features?.{0,20}[0-9]+ features" "logs/eth_ablation/${name}.log" | head -1)
  err=$(grep -iE "Traceback|ERROR -|OOM|Killed|No trades" "logs/eth_ablation/${name}.log" | head -1)
  printf "%-18s | %s | %s %s\n" "${name}" "$summ" "$nfeat" "$err" >> $RES
done
echo "=== COMBO3 DONE $(date -u +%H:%M) ===" >> $RES
