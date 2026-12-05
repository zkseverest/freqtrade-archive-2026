#!/usr/bin/env bash
# ETH-27 (MACross 4h ML, l20w50): A = настройки bot27, B = подгонка под XLM с EmV (переобучение 7 дн, test 0.15, без эмбарго). 14.10.2026
set -uo pipefail
cd /root/freqtrade-ai
U=/freqtrade/user_data
TR=20230111-20261005
lane() {
  for name in "$@"; do
    echo "=== $name start $(date -u +%H:%M:%S)"
    rm -rf models/eth27h_$name
    docker compose run --rm -T freqtrade-freqai backtesting --config $U/configs/eth27h_1014/$name.json \
      --strategy MACrossFreqAI_4h --strategy-path $U/strategies_macross/eth27h_1014 \
      --freqaimodel XGBoostMultiMACross --freqaimodel-path $U/freqai_models_macross/eth27h_1014 \
      --timerange $TR --export trades --export-filename $U/backtest_results/eth27h_1014/$name.json \
      > logs/eth27h_$name.log 2>&1
    echo "=== $name exit=$? $(date -u +%H:%M:%S)"
    rm -rf models/eth27h_$name
  done
}
lane A_s42 A_s44 A_s46 > logs/eth27h_laneA.log 2>&1 &
lane B_s42 B_s44 B_s46 > logs/eth27h_laneB.log 2>&1 &
wait
echo "ALL DONE $(date -u +%H:%M:%S)" >> logs/eth27h_laneA.log
