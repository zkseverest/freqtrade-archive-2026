#!/bin/bash
# MACross-2H — ночная фабрика по 31 паре (15.09.2026). Запуск на VPS-2:
#   setsid nohup bash analytics/runs/_fnight.sh > runs/fnight.nohup 2>&1 &
# Фазы: 0 FL-конфиги → 1 отбор стоп-наборов (Feature Lab, 31 пара) → 2 ML-конфиги → ждать z15 →
#        3 батч fn1 (6 ML-конструкций × 31 пара) → 4 сводка → 5 детекторы состояния S для 6 пар →
#        6 батч fn2 (гейт S 35 % на базе / базе+интра / sv50i) → 7 сводка. Флаг конца: runs/fnight.done
set -u
cd /root/freqtrade-ai || exit 1
IMG=freqtrade-ai-freqtrade-freqai:latest
LOG=runs/fnight.log
mkdir -p runs analytics/runs/m2h/fnight configs/regime2h_state
chmod -R a+rwX analytics/runs/m2h/fnight configs/regime2h_state analytics/feature_lab/configs 2>/dev/null
log() { echo "[$(date -u +%d.%m\ %H:%M:%S)] $*" | tee -a "$LOG"; }
GEN="docker run --rm -v /root/freqtrade-ai/analytics:/freqtrade/analytics -v /root/freqtrade-ai/configs:/freqtrade/configs -v /root/freqtrade-ai/data:/freqtrade/data --entrypoint python $IMG /freqtrade/analytics/runs/_m2h_fnight_gen.py"
LAB="docker run --rm --cpus=2 -v /root/freqtrade-ai/analytics:/home/dev/trade/analytics -v /root/freqtrade-ai/data:/home/dev/trade/user-data-ai/data -v /root/freqtrade-ai/configs:/home/dev/trade/user-data-ai/configs -e PYTHONPATH=/home/dev/trade/analytics:/home/dev/trade:/home/dev/trade/analytics/runs -w /home/dev/trade/analytics"
REP="docker run --rm -v /root/freqtrade-ai/analytics:/freqtrade/analytics -v /root/freqtrade-ai/runs:/freqtrade/runs -v /root/freqtrade-ai/configs:/freqtrade/configs --entrypoint python $IMG"
workers() { if pgrep -f 'orchestrator_xf[c]' >/dev/null; then echo 2; else echo 5; fi; }

log "=== НОЧНАЯ ФАБРИКА: старт ==="
# 0. FL-конфиги
$GEN --mode fl --write 2>&1 | grep -v Warning | tee -a "$LOG"
LIST=analytics/runs/m2h/fnight/fn_fl_list.tsv
[ -s "$LIST" ] || { log "СТОП: пустой список FL"; exit 1; }
# 1. отбор наборов
while IFS=$'\t' read -r pair yaml cross; do
  [ -z "$pair" ] && continue
  log "FL $pair ($cross)"
  $LAB -e MA_CROSS_PRIMARY="$cross" --entrypoint bash $IMG -c "pip install --user -q seaborn >/dev/null 2>&1; python -m feature_lab.cli run --config $yaml" \
    > "runs/fnight_fl_${pair}.log" 2>&1 || log "FL $pair ОШИБКА (см. runs/fnight_fl_${pair}.log)"
done < "$LIST"
# 2. ML-конфиги
$GEN --mode ml --write 2>&1 | grep -v Warning | tee -a "$LOG"
cp analytics/runs/m2h/fnight/run_queue_fn1.tsv run_queue_fn1.tsv
[ -s run_queue_fn1.tsv ] || { log "СТОП: пустая очередь fn1"; exit 1; }
# 3. ждать z15, батч fn1
while [ ! -f runs/z15/done.flag ]; do sleep 60; done
W=$(workers); log "fn1: старт, $(wc -l < run_queue_fn1.tsv) конфигов, W=$W"
WARMUP=6 DETAIL=1h WORKERS=$W YEARS="2022 2023 2024 2025 2026" bash orchestrator_m2h.sh fn1 run_queue_fn1.tsv > runs/fn1.nohup 2>&1
log "fn1: завершён ($(tail -1 runs/fn1/_progress.log))"
# 4. сводка fn1
$REP /freqtrade/analytics/runs/_m2h_batch_report.py --batch fn1 2>&1 | grep -v Warning | tail -2 | tee -a "$LOG"
$REP /freqtrade/analytics/runs/_m2h_fnight_report.py --batch fn1 2>&1 | grep -v Warning > analytics/runs/m2h/fnight/fn1_summary.txt
log "fn1: сводка analytics/runs/m2h/fnight/fn1_summary.txt"
# 5. детекторы состояния S для пар «болезни 2023»
for pair in SUSHI QTUM XRP 1000SHIB BCH BTC; do
  cross=$(awk -F'\t' -v p="$pair" '$1==p{print $3}' "$LIST")
  [ -z "$cross" ] && { log "state $pair: креста нет — пропуск"; continue; }
  OUT=/home/dev/trade/analytics/runs/m2h/zec_state_$pair
  mkdir -p "analytics/runs/m2h/zec_state_$pair/detector"; chmod -R a+rwX "analytics/runs/m2h/zec_state_$pair"
  log "state $pair: драйвер этапов 1+3"
  docker run --rm --cpus=4 -v /root/freqtrade-ai/analytics:/home/dev/trade/analytics -v /root/freqtrade-ai/data:/home/dev/trade/user-data-ai/data \
    -e PYTHONPATH=/home/dev/trade/analytics:/home/dev/trade -e MA_CROSS_PRIMARY="$cross" -e FL_N_JOBS=4 -w /home/dev/trade/analytics \
    --entrypoint python $IMG runs/_m2h_zec_state_ml.py --pair "$pair" --horizon 36 --out "$OUT" > "runs/fnight_state_${pair}.log" 2>&1 \
    || { log "state $pair: драйвер ОШИБКА"; continue; }
  log "state $pair: детектор"
  $LAB -e MA_CROSS_PRIMARY="$cross" --entrypoint python $IMG runs/_m2h_state_detector.py --pair "$pair" --horizon 36 --target class_s \
    --calib cross --tag ac --placebo 0 --cross "$cross" --selected-dir "$OUT" --out "$OUT/detector" > "runs/fnight_det_${pair}.log" 2>&1 \
    || log "state $pair: детектор ОШИБКА"
done
# 6. батч fn2
$GEN --mode state --write 2>&1 | grep -v Warning | tee -a "$LOG"
cp analytics/runs/m2h/fnight/run_queue_fn2.tsv run_queue_fn2.tsv 2>/dev/null
if [ -s run_queue_fn2.tsv ]; then
  W=$(workers); log "fn2: старт, $(wc -l < run_queue_fn2.tsv) конфигов, W=$W"
  WARMUP=6 DETAIL=1h WORKERS=$W YEARS="2022 2023 2024 2025 2026" bash orchestrator_m2h.sh fn2 run_queue_fn2.tsv > runs/fn2.nohup 2>&1
  $REP /freqtrade/analytics/runs/_m2h_batch_report.py --batch fn2 2>&1 | grep -v Warning | tail -2 | tee -a "$LOG"
  $REP /freqtrade/analytics/runs/_m2h_fnight_report.py --batch fn1 --batch fn2 2>&1 | grep -v Warning > analytics/runs/m2h/fnight/fn_summary.txt
else
  log "fn2: очередь пуста"
fi
log "=== НОЧНАЯ ФАБРИКА: ЗАВЕРШЕНА ==="
touch runs/fnight.done
