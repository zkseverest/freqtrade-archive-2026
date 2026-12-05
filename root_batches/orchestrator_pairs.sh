#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# Оркестратор ЧАСТИ 2 линии MACross (журнал MACrossFreqAI_4h_ETH_Part2.md §3).
# Обобщение orchestrator.sh Части 1:
#   • батч задаётся аргументами: $1 = имя батча (каталог runs/<имя>), $2 = очередь TSV
#   • очередь из ТРЁХ колонок: группа \t конфиг \t env ("-" или "VAR=VAL", напр.
#     MA_GEOM_NORM=rank для P-3) — env передаётся в docker run через -e
#   • конфиги в configs/pairs/
#   • остальное как в Ч1: 4 воркера × 2 ядра × 2ГБ, единица работы = конфиг (4 года),
#     чистка моделей после конфига, S3-синк каждые 30 мин, идемпотентность, дедлайн 12ч
# Запуск: tmux new -s macross2 -d "bash /root/freqtrade-ai/orchestrator2.sh p3rank run_queue_p3.tsv"
# ═══════════════════════════════════════════════════════════════════════════
set -u
B=/root/freqtrade-ai
BATCH=${1:?имя батча}
QUEUE=$B/${2:?файл очереди}
RUN=$B/runs/$BATCH
IMG=freqtrade-ai-freqtrade-freqai:latest
WORKERS=${WORKERS:-4}          # можно занизить, если параллельно идёт другой батч
DEADLINE=$(( $(date +%s) + 12*3600 ))
S3=beget:1659b4b9af66-laudable-luchia/backups/macross
TOTAL=$(( $(wc -l < $QUEUE) * 4 ))

mkdir -p $RUN && chmod 777 $RUN
mkdir -p $B/models $B/backtest_results && chmod -R 777 $B/models $B/backtest_results
echo "СТАРТ $BATCH $(date -u +%F' '%T) UTC · конфигов $(wc -l < $QUEUE) · прогонов $TOTAL · дедлайн $(date -u -d @$DEADLINE +%F' '%T) UTC" > $RUN/_progress.log

sync_s3 () {
  cd $B/runs && tar -czf /tmp/$BATCH.tgz $BATCH 2>/dev/null
  rclone copy /tmp/$BATCH.tgz $S3/ --s3-no-check-bucket 2>/dev/null \
    && echo "[$(date -u +%T)] S3 ✓ ($(ls $RUN/*.txt 2>/dev/null | wc -l)/$TOTAL · диск $(df -h /root | tail -1 | awk '{print $4}'))" >> $RUN/_progress.log
}

run_cfg () {
  local grp="$1" cfg="$2" env="$3" model="$4"
  [ -z "$model" ] || [ "$model" = "-" ] && model=${MODEL:-XGBoostRegressorMACross}
  local envflag=()
  [ "$env" != "-" ] && envflag=(-e "$env")
  for Y in 2023:20230101-20240101 2024:20240101-20250101 2025:20250101-20260101 2026:20260101-20260811; do
    local yr=${Y%%:*} tr=${Y##*:}
    local out=$RUN/${cfg}_${yr}.txt
    [ -s "$out" ] && grep -q "Profit factor" "$out" && continue
    timeout 2400 docker run --rm --dns 1.1.1.1 --dns 8.8.8.8 --cpus=2 --memory=2g "${envflag[@]}" \
      -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
      -v $B/freqai_models_macross:/freqtrade/user_data/freqai_models_macross \
      -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
      -v $B/models:/freqtrade/user_data/models -v $B/backtest_results:/freqtrade/user_data/backtest_results \
      $IMG backtesting --strategy MACrossFreqAI_4h \
        --strategy-path /freqtrade/user_data/strategies_macross \
        --freqaimodel-path /freqtrade/user_data/freqai_models_macross \
        --freqaimodel $model \
        --config /freqtrade/user_data/configs/pairs/${cfg}.json \
        --timerange $tr --cache none > "$out" 2>&1
  done
  rm -rf $B/models/${cfg}
  local ok=$(grep -l "Profit factor" $RUN/${cfg}_*.txt 2>/dev/null | wc -l)
  echo "[$(date -u +%T)] $grp $cfg ${ok}/4" >> $RUN/_progress.log
}

# ⚠️ Цикл читает очередь через process substitution, а НЕ через `awk | while`:
# в пайплайне тело while исполняется в подоболочке, и финальный `wait` (он в основном
# шелле) её фоновых задач не видит — последние WORKERS конфигов обрывались на первом
# годе. Так в Части 1 потерялись 4 прогона из 2492, в P-3 — 12 из 96.
LAST_SYNC=$(date +%s); CUR_GRP=""
while IFS=$'\t' read -r grp cfg env model; do
  [ $(date +%s) -ge $DEADLINE ] && { echo "ДЕДЛАЙН 12ч — останов" >> $RUN/_progress.log; break; }
  if [ "$grp" != "$CUR_GRP" ]; then
    wait; [ -n "$CUR_GRP" ] && sync_s3
    CUR_GRP="$grp"; echo "── ГРУППА $grp ── $(date -u +%T)" >> $RUN/_progress.log
  fi
  while [ "$(jobs -rp | wc -l)" -ge $WORKERS ]; do
    sleep 5
    if [ $(( $(date +%s) - LAST_SYNC )) -ge 1800 ]; then sync_s3; LAST_SYNC=$(date +%s); fi
  done
  run_cfg "$grp" "$cfg" "$env" "${model:-}" &
done < <(awk -F'\t' '!seen[$2]++' $QUEUE)
wait
sync_s3
echo "БАТЧ $BATCH ЗАВЕРШЁН $(date -u +%F' '%T) UTC · $(ls $RUN/*.txt 2>/dev/null | wc -l) прогонов" >> $RUN/_progress.log
echo BATCH_DONE > $RUN/done.flag
