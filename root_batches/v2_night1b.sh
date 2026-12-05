#!/bin/bash
# Фабрика MACross-2H v2 — ночь 1, продолжение (08.09.2026): E4 уже идёт в контейнере → дождаться →
# скрин времени → конфиги линеек (pass 2) → проверки → дождаться чужих батчей (orchestrator_xfc) →
# батч v2l1 → сводка. Запуск: setsid nohup bash v2_night1b.sh > runs/v2_night1b.log 2>&1 &
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
PAIRS20="ATOM,DOT,IOTA,SOL,LINK,XLM,1INCH,1000SHIB,ZEC,EGLD,QTUM,HBAR,NEAR,AVAX,BNB,ADA,DASH,OP,ENJ,AAVE"
cd $B
log () { echo "[$(date -u +%F' '%T)] $*"; }
py () {
  docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/runs:/freqtrade/runs \
    -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG "$@" 2>&1 | grep -v Warning
}
for s in _m2h_v2_lines.py _m2h_time_screen.py _m2h_batch_report.py _m2h_best_table.py _m2h_emv_build.py; do
  [ -f analytics/runs/$s ] || { log "НЕТ СКРИПТА analytics/runs/$s — стоп"; exit 1; }
done

log "ожидание E4 (контейнер _m2h_emv_build), если ещё идёт"
while docker ps --no-trunc --format '{{.Command}}' | grep -q "_m2h_emv_build"; do sleep 60; done

CFGMAP=$(python3 -c "
import csv; r=[x for x in csv.DictReader(open('analytics/runs/m2h/v2_lines/v2_champions.csv')) if x['champion']!='—']
print(','.join(f\"{x['pair'].lower()}={x['champion']}\" for x in r))")
# досборка детекторов для пар без CSV (E4 мог оборваться вместе с прежним сценарием)
MISSING=$(python3 -c "
import csv, os
r=[x for x in csv.DictReader(open('analytics/runs/m2h/v2_lines/v2_champions.csv')) if x['champion']!='—']
print(','.join(f\"{x['pair'].lower()}={x['champion']}\" for x in r if not os.path.exists(f\"configs/regime2h/{x['pair']}_2h_A_d30_Em_volrank.csv\")))")
if [ -n "$MISSING" ]; then
  log "E4: досборка детекторов для $(echo $MISSING | tr ',' '\n' | wc -l) пар"
  chmod -R 777 user-data-ai/analysis configs/regime2h
  docker run --rm -e TRADE_ROOT=/freqtrade -v $B:/freqtrade --entrypoint python $IMG \
    /freqtrade/analytics/runs/_m2h_emv_build.py --cfg-map "$MISSING" 2>&1 | grep -v Warning >> runs/v2_emv_build.txt
fi
log "E4 готов: детекторов $(ls configs/regime2h/*_2h_A_d30_Em_volrank.csv | wc -l)"
log "скрин времени по сделкам чемпионов"
py /freqtrade/analytics/runs/_m2h_time_screen.py --cfg-map "$CFGMAP" > runs/v2_time_screen.txt; sed -n '/СВОДКА/,$p' runs/v2_time_screen.txt

log "конфиги линеек (pass 2: + EmV, + время)"
py /freqtrade/analytics/runs/_m2h_v2_lines.py --pairs "$PAIRS20" --write > runs/v2_lines_pass2.txt; tail -25 runs/v2_lines_pass2.txt
cp analytics/runs/m2h/v2_lines/run_queue_v2l.tsv run_queue_v2l1.tsv
N=$(grep -c . run_queue_v2l1.tsv)
[ "$N" -gt 100 ] || { log "ОЧЕРЕДЬ ПУСТА/КОРОТКА ($N) — стоп"; exit 1; }
log "очередь v2l1: $N конфигов"

log "ожидание чужих батчей (orchestrator_xfc.sh)"
while pgrep -f "bash orchestrator_xfc.sh" > /dev/null; do sleep 120; done
log "чужих батчей нет — старт v2l1"
rm -rf runs/v2l1
DETAIL=1h WORKERS=4 YEARS="2021 2022 2023 2024 2025 2026" setsid nohup bash orchestrator_m2h.sh v2l1 run_queue_v2l1.tsv > runs/v2l1_nohup.log 2>&1 &
sleep 10; log "батч v2l1: $(head -1 runs/v2l1/_progress.log)"
while [ ! -f runs/v2l1/done.flag ]; do sleep 300; done
log "батч v2l1 завершён: $(tail -1 runs/v2l1/_progress.log)"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch v2l1 > runs/v2l1_report.txt; tail -4 runs/v2l1_report.txt
log "НОЧЬ 1 ЗАВЕРШЕНА"
echo NIGHT1_DONE > runs/v2_night1.done
