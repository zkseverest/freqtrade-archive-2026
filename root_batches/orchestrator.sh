#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# Оркестратор серии MACross на VPS-2 — ПОЛНЫЙ КРЕСТ.
#   22 модификации × 7 наборов признаков × 4 порога × 4 года = 2492 прогона.
#   Пересчитываются ВСЕ наборы и ВСЕ пороги для каждой модификации: любая
#   модификация (профиль модели, вес, период, таргет, барьеры) смещает метку
#   и распределение предсказаний, поэтому фиксировать победителя E-1 нельзя.
#
#   • 4 воркера × n_jobs=2 = 8 ядер, лимит 2 ГБ на контейнер (8 из 9 ГБ)
#   • единица работы = КОНФИГ (все 4 года подряд), после чего модели удаляются:
#     623 identifier'а иначе переполнят диск (свободно 24 ГБ)
#   • жёсткий лимит сессии 12 часов
#   • выгрузка в S3 каждые 30 минут и при смене группы
#   • идемпотентно: при перезапуске готовые прогоны пропускаются
# ═══════════════════════════════════════════════════════════════════════════
set -u
B=/root/freqtrade-ai
RUN=$B/runs/macross_series
QUEUE=$B/run_queue.tsv
IMG=freqtrade-ai-freqtrade-freqai:latest
WORKERS=4
DEADLINE=$(( $(date +%s) + 12*3600 ))
S3=beget:1659b4b9af66-laudable-luchia/backups/macross

mkdir -p $RUN && chmod 777 $RUN
mkdir -p $B/models $B/backtest_results && chmod -R 777 $B/models $B/backtest_results
echo "СТАРТ $(date -u +%F' '%T) UTC · дедлайн $(date -u -d @$DEADLINE +%F' '%T) UTC · очередь $(wc -l < $QUEUE)" > $RUN/_progress.log

sync_s3 () {
  cd $B/runs && tar -czf /tmp/macross_series.tgz macross_series 2>/dev/null
  rclone copy /tmp/macross_series.tgz $S3/ --s3-no-check-bucket 2>/dev/null \
    && echo "[$(date -u +%T)] S3 ✓ ($(ls $RUN/*.txt 2>/dev/null | wc -l)/2492 · диск $(df -h /root | tail -1 | awk '{print $4}'))" >> $RUN/_progress.log
}

# одна единица работы = конфиг целиком (4 года), затем чистка моделей
run_cfg () {
  local grp="$1" cfg="$2"
  for Y in 2023:20230101-20240101 2024:20240101-20250101 2025:20250101-20260101 2026:20260101-20260811; do
    local yr=${Y%%:*} tr=${Y##*:}
    local out=$RUN/${cfg}_${yr}.txt
    [ -s "$out" ] && grep -q "Profit factor" "$out" && continue
    timeout 2400 docker run --rm --cpus=2 --memory=2g \
      -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
      -v $B/freqai_models_macross:/freqtrade/user_data/freqai_models_macross \
      -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
      -v $B/models:/freqtrade/user_data/models -v $B/backtest_results:/freqtrade/user_data/backtest_results \
      $IMG backtesting --strategy MACrossFreqAI_4h \
        --strategy-path /freqtrade/user_data/strategies_macross \
        --freqaimodel-path /freqtrade/user_data/freqai_models_macross \
        --freqaimodel XGBoostRegressorMACross \
        --config /freqtrade/user_data/configs/macross/${cfg}.json \
        --timerange $tr --cache none > "$out" 2>&1
  done
  rm -rf $B/models/${cfg}                        # диск: 623 identifier'а не поместятся
  local ok=$(grep -l "Profit factor" $RUN/${cfg}_*.txt 2>/dev/null | wc -l)
  echo "[$(date -u +%T)] $grp $cfg ${ok}/4" >> $RUN/_progress.log
}

LAST_SYNC=$(date +%s); CUR_GRP=""
awk -F'\t' '!seen[$2]++ {print $1"\t"$2}' $QUEUE | while IFS=$'\t' read -r grp cfg; do
  [ $(date +%s) -ge $DEADLINE ] && { echo "ДЕДЛАЙН 12ч — останов" >> $RUN/_progress.log; break; }
  if [ "$grp" != "$CUR_GRP" ]; then
    wait; [ -n "$CUR_GRP" ] && sync_s3
    CUR_GRP="$grp"; echo "── ГРУППА $grp ── $(date -u +%T)" >> $RUN/_progress.log
  fi
  while [ "$(jobs -rp | wc -l)" -ge $WORKERS ]; do
    sleep 5
    if [ $(( $(date +%s) - LAST_SYNC )) -ge 1800 ]; then sync_s3; LAST_SYNC=$(date +%s); fi
  done
  run_cfg "$grp" "$cfg" &
done
wait
sync_s3
echo "СЕРИЯ ЗАВЕРШЕНА $(date -u +%F' '%T) UTC · $(ls $RUN/*.txt 2>/dev/null | wc -l) прогонов" >> $RUN/_progress.log
echo SERIES_DONE > $RUN/done.flag
