#!/usr/bin/env bash
# Phase 1 TC · traj_slope — Шаг 3 RK: +ret_kurt_168 на S4 и D5
# s4_fc23_rk = fc23(23ф) + ret_kurt_168 = 24ф
# d5_fc27_rk = fc27(27ф) + ret_kurt_168 = 28ф
#
# Запуск: tmux new-session -d -s tcpts1rk '/root/freqtrade-ai/runs/run_tcpts1_rk.sh [PAR]'
# Логи:   /root/freqtrade-ai/runs/tcpts1/rk_<ident>.log
# Сводка: /root/freqtrade-ai/runs/tcpts1/SUMMARY_RK.txt

ROOT=/root/freqtrade-ai
CFGDIR=$ROOT/configs/tcpts1
LOGDIR=$ROOT/runs/tcpts1
SUM=$LOGDIR/SUMMARY_RK.txt
TR=20250101-20260101
PAR=${1:-2}

mkdir -p "$LOGDIR"
: > "$SUM"
echo "tcpts1_RK (Шаг 3 ret_kurt_168) start: $(date -u)  PAR=$PAR" | tee -a "$SUM"

RK_CFGS=(
  "$CFGDIR/config_tcpts1_s4_fc23_rk_bt.json"
  "$CFGDIR/config_tcpts1_d5_fc27_rk_bt.json"
)

run_one() {
  local CFG="$1"
  local IDENT; IDENT=$(basename "$CFG" | sed 's/^config_//; s/_bt.json$//')
  local LOG="$LOGDIR/rk_${IDENT}.log"
  echo ">>> START $IDENT  $(date -u +%H:%M:%S)" | tee -a "$SUM"
  docker compose -f "$ROOT/docker-compose.yml" run --rm freqtrade-freqai backtesting \
    --config "user_data/configs/tcpts1/$(basename "$CFG")" \
    --strategy PPRFreqAI_1h_ATR_v23_dtfl --freqaimodel XGBoostRegressorMultiTarget \
    --timerange "$TR" --export trades --cache none > "$LOG" 2>&1
  if grep -qE 'Fatal exception|Traceback|OperationalException' "$LOG"; then
    echo "    ERROR $IDENT — $(grep -m1 -E 'Error|Exception' "$LOG" | cut -c1-120)" | tee -a "$SUM"
  else
    local C; C=$(grep -oE "Calmar[^|]*\|[^|]*" "$LOG" | tail -1)
    local P; P=$(grep -oE "Total profit %[^|]*\|[^|]*" "$LOG" | tail -1)
    echo "    DONE  $IDENT  $C  $P  $(date -u +%H:%M:%S)" | tee -a "$SUM"
  fi
}
export -f run_one; export ROOT LOGDIR SUM TR

printf '%s\n' "${RK_CFGS[@]}" | xargs -P "$PAR" -I {} bash -c 'run_one "$@"' _ {}
echo "RK runs DONE: $(date -u)" | tee -a "$SUM"

echo "" | tee -a "$SUM"
echo "=== IC: t0=traj_slope | t1=regime_persistence ===" | tee -a "$SUM"
for CFG in "${RK_CFGS[@]}"; do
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
echo "F0 репер (generic hybrid):  S4 t0≈0.131; D5 t0≈0.131 t1≈0.160" | tee -a "$SUM"
echo "s4_fc23 (baseline):         t0=0.074" | tee -a "$SUM"
echo "d5_fc27 (baseline):         t0=0.079  t1=0.266" | tee -a "$SUM"
echo "Shuffle пол:                t0≈0.008" | tee -a "$SUM"
echo "" | tee -a "$SUM"
echo "tcpts1_RK ALL DONE: $(date -u)" | tee -a "$SUM"
