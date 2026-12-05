#!/bin/bash
# Трек ZEC, шаг 2 (10.09.2026): EmV-модификации (батч z2e, W8, 6 лет) → голова slveto с ETH-набором
# и свипом горизонта метки (батч z2m, W5, IS-годы). Версия без трейлов: e5/20 3/6, барьеры 36/24/12.
# Запуск: cd /root/freqtrade-ai && (setsid nohup bash zec_step2.sh > runs/zec_step2.log 2>&1 &)
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
cd $B
log () { echo "[$(date -u +%F' '%T)] $*"; }
py () {
  docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/runs:/freqtrade/runs \
    -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG "$@" 2>&1 | grep -v Warning
}
for q in run_queue_z2e.tsv run_queue_z2m.tsv; do [ -s $q ] || { log "нет очереди $q — стоп"; exit 1; }; done
for q in run_queue_z2e.tsv run_queue_z2m.tsv; do
  n=0; for c in $(cut -f2 $q); do [ -f configs/pairs/$c.json ] && n=$((n+1)); done
  log "$q: $(wc -l < $q) конфигов, json на месте: $n"
  [ "$n" -eq "$(wc -l < $q)" ] || { log "не все json на месте — стоп"; exit 1; }
done
runbatch () {
  while pgrep -f "bash orchestrator_xfc.sh" > /dev/null || pgrep -f "bash orchestrator_m2h.sh" > /dev/null; do sleep 60; done
  rm -f runs/$1/done.flag
  DETAIL=1h WORKERS=$3 YEARS="$4" setsid nohup bash orchestrator_m2h.sh $1 $2 > runs/$1_nohup.log 2>&1 &
  sleep 15; log "батч $1: $(head -1 runs/$1/_progress.log)"
  while [ ! -f runs/$1/done.flag ]; do sleep 60; done
  log "батч $1 завершён: $(tail -1 runs/$1/_progress.log)"
}
runbatch z2e run_queue_z2e.tsv 8 "2021 2022 2023 2024 2025 2026"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch z2e > runs/z2e_report.txt; tail -2 runs/z2e_report.txt
runbatch z2m run_queue_z2m.tsv 5 "2022 2023 2024 2025"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch z2m > runs/z2m_report.txt; tail -2 runs/z2m_report.txt
log "ZEC ШАГ 2 ЗАВЕРШЁН"
echo ZEC_STEP2_DONE > runs/zec_step2.done
