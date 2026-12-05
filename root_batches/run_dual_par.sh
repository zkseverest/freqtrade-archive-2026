#!/bin/bash
# Параллельный раннер dual_barrier: все 44 конфига (22 групп × IS solo + OOS oos26) в пуле P.
cd /root/freqtrade-ai || exit 1
PARALLEL="${1:-3}"
LOG=/root/freqtrade-ai/eth_dual.txt
FLGRPS="momentum trend volatility volume returns regime microstructure macd_extended swing_position strategy_metrics impulse time sequence_patterns speed levels prediction_proxy ichimoku smart_money divergence multi_timeframe orderflow orderflow_intrabar"

run_one() {
  id="$1"
  case "$id" in
    *_oos26_*) tr="20260101-20260623" ;;
    *)         tr="20250101-20260101" ;;
  esac
  rm -rf "models/${id}" 2>/dev/null
  t0=$(date +%s)
  docker compose run --rm \
    -e OMP_NUM_THREADS=3 -e MKL_NUM_THREADS=3 -e NUMEXPR_NUM_THREADS=3 -e OPENBLAS_NUM_THREADS=3 \
    freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/${id}.json" \
    --freqaimodel XGBoostRegressorMultiTarget \
    --timerange "$tr" > "dblog_${id}.txt" 2>&1
  rc=$?
  echo "done ${id} rc=${rc} $(( $(date +%s) - t0 ))s $(date +%H:%M:%S)"
}
export -f run_one

IDS=""
for g in $FLGRPS; do IDS="${IDS} eth_A_dual_b_solo_${g} eth_A_dual_b_oos26_${g}"; done

echo "START dual_barrier IS+OOS parallel P=${PARALLEL} $(date)" > "$LOG"
printf "%s\n" $IDS | grep . | xargs -P "$PARALLEL" -I{} bash -c 'run_one "$@"' _ {} >> "$LOG" 2>&1
echo "ALL DONE $(date)" >> "$LOG"
