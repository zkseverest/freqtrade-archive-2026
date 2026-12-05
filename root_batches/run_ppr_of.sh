#!/bin/bash
# ppr_native: 2 orderflow-группы (orderflow + orderflow_intrabar), IS 2025.
cd /root/freqtrade-ai
RES=eth_ppr_of.txt
echo "=== ppr_native orderflow-groups START $(date -u +%H:%M) ===" > $RES
for g in orderflow orderflow_intrabar; do
  name="eth_A_ppr_na_solo_${g}"
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/eth_ablation/${name}.json" \
    --freqaimodel XGBoostRegressorMultiTarget --timerange 20250101-20260101 \
    > "logs/eth_ablation/${name}.log" 2>&1
  summ=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ')
  nfeat=$(grep -oiE "Training model on [0-9]+ features" "logs/eth_ablation/${name}.log" | head -1)
  err=$(grep -iE "Traceback|ERROR -|OOM|Killed|No trades|неизвестные группы" "logs/eth_ablation/${name}.log" | head -1)
  echo "${g} | ${summ} | ${nfeat} | ${err}" >> $RES
done
echo "=== PPR_OF DONE $(date -u +%H:%M) ===" >> $RES
