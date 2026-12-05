#!/bin/bash
# ⚠️ КОПИЯ для v2 эшелона 4 (19.10.2026, бриф Tier4 §11.1): отличие от исходника — только год 2026 = 20260101-20261001 (январь–сентябрь). Исходник не меняется.
# ⚠️ КОПИЯ для эшелона 2 (08.10.2026, бриф Tier2 §2): монтирует РАСШИРЕННЫЙ движок strategies_macross2h_pf + freqai_models_macross2h_pf (выход на кресте, режим флэта). Только точки этих осей фазы 4.
# ═══════════════════════════════════════════════════════════════════════════
# Оркестратор фабрики — ветка MACross-2H (копия orchestrator_xfc.sh, 2026-09-04).
# 05.09.2026: линия 2h вынесена в ОТДЕЛЬНЫЙ каталог strategies_macross2h/ (+ freqai_models_macross2h/)
# — полные копии, без наследования от 4h (решение пользователя; журнал §20/§21).
# Отличия от xfc: (1) база без ML = MACrossBaseline_2h (стратегия 2h), (2) 2021 считается
# полным годом с 01.01 — иначе год несопоставим с картой эджа §24.3, где обрезки нет.
# Общий orchestrator_xfc.sh НЕ правится: его в любой момент может запустить параллельный поток.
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
# WARMUP (месяцев, §27.12.1, 14.09.2026): начало `--timerange` сдвигается назад на WARMUP месяцев, а входы
# запрещены до 1 января года через MACROSS_TRADE_FROM — окно порога квантили (pred_window 100 событий,
# pred_min_events 15) взводится ДО начала года, иначе ML молчит первые 15 крестов года (IOTA ≈ 70 дней),
# а база торгует с 1 января. ⚠️ 16.09.2026 06:25 при правке «чистка моделей» этот блок был потерян —
# батчи zs, fn1 BCH/OP (fix), r1 шли без прогрева (ошибка #44). Восстановлено 17.09.2026 + проверка по логу.
WARMUP=${WARMUP:-0}
DEADLINE=$(( $(date +%s) + 12*3600 ))
S3=beget:1659b4b9af66-laudable-luchia/backups/macross2h
NY=$(echo $YEARS | wc -w)
TOTAL=$(( $(wc -l < $QUEUE) * NY ))

tr_of () {
  case "$1" in
    2021) echo 20210101-20220101 ;;
    2022) echo 20220101-20230101 ;;
    2023) echo 20230101-20240101 ;;
    2024) echo 20240101-20250101 ;;
    2025) echo 20250101-20260101 ;;
    2026) echo 20260101-20261001 ;;   # t4v2 (бриф Tier4 §11.1, 19.10.2026): OOS январь–сентябрь 2026; данные до 2026-10-16
    *) echo "" ;;
  esac
}

ZDIR=$B/backtest_results/m2h          # детерминированные имена zip: <конфиг>_<год>.zip
mkdir -p $RUN $ZDIR && chmod 777 $RUN $ZDIR
mkdir -p $B/models && chmod -R 777 $B/models
echo "СТАРТ $BATCH $(date -u +%F' '%T) UTC · конфигов $(wc -l < $QUEUE) · годы [$YEARS] · прогонов $TOTAL · прогрев WARMUP=$WARMUP мес · дедлайн $(date -u -d @$DEADLINE +%F' '%T) UTC" > $RUN/_progress.log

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
  # DETAIL=1h → `--timeframe-detail 1h`: тейк/интра проверяются на 1h-барах внутри бара 2h.
  # Нужно для сверки с картой эджа (M1b): там барьеры first-hit внутрибарно, а в бэктесте
  # без detail стоп срабатывает внутрибарно, а тейк — только по закрытию бара 2h.
  local detailflag=()
  [ -n "${DETAIL:-}" ] && detailflag=(--timeframe-detail "$DETAIL")
  # модель "base" = контрольная стратегия без ML; ML-ветка 2h = MACrossFreqAI_2h (04.09.2026)
  local strat=MACrossFreqAI_2h
  local fmflag=(--freqaimodel-path /freqtrade/user_data/freqai_models_macross2h --freqaimodel "$model")
  if [ "$model" = "base" ]; then strat=MACrossBaseline_2h; fmflag=(); fi
  for yr in $YEARS; do
    local tr=$(tr_of $yr)
    [ -z "$tr" ] && continue
    if [ "$SHIFT" != "0" ]; then
      tr=$(date -d "${tr%-*} $SHIFT days" +%Y%m%d)-$(date -d "${tr#*-} $SHIFT days" +%Y%m%d)
    fi
    # прогрев: timerange = [1 января − WARMUP мес; конец года], сделки только с 1 января (MACROSS_TRADE_FROM)
    local tfflag=() trade_from=""
    if [ "$WARMUP" != "0" ]; then
      local s0=${tr%-*} e0=${tr#*-}
      trade_from="${s0:0:4}-${s0:4:2}-${s0:6:2}"
      tr="$(date -d "$trade_from -$WARMUP months" +%Y%m%d)-${e0}"
      tfflag=(-e "MACROSS_TRADE_FROM=$trade_from")
    fi
    local tag=${yr}${SUFFIX}
    local out=$RUN/${cfg}_${tag}.txt
    # конфиг может лежать в подкаталоге (`m2h/m1b_atom`) — каталоги под вывод и zip создаём,
    # иначе перенаправление `> $out` молча падает и батч завершается с 0 прогонов (04.09)
    mkdir -p "$(dirname "$out")" "$ZDIR/$(dirname "$cfg")"
    [ -s "$out" ] && grep -q "Profit factor" "$out" && continue
    # ⚠️ имя zip у freqtrade = секунда завершения → при 4 воркерах результаты перезаписывали
    # друг друга (в mp5/mp6 потеряно 10 из 40 годовых zip референсов). Поэтому каждому прогону —
    # свой каталог результатов, после завершения zip переименовывается детерминированно.
    local rdir=$ZDIR/_tmp_${cfg}_${tag}
    rm -rf "$rdir"; mkdir -p "$rdir"; chmod 777 "$rdir"
    timeout 3600 docker run --rm --dns 1.1.1.1 --dns 8.8.8.8 --cpus=2 --memory=2g "${envflag[@]}" "${tfflag[@]}" \
      -v $B/strategies_macross2h_pf:/freqtrade/user_data/strategies_macross2h \
      -v $B/freqai_models_macross2h_pf:/freqtrade/user_data/freqai_models_macross2h \
      -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
      -v $B/models:/freqtrade/user_data/models -v $rdir:/freqtrade/user_data/backtest_results \
      $IMG backtesting --strategy $strat \
        --strategy-path /freqtrade/user_data/strategies_macross2h \
        "${fmflag[@]}" \
        --config /freqtrade/user_data/configs/pairs/${cfg}.json \
        "${detailflag[@]}" \
        --timerange $tr --cache none > "$out" 2>&1
    local z=$(ls $rdir/*.zip 2>/dev/null | head -1)
    if [ -n "$z" ]; then
      mv "$z" $ZDIR/${cfg}_${tag}.zip
      [ -f "${z%.zip}.meta.json" ] && mv "${z%.zip}.meta.json" $ZDIR/${cfg}_${tag}.meta.json
    else
      echo "[$(date -u +%T)] ⚠️ нет zip: $cfg $yr" >> $RUN/_progress.log
    fi
    # контроль прогрева по логу стратегии (ошибка #44): строка «trade_from=<дата>» обязана быть
    if [ -n "$trade_from" ] && ! grep -q "trade_from=${trade_from}" "$out"; then
      echo "[$(date -u +%T)] ⚠️ ПРОГРЕВ НЕ ПРИМЕНЁН: $cfg $yr (нет trade_from=$trade_from в логе)" >> $RUN/_progress.log
    fi
    rm -rf "$rdir"
  done
  # identifier FreqAI = имя конфига без подкаталога (`m2h/x` → `models/x`); прежний путь `models/m2h/x`
  # ничего не удалял → 913 каталогов / 4.8 ГБ к 16.09 и коллизии «different features» при повторном
  # запуске того же identifier (fn1 BCH после дедлайна)
  rm -rf "$B/models/$(basename "$cfg")" "$B/models/${cfg}"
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
