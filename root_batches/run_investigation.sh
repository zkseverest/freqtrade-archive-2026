#!/bin/bash
# Пакетный бэктест 9 dry-run ботов на VPS-2 для расследования просадок.
# Запускается внутри tmux-сессии на VPS-2, работает автономно.
set -uo pipefail
cd /root/freqtrade-ai

LOG=/root/freqtrade-ai/investigation_run.log
PROGRESS=/root/freqtrade-ai/investigation_progress.md
RES_DIR=/root/freqtrade-ai/backtest_results/investigation_2026-07

echo "# Прогресс кампании — DryRun_Portfolio_Investigation_2026-07" > "$PROGRESS"
echo "Старт: $(date -u '+%Y-%m-%d %H:%M:%S UTC')" >> "$PROGRESS"
echo "" >> "$PROGRESS"

log() { echo "[$(date -u '+%H:%M:%S')] $*" | tee -a "$LOG"; }

log "=== Шаг 1: скачивание данных ==="
mkdir -p "$RES_DIR"
PAIRS=$(cat /root/freqtrade-ai/investigation_all_pairs.txt)
docker compose run --rm freqtrade-freqai download-data \
  --exchange binance --trading-mode futures \
  -t 1h 4h \
  -p $PAIRS \
  --timerange 20251101-20260705 < /dev/null >> "$LOG" 2>&1
log "Данные скачаны (или уже были)."

log "=== Шаг 2: бэктесты (последовательно, 9 ботов) ==="

# Читаем манифест в массив ЗАРАНЕЕ — иначе docker compose run внутри цикла
# "съедает" остаток stdin у while-read и цикл обрывается после первой итерации.
mapfile -t MANIFEST_LINES < /root/freqtrade-ai/investigation_manifest.txt

for line in "${MANIFEST_LINES[@]}"; do
  [ -z "$line" ] && continue
  IFS='|' read -r N STRATEGY MODEL TIMERANGE <<< "$line"
  BOT_RES_DIR="$RES_DIR/bot$N"
  mkdir -p "$BOT_RES_DIR"
  START_TS=$(date -u '+%Y-%m-%d %H:%M:%S UTC')
  log "--- bot$N: старт ($STRATEGY, $MODEL, $TIMERANGE) ---"
  docker compose run --rm freqtrade-freqai backtesting \
    --config user_data/configs/investigation_2026-07/bot$N.json \
    --strategy "$STRATEGY" \
    --freqaimodel "$MODEL" \
    --timerange "$TIMERANGE" \
    --export trades \
    --export-filename "user_data/backtest_results/investigation_2026-07/bot$N/backtest" \
    < /dev/null > "$BOT_RES_DIR/run.log" 2>&1
  RC=$?
  END_TS=$(date -u '+%Y-%m-%d %H:%M:%S UTC')
  if [ $RC -eq 0 ]; then
    STATUS="OK"
    SUMMARY=$(grep -A 30 "SUMMARY METRICS" "$BOT_RES_DIR/run.log" 2>/dev/null | head -35 | tr '\n' ' ' | tr -s ' ')
  else
    STATUS="FAIL (rc=$RC)"
    SUMMARY=$(tail -50 "$BOT_RES_DIR/run.log" | tr '\n' ' ' | tr -s ' ')
  fi
  {
    echo "## bot$N — $STATUS"
    echo "- strategy: $STRATEGY / $MODEL / $TIMERANGE"
    echo "- start: $START_TS, end: $END_TS"
    echo "- лог: $BOT_RES_DIR/run.log"
    echo "- summary: $SUMMARY"
    echo ""
  } >> "$PROGRESS"
  log "--- bot$N: завершён, статус=$STATUS ---"
done

log "=== ВСЯ КАМПАНИЯ ЗАВЕРШЕНА ==="
echo "" >> "$PROGRESS"
echo "Кампания завершена: $(date -u '+%Y-%m-%d %H:%M:%S UTC')" >> "$PROGRESS"
