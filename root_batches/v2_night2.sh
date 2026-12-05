#!/bin/bash
# Фабрика MACross-2H v2 — ночь 2 (08.09.2026): батч v2l2 (линейки 12 пар расширения, W8, 6 лет) →
# сводка/оценка/плацебо → батч v2m (L6 ML, 32 пары × 4 конфига, W5, IS-годы) → сводка/плацебо ML.
# Перед каждым батчем ждёт окончания чужих 4h-батчей (orchestrator_xfc.sh). Оркестратор идемпотентен.
# Запуск: cd /root/freqtrade-ai && (setsid nohup bash v2_night2.sh > runs/v2_night2.log 2>&1 &)
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
cd $B
log () { echo "[$(date -u +%F' '%T)] $*"; }
py () {
  docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/runs:/freqtrade/runs \
    -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG "$@" 2>&1 | grep -v Warning
}
[ -f runs/v2_night2_prep.done ] || { log "нет runs/v2_night2_prep.done — стоп"; exit 1; }
[ -s run_queue_v2l2.tsv ] || { log "нет очереди run_queue_v2l2.tsv — стоп"; exit 1; }
[ -s run_queue_v2m.tsv ] || { log "нет очереди run_queue_v2m.tsv — стоп"; exit 1; }
for f in _m2h_batch_report.py _m2h_v2l1_eval.py _m2h_v2l1_placebo.py _m2h_ml_placebo.py; do
  [ -f analytics/runs/$f ] || { log "нет analytics/runs/$f — стоп"; exit 1; }
done
waitfree () {
  local n=0
  while pgrep -f "bash orchestrator_xfc.sh" > /dev/null; do [ $n -eq 0 ] && log "ожидание чужих батчей (orchestrator_xfc.sh)"; n=1; sleep 120; done
}
runbatch () {   # батч очередь воркеры годы
  waitfree
  rm -f runs/$1/done.flag
  DETAIL=1h WORKERS=$3 YEARS="$4" setsid nohup bash orchestrator_m2h.sh $1 $2 > runs/$1_nohup.log 2>&1 &
  sleep 15; log "батч $1: $(head -1 runs/$1/_progress.log)"
  while [ ! -f runs/$1/done.flag ]; do sleep 300; done
  log "батч $1 завершён: $(tail -1 runs/$1/_progress.log)"
}

runbatch v2l2 run_queue_v2l2.tsv 8 "2021 2022 2023 2024 2025 2026"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch v2l2 > runs/v2l2_report.txt; tail -3 runs/v2l2_report.txt
py /freqtrade/analytics/runs/_m2h_v2l1_eval.py --batch v2l2 --lines-dir /freqtrade/analytics/runs/m2h/v2_lines_ext > runs/v2l2_eval.txt; head -8 runs/v2l2_eval.txt
py /freqtrade/analytics/runs/_m2h_v2l1_placebo.py --batch v2l2 --lines-dir /freqtrade/analytics/runs/m2h/v2_lines_ext > runs/v2l2_placebo.txt; head -3 runs/v2l2_placebo.txt

runbatch v2m run_queue_v2m.tsv 5 "2022 2023 2024 2025"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch v2m > runs/v2m_report.txt; tail -3 runs/v2m_report.txt
PAIRS32=$(cut -f1 run_queue_v2m.tsv | sort -u | tr 'A-Z' 'a-z' | paste -sd,)
py /freqtrade/analytics/runs/_m2h_ml_placebo.py --ctrl "v2m_{pair}_none" --points "v2m_{pair}_{node}" \
  --pairs "$PAIRS32" --nodes slvA,slvE,scA --out /freqtrade/analytics/runs/m2h/v2_lines --name v2m_placebo > runs/v2m_placebo.txt
tail -5 runs/v2m_placebo.txt
log "НОЧЬ 2 ЗАВЕРШЕНА"
echo NIGHT2_DONE > runs/v2_night2.done
