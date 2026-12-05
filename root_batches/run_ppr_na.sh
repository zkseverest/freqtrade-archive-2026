#!/bin/bash
# Пакет B: standalone абляция 20 групп для ppr_native_structural (barrier), IS 2025.
cd /root/freqtrade-ai
mkdir -p logs/eth_ablation
RES=eth_ppr_na.txt
echo "=== ppr_native_structural ablation IS START $(date -u +%H:%M) ===" > $RES
for cfg in configs/eth_ablation/eth_A_ppr_na_solo_*.json; do
  name=$(basename "$cfg" .json); grp=${name#eth_A_ppr_na_solo_}
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/$cfg" \
    --freqaimodel XGBoostRegressorMultiTarget --timerange 20250101-20260101 \
    > "logs/eth_ablation/${name}.log" 2>&1
  summ=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ')
  err=$(grep -iE "Traceback|ERROR -|OOM|Killed|No trades" "logs/eth_ablation/${name}.log" | head -1)
  printf "%-16s | %s %s\n" "$grp" "$summ" "$err" >> $RES
done
echo "=== PPR_NA DONE $(date -u +%H:%M) ===" >> $RES
