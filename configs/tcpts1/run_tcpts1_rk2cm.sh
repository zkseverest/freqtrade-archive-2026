#!/usr/bin/env bash
# Phase 1 TC · traj_slope — RK2 (F0 strategy_metrics-тройка) + CM (corr, исправлен)
# Цель: закрыть разрыв fc23=0.074 → F0=0.131 через strategy_metrics, проверить corr вторично.
#
# RK2: fc-база + ret_kurt_168 + ret_skew_168 + win_rate_168 (вся F0-тройка)
#   s4_fc23_rk2 = 26ф | d5_fc27_rk2 = 30ф
# CM (исправлен — убран дубль _add_corr_features): нативная FreqAI corr-экспансия
#   s4_fc23_cm = 29ф | d5_fc27_cm = 33ф
#
# Запуск: tmux new-session -d -s rk2cm '/root/freqtrade-ai/runs/run_tcpts1_rk2cm.sh [PAR]'
# Сводка: /root/freqtrade-ai/runs/tcpts1/SUMMARY_RK2CM.txt

ROOT=/root/freqtrade-ai
CFGDIR=$ROOT/configs/tcpts1
LOGDIR=$ROOT/runs/tcpts1
SUM=$LOGDIR/SUMMARY_RK2CM.txt
TR=20250101-20260101
PAR=${1:-3}

mkdir -p "$LOGDIR"
: > "$SUM"
echo "tcpts1_RK2+CM start: $(date -u)  PAR=$PAR" | tee -a "$SUM"

CFGS=(
  "$CFGDIR/config_tcpts1_s4_fc23_rk2_bt.json"
  "$CFGDIR/config_tcpts1_d5_fc27_rk2_bt.json"
  "$CFGDIR/config_tcpts1_s4_fc23_cm_bt.json"
  "$CFGDIR/config_tcpts1_d5_fc27_cm_bt.json"
)

run_one() {
  local CFG="$1"
  local IDENT; IDENT=$(basename "$CFG" | sed 's/^config_//; s/_bt.json$//')
  local LOG="$LOGDIR/r2_${IDENT}.log"
  echo ">>> START $IDENT  $(date -u +%H:%M:%S)" | tee -a "$SUM"
  docker compose -f "$ROOT/docker-compose.yml" run --rm freqtrade-freqai backtesting \
    --config "user_data/configs/tcpts1/$(basename "$CFG")" \
    --strategy PPRFreqAI_1h_ATR_v23_dtfl --freqaimodel XGBoostRegressorMultiTarget \
    --timerange "$TR" --export trades --cache none > "$LOG" 2>&1
  if grep -qE 'Fatal exception|Traceback|OperationalException' "$LOG"; then
    echo "    ERROR $IDENT — $(grep -m1 -E 'raised exception|Error|Exception' "$LOG" | cut -c1-110)" | tee -a "$SUM"
  else
    local NF; NF=$(grep -oE 'Training model on [0-9]+ features' "$LOG" | head -1)
    echo "    DONE  $IDENT  [$NF]  $(date -u +%H:%M:%S)" | tee -a "$SUM"
  fi
}
export -f run_one; export ROOT LOGDIR SUM TR

printf '%s\n' "${CFGS[@]}" | xargs -P "$PAR" -I {} bash -c 'run_one "$@"' _ {}
echo "RK2+CM runs DONE: $(date -u)" | tee -a "$SUM"

echo "" | tee -a "$SUM"
echo "=== IC: t0=traj_slope | t1=regime_persistence ===" | tee -a "$SUM"
for CFG in "${CFGS[@]}"; do
  IDENT=$(basename "$CFG" | sed 's/^config_//; s/_bt.json$//')
  [ -d "$ROOT/models/$IDENT" ] || continue
  echo ">>> $IDENT" | tee -a "$SUM"
  for TAG in validation-ic validation-ic-t1; do
    docker run --rm \
      -v "$ROOT/models":/mnt/models \
      -v "$ROOT/user_data/scripts":/scripts \
      --entrypoint python3 freqtrade-ai-freqtrade-freqai:latest \
      /scripts/ic_battery_score.py "/mnt/models/$IDENT" "$TAG" 2>/dev/null \
      | grep -E "IC-тег|median LAST|negative" | tee -a "$SUM"
  done
done

echo "" | tee -a "$SUM"
echo "=== КОНТЕКСТ ===" | tee -a "$SUM"
echo "F0 репер (hybrid, 34ф):     S4 t0≈0.131; D5 t0≈0.131 t1≈0.160" | tee -a "$SUM"
echo "s4_fc23 (baseline):         t0=0.074" | tee -a "$SUM"
echo "d5_fc27 (baseline):         t0=0.079  t1=0.266" | tee -a "$SUM"
echo "s4_fc23_rk (+kurt):         t0=0.078" | tee -a "$SUM"
echo "d5_fc27_rk (+kurt):         t0=0.116  t1=0.270  ← лучший D5" | tee -a "$SUM"
echo "Shuffle пол:                t0≈0.008  t1≈−0.006" | tee -a "$SUM"
echo "" | tee -a "$SUM"
echo "tcpts1_RK2+CM ALL DONE: $(date -u)" | tee -a "$SUM"
