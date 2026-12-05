#!/bin/bash
# OOS forward: train(2025)→test окнами 2026 (--timerange 20260101-20260623), traj_slope, 20 групп.
cd /root/freqtrade-ai
mkdir -p logs/eth_ablation
RES=eth_ablation_traj_oos26.txt
echo "=== traj_slope OOS26 (train2025→test2026) START $(date -u +%H:%M) ===" > $RES
for cfg in configs/eth_ablation/eth_A_traj_s_oos26_*.json; do
  name=$(basename "$cfg" .json)
  grp=${name#eth_A_traj_s_oos26_}
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/$cfg" \
    --freqaimodel XGBoostRegressorMultiTarget \
    --timerange 20260101-20260623 > "logs/eth_ablation/${name}.log" 2>&1
  summ=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ')
  err=$(grep -iE "Traceback|ERROR -|OOM|Killed|No trades" "logs/eth_ablation/${name}.log" | head -1)
  printf "%-16s | %s %s\n" "$grp" "$summ" "$err" >> $RES
done
echo "=== ABLATION DONE $(date -u +%H:%M) ===" >> $RES
