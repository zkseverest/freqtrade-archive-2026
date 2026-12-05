#!/bin/bash
# Пакет B OOS: ppr_native_structural train(2025)→test 2026, все 22 группы.
cd /root/freqtrade-ai
RES=eth_ppr_na_oos.txt
echo "=== ppr_native OOS26 (train2025→test2026) START $(date -u +%H:%M) ===" > $RES
for cfg in configs/eth_ablation/eth_A_ppr_na_oos26_*.json; do
  name=$(basename "$cfg" .json); grp=${name#eth_A_ppr_na_oos26_}
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/$cfg" \
    --freqaimodel XGBoostRegressorMultiTarget --timerange 20260101-20260623 \
    > "logs/eth_ablation/${name}.log" 2>&1
  summ=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ')
  err=$(grep -iE "Traceback|ERROR -|OOM|Killed|No trades|неизвестные" "logs/eth_ablation/${name}.log" | head -1)
  printf "%-18s | %s %s\n" "$grp" "$summ" "$err" >> $RES
done
echo "=== PPR_NA_OOS DONE $(date -u +%H:%M) ===" >> $RES
