#!/bin/bash
# Свип порога входа min_sharpe для microstructure (reuse моделей), IS 2025 + OOS 2026.
cd /root/freqtrade-ai
RES=eth_msweep.txt
echo "=== msweep microstructure START $(date -u +%H:%M) ===" > $RES
for per in is oos; do
  [ "$per" = "is" ] && tr="20250101-20260101" || tr="20260101-20260623"
  for t in 005 015 025 035 045; do
    name="eth_A_msweep_${per}_${t}"
    docker compose run --rm freqtrade-freqai backtesting \
      --config "/freqtrade/user_data/configs/eth_ablation/${name}.json" \
      --freqaimodel XGBoostRegressorMultiTarget --timerange "$tr" \
      > "logs/eth_ablation/${name}.log" 2>&1
    pf=$(grep -iE "Profit factor" "logs/eth_ablation/${name}.log" | tail -1 | grep -oE "[0-9.]+" | head -1)
    tot=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ' | awk -F'│' '{print $5}')
    dd=$(grep -iE "Absolute drawdown \(wallet" "logs/eth_ablation/${name}.log" | tail -1 | grep -oE "\([0-9.]+%\)" | head -1)
    ntr=$(grep "v23_dtfl │" "logs/eth_ablation/${name}.log" | head -1 | tr -s ' ' | awk -F'│' '{print $3}')
    echo "${per} thr=0.${t#0} | PF=${pf} | Tot%=${tot} | DD=${dd} | trades=${ntr}" >> $RES
  done
done
echo "=== MSWEEP DONE $(date -u +%H:%M) ===" >> $RES
