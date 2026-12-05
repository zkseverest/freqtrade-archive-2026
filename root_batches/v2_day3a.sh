#!/bin/bash
# Фабрика v2, день 3 (09.09.2026, решения пользователя): палитра сайзинга v2s (W8, 6 лет) → оценка →
# сиды 44/46 для 10 ML-узлов с гейтом v2ms2 (W5, IS-годы) → сводка. Ждёт окончания текущих батчей (v2mo) и чужих.
# Запуск: cd /root/freqtrade-ai && (setsid nohup bash v2_day3a.sh > runs/v2_day3a.log 2>&1 &)
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
cd $B
log () { echo "[$(date -u +%F' '%T)] $*"; }
py () {
  docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/runs:/freqtrade/runs \
    -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG "$@" 2>&1 | grep -v Warning
}
[ -s run_queue_v2s.tsv ] || { log "нет очереди run_queue_v2s.tsv — стоп"; exit 1; }
[ -s run_queue_v2ms2.tsv ] || { log "нет очереди run_queue_v2ms2.tsv — стоп"; exit 1; }
for f in _m2h_batch_report.py _m2h_v2l1_eval.py; do [ -f analytics/runs/$f ] || { log "нет $f — стоп"; exit 1; }; done
waitfree () {
  while pgrep -f "bash orchestrator_xfc.sh" > /dev/null || pgrep -f "bash orchestrator_m2h.sh" > /dev/null; do sleep 60; done
}
runbatch () {   # батч очередь воркеры годы
  waitfree
  rm -f runs/$1/done.flag
  DETAIL=1h WORKERS=$3 YEARS="$4" setsid nohup bash orchestrator_m2h.sh $1 $2 > runs/$1_nohup.log 2>&1 &
  sleep 15; log "батч $1: $(head -1 runs/$1/_progress.log)"
  while [ ! -f runs/$1/done.flag ]; do sleep 120; done
  log "батч $1 завершён: $(tail -1 runs/$1/_progress.log)"
}
log "ожидание свободного VPS-2; очередь v2s $(wc -l < run_queue_v2s.tsv), v2ms2 $(wc -l < run_queue_v2ms2.tsv)"
runbatch v2s run_queue_v2s.tsv 8 "2021 2022 2023 2024 2025 2026"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch v2s > runs/v2s_report.txt; tail -2 runs/v2s_report.txt
py /freqtrade/analytics/runs/_m2h_v2l1_eval.py --batch v2s --prefix v2s --lines-dir /freqtrade/analytics/runs/m2h/v2_lines_s > runs/v2s_eval.txt; head -3 runs/v2s_eval.txt
runbatch v2ms2 run_queue_v2ms2.tsv 5 "2022 2023 2024 2025"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch v2ms2 > runs/v2ms2_report.txt; tail -2 runs/v2ms2_report.txt
log "ДЕНЬ 3a ЗАВЕРШЁН"
echo DAY3A_DONE > runs/v2_day3a.done
