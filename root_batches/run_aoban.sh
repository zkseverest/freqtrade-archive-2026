#!/bin/bash
# Свип порога: always-on + запрет входа на свече выхода. microstructure, IS+OOS.
cd /root/freqtrade-ai
RES=eth_aoban.txt
echo "=== always-on+ban sweep START $(date -u +%H:%M) ===" > $RES
for per in is oos; do
  [ "$per" = "is" ] && tr="20250101-20260101" || tr="20260101-20260623"
  for t in 005 015 025 035 045; do
    name="eth_A_aoban_${per}_${t}"
    docker compose run --rm freqtrade-freqai backtesting \
      --config "/freqtrade/user_data/configs/eth_ablation/${name}.json" \
      --freqaimodel XGBoostRegressorMultiTarget --timerange "$tr" \
      > "logs/eth_ablation/${name}.log" 2>&1
    L=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ')
    ntr=$(echo "$L" | awk -F'│' '{print $3}'); usdt=$(echo "$L" | awk -F'│' '{print $5}'); pct=$(echo "$L" | awk -F'│' '{print $6}')
    pf=$(grep -iE "Profit factor" "logs/eth_ablation/${name}.log" | tail -1 | grep -oE "[0-9.]+" | head -1)
    dd=$(grep -iE "Absolute drawdown \(wallet" "logs/eth_ablation/${name}.log" | tail -1 | grep -oE "\([0-9.]+%\)")
    echo "${per} thr=0.${t#0} | trades=${ntr} | USDT=${usdt} | Tot%=${pct} | PF=${pf} | DD=${dd}" >> $RES
  done
done
echo "=== AOBAN DONE $(date -u +%H:%M) ===" >> $RES
