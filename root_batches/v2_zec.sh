#!/bin/bash
# Блок ZEC (запрос пользователя 08.09.2026, журнал §26.3.1): после ночи 2 — батч v2z (W8, 6 лет) →
# сводка → оценка (гейт/К1/К2 против базы v2b_zec_r1) → плацебо. Оркестратор идемпотентен.
# Запуск: cd /root/freqtrade-ai && (setsid nohup bash v2_zec.sh > runs/v2_zec.log 2>&1 &)
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
cd $B
log () { echo "[$(date -u +%F' '%T)] $*"; }
py () {
  docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/runs:/freqtrade/runs \
    -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG "$@" 2>&1 | grep -v Warning
}
[ -s run_queue_v2z.tsv ] || { log "нет очереди run_queue_v2z.tsv — стоп"; exit 1; }
for f in _m2h_batch_report.py _m2h_v2l1_eval.py _m2h_v2l1_placebo.py; do
  [ -f analytics/runs/$f ] || { log "нет analytics/runs/$f — стоп"; exit 1; }
done
nj=0; for c in $(cut -f2 run_queue_v2z.tsv); do [ -f configs/pairs/$c.json ] && nj=$((nj+1)); done
log "очередь v2z: $(wc -l < run_queue_v2z.tsv) конфигов, json на месте: $nj; ожидание runs/v2_night2.done"
while [ ! -f runs/v2_night2.done ]; do sleep 300; done
while pgrep -f "bash orchestrator_xfc.sh" > /dev/null; do sleep 120; done
rm -f runs/v2z/done.flag
DETAIL=1h WORKERS=8 YEARS="2021 2022 2023 2024 2025 2026" setsid nohup bash orchestrator_m2h.sh v2z run_queue_v2z.tsv > runs/v2z_nohup.log 2>&1 &
sleep 15; log "батч v2z: $(head -1 runs/v2z/_progress.log)"
while [ ! -f runs/v2z/done.flag ]; do sleep 120; done
log "батч v2z завершён: $(tail -1 runs/v2z/_progress.log)"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch v2z > runs/v2z_report.txt; tail -3 runs/v2z_report.txt
py /freqtrade/analytics/runs/_m2h_v2l1_eval.py --batch v2z --lines-dir /freqtrade/analytics/runs/m2h/v2_lines_zec > runs/v2z_eval.txt; head -8 runs/v2z_eval.txt
py /freqtrade/analytics/runs/_m2h_v2l1_placebo.py --batch v2z --lines-dir /freqtrade/analytics/runs/m2h/v2_lines_zec > runs/v2z_placebo.txt; head -3 runs/v2z_placebo.txt
log "БЛОК ZEC ЗАВЕРШЁН"
echo ZEC_DONE > runs/v2_zec.done
