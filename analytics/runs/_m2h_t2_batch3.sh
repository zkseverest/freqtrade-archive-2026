#!/bin/bash
# v3 (09.10.2026, бриф §12 / §12.1): WORKERS из окружения (по умолчанию 5 — ML-батчи; базовые батчи — WORKERS=7). Не перезаписывать раннер во время батча.
# v2 (08.10.2026 21:00): + ORCH (выбор оркестратора). ⚠️ Не перезаписывать раннер, пока им идёт батч (bash читает скрипт по смещению) — новые версии только под новым именем.
# Бриф MACross2h_Pairs_Tier2 (08.10.2026) — универсальный раннер батча эшелона 2 (основной движок `strategies_macross2h/`).
#   $1 = тег батча (t2p1, t2g, t2u …), $2 = режим генератора `_m2h_t2_gen.py` (p1, g1b, u2 …; «-» — очередь уже записана),
#   $3 = подкаталог очереди / контролей в analytics/runs/m2h/t2/ (p1, g1b, u2 …).
# Порядок: диск (< 30 ГБ → _s3_offload.sh) → генератор → оркестратор (WARMUP 6, DETAIL 1h, 5 воркеров, одна группа) + доборы до 5 проходов
# (дедлайн 12 ч) → приёмка по логам (прогрев, zip, Traceback; у ML — число обучений «Starting training» на прогон-год: 2022–2025 ≈ 19,
# 2026 ≈ 15 при каденции 30; при 7 днях было 79) → `_m2h_batch_report.py` + `_m2h_pairs_eval.py` → флаг runs/<тег>.done. Лог runs/<тег>.log.
# Запуск: cd /root/freqtrade-ai; setsid nohup bash runs/_m2h_t2_batch.sh t2p1 p1 p1 > runs/t2p1.nohup 2>&1 < /dev/null &
set -u
WORKERS=${WORKERS:-5}   # бриф §12.1: ML-батчи 5, базовые 7
TAG=${1:?тег}; MODE=${2:?режим генератора}; SUB=${3:?подкаталог}
cd /root/freqtrade-ai || exit 1
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
LOG=runs/$TAG.log
log() { echo "[$(date -u +%d.%m\ %H:%M:%S)] $*" | tee -a "$LOG"; }
mkdir -p analytics/runs/m2h/t2/$SUB
chmod -R a+rwX analytics/runs/m2h/t2 analytics/feature_lab/configs analytics/runs/feature_lab configs/pairs/m2h 2>/dev/null
GEN="docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG /freqtrade/analytics/runs/_m2h_t2_gen.py"
REP="docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/runs:/freqtrade/runs -v $B/configs:/freqtrade/configs -v $B/backtest_results:/freqtrade/backtest_results -e PYTHONPATH=/freqtrade/analytics/runs --entrypoint python $IMG"

log "=== $TAG: старт (режим $MODE, подкаталог $SUB) ==="
free_g=$(df -BG /root | tail -1 | awk '{print $4}' | tr -d G)
log "диск: свободно ${free_g} ГБ"
[ "$free_g" -lt 30 ] && { log "свободно < 30 ГБ → _s3_offload.sh"; bash runs/_s3_offload.sh >> "$LOG" 2>&1; log "диск после выгрузки: $(df -h /root | tail -1 | awk '{print $4}')"; }

if [ "$MODE" != "-" ]; then
  # GEN_ARGS — доп. аргументы генератора (например `--pairs AAVE ADA …` для ступени B)
  $GEN --mode $MODE --tag $TAG ${GEN_ARGS:-} --write 2>&1 | grep -v Warning | tee -a "$LOG"
fi
Q=analytics/runs/m2h/t2/$SUB/run_queue_$TAG.tsv
cp $Q run_queue_$TAG.tsv
[ -s run_queue_$TAG.tsv ] || { log "СТОП: пустая очередь"; touch runs/$TAG.done; exit 1; }
NQ=$(wc -l < run_queue_$TAG.tsv)
T0=$(date +%s)
log "$TAG: $NQ конфигов × 5 лет, WARMUP 6, DETAIL 1h, $WORKERS воркеров (ML: $(grep -vc 'base$' run_queue_$TAG.tsv))"
WORKERS=${WORKERS:-5}
ORCH=${ORCH:-orchestrator_m2h.sh}   # оркестратор: основной движок; orchestrator_m2h_t2x.sh — расширенный (_pf), только точки XC / RF фазы 4
log "$TAG: оркестратор $ORCH"
WARMUP=6 DETAIL=1h WORKERS=$WORKERS YEARS="2022 2023 2024 2025 2026" bash $ORCH $TAG run_queue_$TAG.tsv > runs/${TAG}_batch.nohup 2>&1
T1=$(date +%s)
for pass in 1 2 3 4 5; do
  done_n=$(grep -l "Profit factor" runs/$TAG/m2h/*.txt 2>/dev/null | wc -l)
  [ "$done_n" -ge $(( NQ * 5 )) ] && break
  log "$TAG: добор $pass (готово $done_n из $(( NQ * 5 )))"
  WARMUP=6 DETAIL=1h WORKERS=$WORKERS YEARS="2022 2023 2024 2025 2026" bash $ORCH $TAG run_queue_$TAG.tsv > runs/${TAG}_resume$pass.nohup 2>&1
done
ok=$(grep -l 'Profit factor' runs/$TAG/m2h/*.txt | wc -l)
log "$TAG: $ok из $(( NQ * 5 )) с PF; основной проход $(( (T1 - T0) / 60 )) мин; без trade_from (прогрев): $(grep -L 'trade_from=' runs/$TAG/m2h/*.txt | wc -l); без zip: $(for f in runs/$TAG/m2h/*.txt; do b=$(basename $f .txt); [ -f backtest_results/m2h/m2h/$b.zip ] || echo x; done | wc -l); Traceback: $(grep -l Traceback runs/$TAG/m2h/*.txt 2>/dev/null | wc -l); ПРОГРЕВ НЕ ПРИМЕНЁН: $(grep -c 'ПРОГРЕВ НЕ ПРИМЕНЁН' runs/$TAG/_progress.log)"
# приёмка каденции: у ML-прогонов число обучений на прогон-год (2022–2025: 18–20, 2026: 14–16)
nml=0; badcad=0
while IFS=$'\t' read -r grp cfg env model; do
  [ "$model" = "base" ] && continue
  for f in runs/$TAG/${cfg}_*.txt; do
    [ -f "$f" ] || continue
    n=$(grep -c 'Starting training' "$f"); y=${f%.txt}; y=${y##*_}; nml=$((nml + 1))
    if [ "$y" = "2026" ]; then lo=14; hi=16; else lo=18; hi=20; fi
    if [ "$n" -lt $lo ] || [ "$n" -gt $hi ]; then badcad=$((badcad + 1)); echo "  каденция вне нормы: $(basename $f .txt) обучений $n" >> "$LOG"; fi
  done
done < run_queue_$TAG.tsv
log "$TAG: ML-прогонов $nml, с числом обучений вне нормы: $badcad"
$REP /freqtrade/analytics/runs/_m2h_batch_report.py --batch $TAG > runs/${TAG}_report.txt 2>&1
$REP /freqtrade/analytics/runs/_m2h_pairs_eval.py --controls /freqtrade/analytics/runs/m2h/t2/$SUB/controls_$TAG.csv \
  --out /freqtrade/analytics/runs/m2h/t2/$SUB/${TAG}_eval.csv --top 20 > runs/${TAG}_eval.txt 2>&1
log "=== $TAG: завершено (runs/${TAG}_report.txt, runs/${TAG}_eval.txt) ==="
touch runs/$TAG.done
