#!/usr/bin/env bash
# Сверочный бэктест задеплоенных конфигураций на образе $1 (тег), результаты в каталог $2
set -uo pipefail
TAG="$1"; RUN="$2"; ROOT=/root/freqtrade-ai/upgrade_2026.8; IMG="freqtrade-ai-freqtrade-freqai:${TAG}"
mkdir -p "$ROOT/$RUN"
run_bot() {  # имя бота, стратегия, timerange, доп. аргументы docker, доп. аргументы freqtrade
  local B="$1" S="$2" TR="$3" DEXTRA="$4" FEXTRA="$5"
  mkdir -p "$ROOT/$RUN/$B"; chown -R 1000:1000 "$ROOT/$RUN/$B"
  echo "=== $B start $(date -u +%FT%TZ) image=$IMG"
  local t0=$(date +%s)
  docker run --rm --name "smoke_${RUN}_${B}" \
    -v "$ROOT/$B:/freqtrade/user_data/up:ro" \
    -v "$ROOT/$RUN/$B:/freqtrade/user_data/ud" \
    -v /root/freqtrade-ai/data:/freqtrade/user_data/ud/data:ro \
    $DEXTRA "$IMG" backtesting --user-data-dir /freqtrade/user_data/ud \
    --config /freqtrade/user_data/up/config.json --strategy-path /freqtrade/user_data/up/strategies \
    --strategy "$S" --timerange "$TR" --export trades $FEXTRA > "$ROOT/$RUN/$B.log" 2>&1
  echo "=== $B rc=$? elapsed=$(( $(date +%s)-t0 ))s"
  grep -E "^\| (TOTAL|Total/Daily Avg Trades|Absolute profit|Total profit %|Profit factor|Max % of account underwater|Absolute Drawdown|Trades per day|Best Pair|Worst Pair)" "$ROOT/$RUN/$B.log" | head -12
}
run_bot bot33 MACrossBaseline_4h 20250101-20260101 "" ""
run_bot bot28 MACrossFreqAI_4h 20250601-20250801 "-v $ROOT/bot28/freqaimodels/XGBoostMultiMACross.py:/freqtrade/freqtrade/freqai/prediction_models/XGBoostMultiMACross.py:ro" "--freqaimodel XGBoostMultiMACross"
run_bot bot22 PPRFreqAI_TC_FSX_h20 20250801-20250815 "-v $ROOT/bot22/freqaimodels/XGBoostRegressorMultiTarget.py:/freqtrade/freqtrade/freqai/prediction_models/XGBoostRegressorMultiTarget.py:ro" "--freqaimodel XGBoostRegressorMultiTarget"
echo "=== ALL DONE $(date -u +%FT%TZ)"
