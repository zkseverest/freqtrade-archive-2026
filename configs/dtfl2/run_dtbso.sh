#!/usr/bin/env bash
# Sortino-T1 ветка: обучение dtbso_real + dtbso_shuf + IC (t0=fwd_sortino, t1=extrema).
ROOT=/root/freqtrade-ai; CFGDIR=$ROOT/configs/dtfl2; LOGDIR=$ROOT/runs/dtfl2
SUM=$LOGDIR/SUMMARY_dtbso.txt; TR=20250101-20260101; mkdir -p "$LOGDIR"; : > "$SUM"
CONFIGS="dtbso_real dtbso_shuf"
echo "dtbso train start: $(date -u)" | tee -a "$SUM"
for IDENT in $CONFIGS; do
  LOG=$LOGDIR/$IDENT.log; echo ">>> $IDENT $(date -u +%H:%M:%S)" | tee -a "$SUM"
  docker compose -f $ROOT/docker-compose.yml run --rm freqtrade-freqai backtesting \
    --config "user_data/configs/dtfl2/config_${IDENT}_bt.json" \
    --strategy PPRFreqAI_1h_ATR_v23_dtfl --freqaimodel XGBoostRegressorMultiTarget \
    --timerange "$TR" --export trades --cache none > "$LOG" 2>&1
  grep -qE "Fatal exception|Traceback|OperationalException" "$LOG" && { echo "    ERROR" | tee -a "$SUM"; continue; }
  echo "    DONE" | tee -a "$SUM"
done
echo "=== IC: t0=fwd_sortino | t1=extrema | %NEG ===" | tee -a "$SUM"
for IDENT in $CONFIGS; do
  [ -d "$ROOT/models/$IDENT" ] || continue; echo ">>> $IDENT" | tee -a "$SUM"
  for TAG in validation-ic validation-ic-t1; do
    docker run --rm -v $ROOT/models:/mnt/models -v $ROOT/user_data/scripts:/scripts \
      --entrypoint python3 freqtrade-ai-freqtrade-freqai:latest \
      /scripts/ic_battery_score.py "/mnt/models/$IDENT" "$TAG" 2>/dev/null \
      | grep -E "IC-тег|median LAST|negative" | tee -a "$SUM"
  done
done
echo "dtbso ALL DONE: $(date -u)" | tee -a "$SUM"
