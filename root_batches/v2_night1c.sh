#!/bin/bash
# Фабрика MACross-2H v2 — ночь 1, перезапуск батча v2l1 после чужих батчей (08.09.2026 05:05 UTC).
# Конфиги и очередь run_queue_v2l1.tsv уже готовы (577 конфигов); оркестратор идемпотентен —
# готовые прогоны (txt с "Profit factor") пропускаются. Запуск: setsid nohup bash v2_night1c.sh > runs/v2_night1c.log 2>&1 &
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
cd $B
log () { echo "[$(date -u +%F' '%T)] $*"; }
py () {
  docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/runs:/freqtrade/runs \
    -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG "$@" 2>&1 | grep -v Warning
}
[ -s run_queue_v2l1.tsv ] || { log "нет очереди run_queue_v2l1.tsv — стоп"; exit 1; }
[ -f analytics/runs/_m2h_batch_report.py ] || { log "нет _m2h_batch_report.py — стоп"; exit 1; }
log "ожидание чужих батчей (orchestrator_xfc.sh); готово прогонов v2l1: $(grep -l 'Profit factor' runs/v2l1/m2h/*.txt 2>/dev/null | wc -l)"
while pgrep -f "bash orchestrator_xfc.sh" > /dev/null; do sleep 120; done
log "чужих батчей нет — старт v2l1 (W4, идемпотентно)"
rm -f runs/v2l1/done.flag
DETAIL=1h WORKERS=4 YEARS="2021 2022 2023 2024 2025 2026" setsid nohup bash orchestrator_m2h.sh v2l1 run_queue_v2l1.tsv > runs/v2l1_nohup.log 2>&1 &
sleep 10; log "батч v2l1: $(head -1 runs/v2l1/_progress.log)"
while [ ! -f runs/v2l1/done.flag ]; do sleep 300; done
log "батч v2l1 завершён: $(tail -1 runs/v2l1/_progress.log)"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch v2l1 > runs/v2l1_report.txt; tail -4 runs/v2l1_report.txt
log "НОЧЬ 1 ЗАВЕРШЕНА"
echo NIGHT1_DONE > runs/v2_night1.done
