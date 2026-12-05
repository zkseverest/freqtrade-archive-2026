#!/usr/bin/env bash
# Phase 1 TC · traj_slope — Шаг 5 (CLEAN): чистка под F0 (убраны шумные FL-группы)
# s4_clean=18ф (rk2 минус prediction_proxy/smart_money/ichimoku/macd_extended/momentum)
# d5_clean=20ф (rk минус те же)
ROOT=/root/freqtrade-ai; CFGDIR=$ROOT/configs/tcpts1; LOGDIR=$ROOT/runs/tcpts1
SUM=$LOGDIR/SUMMARY_CLEAN.txt; TR=20250101-20260101; PAR=${1:-2}
mkdir -p "$LOGDIR"; : > "$SUM"
echo "tcpts1_CLEAN start: $(date -u)  PAR=$PAR" | tee -a "$SUM"
CFGS=("$CFGDIR/config_tcpts1_s4_clean_bt.json" "$CFGDIR/config_tcpts1_d5_clean_bt.json")
run_one() {
  local CFG="$1"; local IDENT; IDENT=$(basename "$CFG" | sed 's/^config_//; s/_bt.json$//')
  local LOG="$LOGDIR/cl_${IDENT}.log"
  echo ">>> START $IDENT  $(date -u +%H:%M:%S)" | tee -a "$SUM"
  docker compose -f "$ROOT/docker-compose.yml" run --rm freqtrade-freqai backtesting \
    --config "user_data/configs/tcpts1/$(basename "$CFG")" \
    --strategy PPRFreqAI_1h_ATR_v23_dtfl --freqaimodel XGBoostRegressorMultiTarget \
    --timerange "$TR" --export trades --cache none > "$LOG" 2>&1
  if grep -qE 'Fatal exception|Traceback|No space' "$LOG"; then
    echo "    ERROR $IDENT — $(grep -m1 -E 'raised exception|Error|No space' "$LOG" | cut -c1-110)" | tee -a "$SUM"
  else
    echo "    DONE  $IDENT  [$(grep -oE 'Training model on [0-9]+ features' "$LOG" | head -1)]  $(date -u +%H:%M:%S)" | tee -a "$SUM"
  fi
}
export -f run_one; export ROOT LOGDIR SUM TR
printf '%s\n' "${CFGS[@]}" | xargs -P "$PAR" -I {} bash -c 'run_one "$@"' _ {}
echo "CLEAN runs DONE: $(date -u)" | tee -a "$SUM"
echo "" | tee -a "$SUM"; echo "=== IC ===" | tee -a "$SUM"
for CFG in "${CFGS[@]}"; do
  IDENT=$(basename "$CFG" | sed 's/^config_//; s/_bt.json$//')
  [ -d "$ROOT/models/$IDENT" ] || continue
  echo ">>> $IDENT" | tee -a "$SUM"
  for TAG in validation-ic validation-ic-t1; do
    docker run --rm -v "$ROOT/models":/mnt/models -v "$ROOT/user_data/scripts":/scripts \
      --entrypoint python3 freqtrade-ai-freqtrade-freqai:latest \
      /scripts/ic_battery_score.py "/mnt/models/$IDENT" "$TAG" 2>/dev/null \
      | grep -E "median LAST|по парам" | tee -a "$SUM"
  done
done
echo "" | tee -a "$SUM"
echo "=== КОНТЕКСТ: S4 rk2=0.093 D5 rk=0.116 | F0 s4=0.128 d5=0.131/0.160 | shuffle=0.008 ===" | tee -a "$SUM"
echo "tcpts1_CLEAN ALL DONE: $(date -u)" | tee -a "$SUM"
