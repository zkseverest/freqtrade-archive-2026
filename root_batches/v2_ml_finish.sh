#!/bin/bash
# Фабрика v2 — дочёт ML-батча v2m после дедлайна 12 ч (09.09.2026): ждёт окончания блока ZEC (runs/v2_zec.done),
# затем идемпотентно догоняет недостающие прогоны v2m (W5, IS-годы) и пересчитывает сводку и плацебо ML.
# Запуск: cd /root/freqtrade-ai && (setsid nohup bash v2_ml_finish.sh > runs/v2_ml_finish.log 2>&1 &)
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
cd $B
log () { echo "[$(date -u +%F' '%T)] $*"; }
py () {
  docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/runs:/freqtrade/runs \
    -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG "$@" 2>&1 | grep -v Warning
}
missing () {   # число конфигов v2m с < 4 готовыми годами (OP/ARPA 2022 без данных считаются готовыми по 3)
  local n=0
  for c in $(cut -f2 run_queue_v2m.tsv); do
    local k=$(grep -l "Profit factor" runs/v2m/${c}_*.txt 2>/dev/null | wc -l)
    case $c in m2h/v2m_op_*|m2h/v2m_arpa_*) [ $k -lt 3 ] && n=$((n+1));; *) [ $k -lt 4 ] && n=$((n+1));; esac
  done
  echo $n
}
log "ожидание runs/v2_zec.done; недостающих ML-конфигов сейчас: $(missing)"
while [ ! -f runs/v2_zec.done ]; do sleep 300; done
while pgrep -f "bash orchestrator_xfc.sh" > /dev/null; do sleep 120; done
while pgrep -f "bash orchestrator_m2h.sh" > /dev/null; do sleep 120; done
m=$(missing)
if [ "$m" -gt 0 ]; then
  log "дочёт v2m: недостающих конфигов $m — идемпотентный перезапуск (W5)"
  rm -f runs/v2m/done.flag
  DETAIL=1h WORKERS=5 YEARS="2022 2023 2024 2025" setsid nohup bash orchestrator_m2h.sh v2m run_queue_v2m.tsv > runs/v2m_nohup2.log 2>&1 &
  sleep 15; log "батч v2m: $(head -1 runs/v2m/_progress.log)"
  while [ ! -f runs/v2m/done.flag ]; do sleep 300; done
  log "батч v2m завершён: $(tail -1 runs/v2m/_progress.log); недостающих: $(missing)"
else
  log "v2m полный — дочёт не нужен"
fi
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch v2m > runs/v2m_report.txt; tail -3 runs/v2m_report.txt
PAIRS32=$(cut -f1 run_queue_v2m.tsv | sort -u | tr 'A-Z' 'a-z' | paste -sd,)
py /freqtrade/analytics/runs/_m2h_ml_placebo.py --ctrl "v2m_{pair}_none" --points "v2m_{pair}_{node}" \
  --pairs "$PAIRS32" --nodes slvA,slvE,scA --out /freqtrade/analytics/runs/m2h/v2_lines --name v2m_placebo > runs/v2m_placebo.txt
tail -5 runs/v2m_placebo.txt
log "ДОЧЁТ ML ЗАВЕРШЁН"
echo ML_FINISH_DONE > runs/v2m_finish.done
