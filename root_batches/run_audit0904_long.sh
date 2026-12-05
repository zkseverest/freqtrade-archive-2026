#!/usr/bin/env bash
# Длинные сверочные бэктесты (порог-перцентиль должен набраться из walk-forward предсказаний до начала live-периода)
set -uo pipefail
cd /root/freqtrade-ai
U=/freqtrade/user_data
for n in ${BOTS:-25 27 29 26}; do
  echo "=== bot$n $(date -u +%H:%M:%S) ==="
  rm -rf models/audit0904L_bot$n
  python3 - "$n" <<'PY'
import json,sys
n=sys.argv[1]; p=f'/root/freqtrade-ai/configs/audit0904/bot{n}.json'; c=json.load(open(p))
c['timerange']='20250808-20260904' if n=='27' else '20250801-20260904'
if c.get('freqai',{}).get('enabled'): c['freqai']['identifier']=f'audit0904L_bot{n}'
json.dump(c,open(f'/root/freqtrade-ai/configs/audit0904/long_bot{n}.json','w'),ensure_ascii=False,indent=2)
PY
  if [ "$n" = "26" ]; then
    docker compose run --rm -T freqtrade-freqai backtesting --config $U/configs/audit0904/long_bot26.json \
      --strategy MACrossBaseline_4h --strategy-path $U/strategies_macross/audit0904/bot26 \
      --timerange 20250801-20260904 --export trades --export-filename $U/backtest_results/audit0904/long_bot26.json \
      > logs/audit0904_long_bot26.log 2>&1
  else
    docker compose run --rm -T freqtrade-freqai backtesting --config $U/configs/audit0904/long_bot$n.json \
      --strategy MACrossFreqAI_4h --strategy-path $U/strategies_macross/audit0904/bot$n \
      --freqaimodel XGBoostMultiMACross --freqaimodel-path $U/freqai_models_macross/audit0904/bot$n \
      --timerange $( [ "$n" = 27 ] && echo 20250808-20260904 || echo 20250801-20260904 ) --export trades --export-filename $U/backtest_results/audit0904/long_bot$n.json \
      > logs/audit0904_long_bot$n.log 2>&1
  fi
  echo "exit=$? $(date -u +%H:%M:%S)"; grep -E "Total/Daily Avg Trades|Absolute profit|Profit factor|Max % of account" logs/audit0904_long_bot$n.log | head -4
done
echo "ALL DONE $(date -u +%H:%M:%S)"
