#!/bin/bash
cd /root/freqtrade-ai
declare -A P=( [2024]=20240101-20250101 [2025]=20250101-20260101 [2026H1]=20260101-20260701 )
for strat in IchimokuTrend1h3_1 IchimokuBaseNoML; do
  for tag in 2024 2025 2026H1; do
    docker compose run --rm freqtrade-freqai backtesting \
      --config /freqtrade/user_data/strategies/_noml_base.json \
      --strategy $strat --timeframe 1h --timerange ${P[$tag]} --cache none \
      > /root/freqtrade-ai/runs/noml_${strat}_${tag}.log 2>&1
    echo "DONE $strat $tag"
  done
done
