#!/bin/bash
# Фабрика MACross-2H v2 — ночь 1 (07.09.2026): после этапа 1 (батч v2b) → чемпионы 20 базовых пар →
# детекторы EmV (E4) → скрин времени → конфиги линеек L1–L5 → батч v2l1 → сводка. Запуск на VPS-2:
#   setsid nohup bash v2_night1.sh > runs/v2_night1.log 2>&1 &
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
PAIRS20="ATOM,DOT,IOTA,SOL,LINK,XLM,1INCH,1000SHIB,ZEC,EGLD,QTUM,HBAR,NEAR,AVAX,BNB,ADA,DASH,OP,ENJ,AAVE"
cd $B
log () { echo "[$(date -u +%F' '%T)] $*"; }
py () {  # запуск скрипта analytics/runs в docker: analytics, configs, runs, backtest_results примонтированы
  docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/runs:/freqtrade/runs \
    -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG "$@" 2>&1 | grep -v Warning
}

log "ожидание этапа 1 (runs/v2b/done.flag)"
while [ ! -f runs/v2b/done.flag ]; do sleep 120; done
log "этап 1 завершён: $(tail -1 runs/v2b/_progress.log)"

log "сводка этапа 1"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch v2b > runs/v2b_report.txt; tail -3 runs/v2b_report.txt

log "чемпионы и конфиги линеек (первый проход, без EmV/времени)"
py /freqtrade/analytics/runs/_m2h_v2_lines.py --pairs "$PAIRS20" --write > runs/v2_lines_pass1.txt; tail -25 runs/v2_lines_pass1.txt

CFGMAP=$(python3 -c "
import csv; r=[x for x in csv.DictReader(open('analytics/runs/m2h/v2_lines/v2_champions.csv')) if x['champion']!='—']
print(','.join(f\"{x['pair'].lower()}={x['champion']}\" for x in r))")
log "E4: детекторы EmV для $(echo $CFGMAP | tr ',' '\n' | wc -l) пар"
mkdir -p user-data-ai/analysis/emv2h configs/regime2h && chmod -R 777 user-data-ai/analysis configs/regime2h
docker run --rm -e TRADE_ROOT=/freqtrade -v $B:/freqtrade --entrypoint python $IMG \
  /freqtrade/analytics/runs/_m2h_emv_build.py --cfg-map "$CFGMAP" 2>&1 | grep -v Warning > runs/v2_emv_build.txt
tail -25 runs/v2_emv_build.txt

log "скрин времени по сделкам чемпионов"
py /freqtrade/analytics/runs/_m2h_time_screen.py --cfg-map "$CFGMAP" > runs/v2_time_screen.txt; sed -n '/СВОДКА/,$p' runs/v2_time_screen.txt

log "конфиги линеек (второй проход: + EmV, + время)"
py /freqtrade/analytics/runs/_m2h_v2_lines.py --pairs "$PAIRS20" --write > runs/v2_lines_pass2.txt; tail -25 runs/v2_lines_pass2.txt
cp analytics/runs/m2h/v2_lines/run_queue_v2l.tsv run_queue_v2l1.tsv
log "очередь v2l1: $(wc -l < run_queue_v2l1.tsv) конфигов"

rm -rf runs/v2l1
DETAIL=1h WORKERS=4 YEARS="2021 2022 2023 2024 2025 2026" setsid nohup bash orchestrator_m2h.sh v2l1 run_queue_v2l1.tsv > runs/v2l1_nohup.log 2>&1 &
sleep 5; log "батч v2l1 запущен: $(head -1 runs/v2l1/_progress.log)"
while [ ! -f runs/v2l1/done.flag ]; do sleep 300; done
log "батч v2l1 завершён: $(tail -1 runs/v2l1/_progress.log)"
py /freqtrade/analytics/runs/_m2h_batch_report.py --batch v2l1 > runs/v2l1_report.txt; tail -4 runs/v2l1_report.txt
log "НОЧЬ 1 ЗАВЕРШЕНА"
echo NIGHT1_DONE > runs/v2_night1.done
