#!/bin/bash
# Честный бэктест с --timeframe-detail 5m (реальный внутрисвечный порядок TP/SL).
cd /root/freqtrade-ai
RES=eth_detail.txt
echo "=== detail 5m microstructure thr0.05 START $(date -u +%H:%M) ===" > $RES
for per in is oos; do
  [ "$per" = "is" ] && tr="20250101-20260101" || tr="20260101-20260623"
  name="eth_A_msweep_${per}_005"
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/eth_ablation/${name}.json" \
    --freqaimodel XGBoostRegressorMultiTarget --timerange "$tr" \
    --timeframe-detail 5m > "logs/eth_ablation/detail_${per}.log" 2>&1
  pf=$(grep -iE "Profit factor" "logs/eth_ablation/detail_${per}.log" | tail -1 | grep -oE "[0-9.]+" | head -1)
  dd=$(grep -iE "Absolute drawdown \(wallet" "logs/eth_ablation/detail_${per}.log" | tail -1 | grep -oE "\([0-9.]+%\)")
  tot=$(grep "v23_dtfl │" "logs/eth_ablation/detail_${per}.log" | head -1 | tr -s ' ' | awk -F'│' '{print $5}')
  ntr=$(grep "v23_dtfl │" "logs/eth_ablation/detail_${per}.log" | head -1 | tr -s ' ' | awk -F'│' '{print $3}')
  echo "${per} detail5m | PF=${pf} | DD=${dd} | USDT=${tot} | trades=${ntr}" >> $RES
done
echo "=== DETAIL DONE $(date -u +%H:%M) ===" >> $RES
