#!/bin/bash
# Standalone group-ablation traj_slope (engine-native multi-trajectory) на VPS-2 (одна группа на конфиг).
cd /root/freqtrade-ai
mkdir -p logs/eth_ablation
RES=eth_ablation_traj.txt
echo "=== standalone traj_slope ablation START $(date -u +%H:%M) ===" > $RES
for cfg in configs/eth_ablation/eth_A_traj_s_solo_*.json; do
  name=$(basename "$cfg" .json)
  grp=${name#eth_A_traj_s_solo_}
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/$cfg" \
    --freqaimodel XGBoostRegressorMultiTarget \
    --timerange 20250101-20260101 > "logs/eth_ablation/${name}.log" 2>&1
  summ=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ')
  err=$(grep -iE "Traceback|ERROR -|OOM|Killed|No trades" "logs/eth_ablation/${name}.log" | head -1)
  printf "%-16s | %s %s\n" "$grp" "$summ" "$err" >> $RES
done
echo "=== ABLATION DONE $(date -u +%H:%M) ===" >> $RES
