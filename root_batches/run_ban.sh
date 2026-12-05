#!/bin/bash
# Бэктест с запретом входа на свече выхода: microstructure thr0.05, {IS,OOS}×{std,detail5m}.
cd /root/freqtrade-ai
RES=eth_ban.txt
echo "=== ban re-entry microstructure START $(date -u +%H:%M) ===" > $RES
for per in is oos; do
  [ "$per" = "is" ] && tr="20250101-20260101" || tr="20260101-20260623"
  name="eth_A_msweep_${per}_005"
  for mode in std detail; do
    extra=""; [ "$mode" = "detail" ] && extra="--timeframe-detail 5m"
    docker compose run --rm freqtrade-freqai backtesting \
      --config "/freqtrade/user_data/configs/eth_ablation/${name}.json" \
      --freqaimodel XGBoostRegressorMultiTarget --timerange "$tr" $extra \
      > "logs/eth_ablation/ban_${per}_${mode}.log" 2>&1
    pf=$(grep -iE "Profit factor" "logs/eth_ablation/ban_${per}_${mode}.log" | tail -1 | grep -oE "[0-9.]+" | head -1)
    dd=$(grep -iE "Absolute drawdown \(wallet" "logs/eth_ablation/ban_${per}_${mode}.log" | tail -1 | grep -oE "\([0-9.]+%\)")
    ntr=$(grep "v23_dtfl │" "logs/eth_ablation/ban_${per}_${mode}.log" | head -1 | tr -s ' ' | awk -F'│' '{print $3}')
    echo "${per} ${mode} | PF=${pf} | DD=${dd} | trades=${ntr}" >> $RES
  done
done
echo "=== BAN DONE $(date -u +%H:%M) ===" >> $RES
