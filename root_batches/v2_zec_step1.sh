#!/bin/bash
# Трек ZEC, шаг 1 (задание пользователя 09.09.2026): батч z1 после дня 3a (палитра v2s + сиды v2ms2).
# 30 конфигов × 6 лет = 180 прогонов, W8. Затем сводка и оценка против прежней базы ZEC (705 / 0.73).
# Запуск: cd /root/freqtrade-ai && (setsid nohup bash v2_zec_step1.sh > runs/v2_zec_step1.log 2>&1 &)
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
cd $B
log () { echo "[$(date -u +%F' '%T)] $*"; }
py () {
  docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/runs:/freqtrade/runs \
    -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG "$@" 2>&1 | grep -v Warning
}
[ -s run_queue_z1.tsv ] || { log "нет очереди run_queue_z1.tsv — стоп"; exit 1; }
nj=0; for c in $(cut -f2 run_queue_z1.tsv); do [ -f configs/pairs/$c.json ] && nj=$((nj+1)); done
log "очередь z1: $(wc -l < run_queue_z1.tsv) конфигов, json на месте: $nj; ожидание runs/v2_day3a.done"
[ "$nj" -eq "$(wc -l < run_queue_z1.tsv)" ] || { log "не все json на месте — стоп"; exit 1; }
while [ ! -f runs/v2_day3a.done ]; do sleep 120; done
while pgrep -f "bash orchestrator_xfc.sh" > /dev/null || pgrep -f "bash orchestrator_m2h.sh" > /dev/null; do sleep 60; done
rm -f runs/z1/done.flag
DETAIL=1h WORKERS=8 YEARS="2021 2022 2023 2024 2025 2026" setsid nohup bash orchestrator_m2h.sh z1 run_queue_z1.tsv > runs/z1_nohup.log 2>&1 &
sleep 15; log "батч z1: $(head -1 runs/z1/_progress.log)"
while [ ! -f runs/z1/done.flag ]; do sleep 120; done
log "батч z1 завершён: $(tail -1 runs/z1/_progress.log)"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch z1 > runs/z1_report.txt; tail -2 runs/z1_report.txt
py /freqtrade/analytics/runs/_m2h_v2l1_eval.py --batch z1 --prefix z1 --lines-dir /freqtrade/analytics/runs/m2h/zec_track > runs/z1_eval.txt; head -3 runs/z1_eval.txt
log "ZEC ШАГ 1 ЗАВЕРШЁН"
echo ZEC_STEP1_DONE > runs/v2_zec_step1.done
