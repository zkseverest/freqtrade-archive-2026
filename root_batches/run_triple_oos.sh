#!/bin/bash
cd /root/freqtrade-ai || exit 1
FLGRPS="momentum trend volatility volume returns regime microstructure macd_extended swing_position strategy_metrics impulse time sequence_patterns speed levels prediction_proxy ichimoku smart_money divergence multi_timeframe"
LOG=/root/freqtrade-ai/eth_triple_oos.txt
echo "START triple_barrier OOS $(date)" > "$LOG"
i=0
for g in $FLGRPS; do
  i=$((i + 1))
  id="eth_A_triple_oos26_${g}"
  echo "==== [${i}/20] ${id} $(date +%H:%M:%S) ====" >> "$LOG"
  rm -rf "models/${id}" 2>/dev/null
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/${id}.json" \
    --freqaimodel XGBoostRegressorMultiTarget \
    --timerange 20260101-20260623 >> "$LOG" 2>&1
  echo "---- done ${id} rc=$? $(date +%H:%M:%S) ----" >> "$LOG"
done
echo "ALL DONE $(date)" >> "$LOG"
