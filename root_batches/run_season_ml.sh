#!/usr/bin/env bash
# Сезонность ML-ботов MACross 4h (запрос пользователя 21.09.2026): НЕПРЕРЫВНЫЕ прогоны живых конфигов bot25/27/28/29/30/31/32
# (копии конфигов/стратегий/моделей из контейнеров от 04.09 — configs/audit0904) на 20210101–20260904.
# Отличие от копий 04.09: у bot25/27/29 startup_candle_count 2300 (решение пользователя 04.09, как в живых конфигах).
# Порог-перцентиль набирается из walk-forward предсказаний с 2021 года; сделки у ботов со startup 2300 начинаются ~02.2022.
set -uo pipefail
cd /root/freqtrade-ai
U=/freqtrade/user_data
TR=20210101-20260904
mkdir -p backtest_results/season_ml logs/season_ml; chmod -R 777 backtest_results/season_ml
run_bot() {
  local n=$1
  echo "=== bot$n start $(date -u +%H:%M:%S) ===" >> logs/season_ml/_progress.log
  rm -rf models/seasonL_bot$n
  mkdir -p backtest_results/season_ml/bot$n; chmod 777 backtest_results/season_ml/bot$n
  python3 - "$n" "$TR" <<"PY"
import json,sys
n,tr=sys.argv[1],sys.argv[2]
c=json.load(open(f"/root/freqtrade-ai/configs/audit0904/bot{n}.json"))
c["timerange"]=tr
c["freqai"]["identifier"]=f"seasonL_bot{n}"
if n in ("25","27","29"): c["startup_candle_count"]=2300
json.dump(c,open(f"/root/freqtrade-ai/configs/audit0904/season_bot{n}.json","w"),ensure_ascii=False,indent=2)
PY
  docker compose run --rm -T freqtrade-freqai backtesting --config $U/configs/audit0904/season_bot$n.json \
    --strategy MACrossFreqAI_4h --strategy-path $U/strategies_macross/audit0904/bot$n \
    --freqaimodel XGBoostMultiMACross --freqaimodel-path $U/freqai_models_macross/audit0904/bot$n \
    --timerange $TR --export trades --backtest-directory $U/backtest_results/season_ml/bot$n --cache none \
    > logs/season_ml/bot$n.log 2>&1
  echo "=== bot$n exit=$? $(date -u +%H:%M:%S) $(grep -E "Total/Daily Avg Trades|Absolute profit" logs/season_ml/bot$n.log | head -2 | tr -s " " | tr "\n" " ")" >> logs/season_ml/_progress.log
  rm -rf models/seasonL_bot$n
}
( run_bot 31; run_bot 25 ) &
( run_bot 30; run_bot 27; run_bot 29 ) &
( run_bot 32; run_bot 28 ) &
wait
echo "ALL DONE $(date -u +%H:%M:%S)" >> logs/season_ml/_progress.log
