#!/usr/bin/env bash
ROOT=/root/freqtrade-ai; CFGDIR=$ROOT/configs/dtfl2; LOGDIR=$ROOT/runs/dtfl2
SUM=$LOGDIR/SUMMARY_dtb2e.txt; TR=20250101-20260101; mkdir -p "$LOGDIR"; : > "$SUM"
for IDENT in dtb2e16 dtb2e24; do
  LOG=$LOGDIR/$IDENT.log; echo ">>> $IDENT $(date -u +%H:%M:%S)" | tee -a "$SUM"
  docker compose -f $ROOT/docker-compose.yml run --rm freqtrade-freqai backtesting \
    --config "user_data/configs/dtfl2/config_${IDENT}_bt.json" \
    --strategy PPRFreqAI_1h_ATR_v23_dtfl --freqaimodel XGBoostRegressorMultiTarget \
    --timerange "$TR" --export trades --cache none > "$LOG" 2>&1
  grep -qE "Fatal exception|Traceback|OperationalException" "$LOG" && { echo "    ERROR: $(grep -m1 -E 'Error|Exception' $LOG|cut -c1-120)" | tee -a "$SUM"; continue; }
  echo "    DONE" | tee -a "$SUM"
done
echo "dtb2e ALL DONE: $(date -u)" | tee -a "$SUM"
