#!/bin/bash
# Standalone group-ablation forward_sharpe на VPS-2 (одна группа на конфиг).
cd /root/freqtrade-ai
mkdir -p logs/eth_ablation
RES=eth_ablation_fs.txt
echo "=== standalone forward_sharpe ablation START $(date -u +%H:%M) ===" > $RES
for cfg in configs/eth_ablation/eth_A_fs_solo_*.json; do
  name=$(basename "$cfg" .json)
  grp=${name#eth_A_fs_solo_}
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/$cfg" \
    --freqaimodel XGBoostRegressorMultiTarget \
    --timerange 20250101-20260101 > "logs/eth_ablation/${name}.log" 2>&1
  # строка STRATEGY SUMMARY (Trades | AvgProfit | TotUSDT | Tot% | AvgDur | Win/Draw/Loss/Win% | DD)
  summ=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ')
  err=$(grep -iE "Traceback|ERROR -|OOM|Killed|No trades" "logs/eth_ablation/${name}.log" | head -1)
  printf "%-16s | %s %s\n" "$grp" "$summ" "$err" >> $RES
done
echo "=== ABLATION DONE $(date -u +%H:%M) ===" >> $RES
