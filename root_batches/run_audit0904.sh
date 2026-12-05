#!/usr/bin/env bash
# Сверочные бэктесты dry-run MACross-ботов (агент 07, проверка 6) — VPS-2, 2026-09-04
set -uo pipefail
cd /root/freqtrade-ai
U=/freqtrade/user_data
declare -A TR=( [25]=20260818-20260905 [26]=20260819-20260905 [27]=20260820-20260905 [28]=20260824-20260905 [29]=20260826-20260905 [30]=20260827-20260905 [31]=20260827-20260905 [32]=20260902-20260905 )
for n in 26 25 27 28 29 30 31 32; do
  echo "=== bot$n $(date -u +%H:%M:%S) ==="
  rm -rf models/audit0904_bot$n
  if [ "$n" = "26" ]; then
    docker compose run --rm -T freqtrade-freqai backtesting --config $U/configs/audit0904/bot26.json \
      --strategy MACrossBaseline_4h --strategy-path $U/strategies_macross/audit0904/bot26 \
      --timerange ${TR[$n]} --export trades --export-filename $U/backtest_results/audit0904/bot26.json \
      > logs/audit0904_bot26.log 2>&1
  else
    docker compose run --rm -T freqtrade-freqai backtesting --config $U/configs/audit0904/bot$n.json \
      --strategy MACrossFreqAI_4h --strategy-path $U/strategies_macross/audit0904/bot$n \
      --freqaimodel XGBoostMultiMACross --freqaimodel-path $U/freqai_models_macross/audit0904/bot$n \
      --timerange ${TR[$n]} --export trades --export-filename $U/backtest_results/audit0904/bot$n.json \
      > logs/audit0904_bot$n.log 2>&1
  fi
  echo "exit=$? $(date -u +%H:%M:%S)"; grep -E "TOTAL|Total/Daily Avg Trades|Absolute profit|Profit factor|Max % of account|BACKTESTING REPORT" logs/audit0904_bot$n.log | head -8
done
echo "ALL DONE $(date -u +%H:%M:%S)"
