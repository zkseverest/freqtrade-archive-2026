#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# Оркестратор фабрики (ветка XLM feature cycle) — копия orchestrator_pairs.sh с одним
# отличием: набор годов задаётся переменной YEARS (по умолчанию ТОЛЬКО IS 2023–2025 —
# OOS-2026 по брифу запускается один раз на финалиста, а не в каждом скрине).
#   $1 = имя батча (каталог runs/<имя>), $2 = очередь TSV: группа \t конфиг \t env \t модель
#   конфиги в configs/pairs/, единица работы = конфиг × годы, чистка моделей после конфига,
#   идемпотентность по наличию "Profit factor" в логе, S3-синк, дедлайн 12ч.
# Запуск: YEARS="2023 2024 2025" setsid nohup bash orchestrator_xfc.sh xfc1 run_queue_xfc1.tsv
#         > runs/xfc1_nohup.log 2>&1 &
# ═══════════════════════════════════════════════════════════════════════════
set -u
B=/root/freqtrade-ai
BATCH=${1:?имя батча}
QUEUE=$B/${2:?файл очереди}
RUN=$B/runs/$BATCH
IMG=freqtrade-ai-freqtrade-freqai:latest
WORKERS=${WORKERS:-4}
YEARS=${YEARS:-"2023 2024 2025"}
SHIFT=${SHIFT:-0}        # джиттер таймрейнджа, дней (±1 — проверка финалиста, бриф XLM VolState §6.9)
SUFFIX=${SUFFIX:-}       # суффикс имён txt/zip, чтобы джиттер-прогоны не перезаписывали базовые
DEADLINE=$(( $(date +%s) + 12*3600 ))
S3=beget:1659b4b9af66-laudable-luchia/backups/macross
NY=$(echo $YEARS | wc -w)
TOTAL=$(( $(wc -l < $QUEUE) * NY ))

tr_of () {
  case "$1" in
    2021) echo 20210201-20220101 ;;
    2022) echo 20220101-20230101 ;;
    2023) echo 20230101-20240101 ;;
    2024) echo 20240101-20250101 ;;
    2025) echo 20250101-20260101 ;;
    2026) echo 20260101-20260811 ;;
    *) echo "" ;;
  esac
}

ZDIR=$B/backtest_results/xfc          # детерминированные имена zip: <конфиг>_<год>.zip
mkdir -p $RUN $ZDIR && chmod 777 $RUN $ZDIR
mkdir -p $B/models && chmod -R 777 $B/models
echo "СТАРТ $BATCH $(date -u +%F' '%T) UTC · конфигов $(wc -l < $QUEUE) · годы [$YEARS] · прогонов $TOTAL · дедлайн $(date -u -d @$DEADLINE +%F' '%T) UTC" > $RUN/_progress.log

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
  # модель "base" = контрольная стратегия без ML (MACrossBaseline_4h), флаги FreqAI не передаются
  local strat=MACrossFreqAI_4h
  local fmflag=(--freqaimodel-path /freqtrade/user_data/freqai_models_macross --freqaimodel "$model")
  if [ "$model" = "base" ]; then strat=MACrossBaseline_4h; fmflag=(); fi
  for yr in $YEARS; do
    local tr=$(tr_of $yr)
    [ -z "$tr" ] && continue
    if [ "$SHIFT" != "0" ]; then
      tr=$(date -d "${tr%-*} $SHIFT days" +%Y%m%d)-$(date -d "${tr#*-} $SHIFT days" +%Y%m%d)
    fi
    local tag=${yr}${SUFFIX}
    local out=$RUN/${cfg}_${tag}.txt
    [ -s "$out" ] && grep -q "Profit factor" "$out" && continue
    # ⚠️ имя zip у freqtrade = секунда завершения → при 4 воркерах результаты перезаписывали
    # друг друга (в mp5/mp6 потеряно 10 из 40 годовых zip референсов). Поэтому каждому прогону —
    # свой каталог результатов, после завершения zip переименовывается детерминированно.
    local rdir=$ZDIR/_tmp_${cfg}_${tag}
    rm -rf "$rdir"; mkdir -p "$rdir"; chmod 777 "$rdir"
    timeout 2400 docker run --rm --dns 1.1.1.1 --dns 8.8.8.8 --cpus=2 --memory=2g "${envflag[@]}" \
      -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
      -v $B/freqai_models_macross:/freqtrade/user_data/freqai_models_macross \
      -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
      -v $B/models:/freqtrade/user_data/models -v $rdir:/freqtrade/user_data/backtest_results \
      $IMG backtesting --strategy $strat \
        --strategy-path /freqtrade/user_data/strategies_macross \
        "${fmflag[@]}" \
        --config /freqtrade/user_data/configs/pairs/${cfg}.json \
        --timerange $tr --cache none > "$out" 2>&1
    local z=$(ls $rdir/*.zip 2>/dev/null | head -1)
    if [ -n "$z" ]; then
      mv "$z" $ZDIR/${cfg}_${tag}.zip
      [ -f "${z%.zip}.meta.json" ] && mv "${z%.zip}.meta.json" $ZDIR/${cfg}_${tag}.meta.json
    else
      echo "[$(date -u +%T)] ⚠️ нет zip: $cfg $yr" >> $RUN/_progress.log
    fi
    rm -rf "$rdir"
  done
  rm -rf $B/models/${cfg}
  local ok=$(grep -l "Profit factor" $RUN/${cfg}_*.txt 2>/dev/null | wc -l)
  echo "[$(date -u +%T)] $grp $cfg ${ok}/$NY" >> $RUN/_progress.log
}

# ⚠️ очередь читается через process substitution (не `awk | while`) — иначе финальный
# wait не видит фоновые задачи подоболочки и последние WORKERS конфигов обрываются.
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
