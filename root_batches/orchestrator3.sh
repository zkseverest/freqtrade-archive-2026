#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# Оркестратор НЕПРЕРЫВНОГО протокола (журнал Ч2 §4.17-ж, пересвип p17).
# Отличия от orchestrator2.sh: единица работы = конфиг × ОДИН непрерывный прогон
# 20230111-20260811 (не 4 годовых), + --export trades (zip нужен для разбора сделок),
# timeout 3600, memory 3g. Очередь та же: группа \t конфиг \t env \t модель.
# Запуск: setsid nohup bash orchestrator3.sh p17sweep run_queue_p17.tsv &
# ═══════════════════════════════════════════════════════════════════════════
set -u
B=/root/freqtrade-ai
BATCH=${1:?имя батча}
QUEUE=$B/${2:?файл очереди}
RUN=$B/runs/$BATCH
IMG=freqtrade-ai-freqtrade-freqai:latest
TIMERANGE=${TIMERANGE:-20230111-20260811}
WORKERS=${WORKERS:-4}
DEADLINE=$(( $(date +%s) + 12*3600 ))
S3=beget:1659b4b9af66-laudable-luchia/backups/macross
TOTAL=$(wc -l < $QUEUE)

mkdir -p $RUN && chmod 777 $RUN
mkdir -p $B/models $B/backtest_results && chmod -R 777 $B/models $B/backtest_results
echo "СТАРТ $BATCH $(date -u +%F' '%T) UTC · конфигов $TOTAL · непрерывно $TIMERANGE · дедлайн $(date -u -d @$DEADLINE +%F' '%T) UTC" > $RUN/_progress.log

sync_s3 () {
  cd $B/runs && tar -czf /tmp/$BATCH.tgz $BATCH 2>/dev/null
  rclone copy /tmp/$BATCH.tgz $S3/ --s3-no-check-bucket 2>/dev/null \
    && echo "[$(date -u +%T)] S3 ✓ ($(ls $RUN/*.txt 2>/dev/null | wc -l)/$TOTAL · диск $(df -h /root | tail -1 | awk '{print $4}'))" >> $RUN/_progress.log
}

run_cfg () {
  local grp="$1" cfg="$2" env="$3" model="$4"
  [ -z "$model" ] || [ "$model" = "-" ] && model=${MODEL:-XGBoostMultiMACross}
  local envflag=()
  [ "$env" != "-" ] && envflag=(-e "$env")
  local out=$RUN/${cfg}_cont.txt
  if [ -s "$out" ] && grep -q "Profit factor" "$out"; then
    echo "[$(date -u +%T)] $grp $cfg SKIP (готов)" >> $RUN/_progress.log
    return
  fi
  timeout 3600 docker run --rm --cpus=2 --memory=3g "${envflag[@]}" \
    -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
    -v $B/freqai_models_macross:/freqtrade/user_data/freqai_models_macross \
    -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
    -v $B/models:/freqtrade/user_data/models -v $B/backtest_results:/freqtrade/user_data/backtest_results \
    $IMG backtesting --strategy MACrossFreqAI_4h \
      --strategy-path /freqtrade/user_data/strategies_macross \
      --freqaimodel-path /freqtrade/user_data/freqai_models_macross \
      --freqaimodel $model \
      --config /freqtrade/user_data/configs/macross2/${cfg}.json \
      --timerange $TIMERANGE --export trades --cache none > "$out" 2>&1
  rm -rf $B/models/${cfg}
  local ok="FAIL"
  grep -q "Profit factor" "$out" && ok="OK"
  echo "[$(date -u +%T)] $grp $cfg $ok" >> $RUN/_progress.log
}

# process substitution, НЕ `awk | while` (грабля Г1, §4.5)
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
echo "БАТЧ $BATCH ЗАВЕРШЁН $(date -u +%F' '%T) UTC · $(ls $RUN/*.txt 2>/dev/null | wc -l)/$TOTAL прогонов" >> $RUN/_progress.log
echo BATCH_DONE > $RUN/done.flag
