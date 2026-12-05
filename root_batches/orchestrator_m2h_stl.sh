#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# Оркестратор S5 фабрики ST Pairs (27.10.2026) — копия orchestrator_m2h_stp.sh (бриф agent/factory/briefs/MACross2h_ST_Pairs_2026-10.md §3 S5, §7).
# Отличия от stp: движок strategies_macross2h_pf2stl (pf2st + пер-парный слой `macross_pairs[пара].st`, общая `macross.st` выигрывает),
# лимит времени прогона TMO (по умолчанию 5400 с; портфель ML из 26 ног × год — дольше одиночной ноги).
# Остальное как в stp: свой каталог данных runs/st_pairs/data, END2026, годы — 5-й столбец очереди, память 3g.
#   $1 = имя батча (каталог runs/st_pairs/<имя>), $2 = очередь TSV: группа \t конфиг \t env \t модель|base \t [годы через пробел]
#   единица работы = конфиг × годы, чистка моделей после конфига (identifier = имя конфига),
#   идемпотентность по наличию "Profit factor" в логе, прогрев WARMUP мес + MACROSS_TRADE_FROM, контроль trade_from в логе (#44).
# Запуск: WARMUP=6 DETAIL=1h WORKERS=2 TMO=14400 bash orchestrator_m2h_stl.sh <батч> <очередь.tsv>
# ⛔ не править во время исполнения (бриф §7).
# ═══════════════════════════════════════════════════════════════════════════
set -u
B=/root/freqtrade-ai
BATCH=${1:?имя батча}
QUEUE=$B/${2:?файл очереди}
RUN=$B/runs/st_pairs/$BATCH
IMG=freqtrade-ai-freqtrade-freqai:latest
WORKERS=${WORKERS:-2}
YEARS=${YEARS:-"2024 2025 2026"}
END2026=${END2026:-20261026}
WARMUP=${WARMUP:-6}
MEM=${MEM:-3g}
TMO=${TMO:-5400}
DEADLINE=$(( $(date +%s) + ${DEADLINE_H:-20}*3600 ))
NQ=$(awk -F'\t' '!seen[$2]++' $QUEUE | wc -l)

tr_of () {
  case "$1" in
    2022) echo 20220101-20230101 ;;
    2023) echo 20230101-20240101 ;;
    2024) echo 20240101-20250101 ;;
    2025) echo 20250101-20260101 ;;
    2026) echo 20260101-$END2026 ;;
    *) echo "" ;;
  esac
}

ZDIR=$B/backtest_results/m2h          # детерминированные имена zip: <конфиг>_<год>.zip
mkdir -p $RUN $ZDIR && chmod 777 $RUN $ZDIR
mkdir -p $B/models && chmod -R 777 $B/models
echo "СТАРТ $BATCH $(date -u +%F' '%T) UTC · движок pf2stl · конфигов $NQ · годы по умолчанию [$YEARS] · конец 2026 $END2026 · прогрев WARMUP=$WARMUP мес · воркеров $WORKERS · лимит прогона $TMO с · дедлайн $(date -u -d @$DEADLINE +%F' '%T) UTC" > $RUN/_progress.log

run_cfg () {
  local grp="$1" cfg="$2" env="$3" model="$4" yrs="$5"
  [ -z "$model" ] || [ "$model" = "-" ] && model=${MODEL:-XGBoostMultiMACross}
  [ -z "$yrs" ] && yrs="$YEARS"
  local envflag=()
  [ "$env" != "-" ] && envflag=(-e "$env")
  local detailflag=()
  [ -n "${DETAIL:-}" ] && detailflag=(--timeframe-detail "$DETAIL")
  local strat=MACrossFreqAI_2h
  local fmflag=(--freqaimodel-path /freqtrade/user_data/freqai_models_macross2h --freqaimodel "$model")
  if [ "$model" = "base" ]; then strat=MACrossBaseline_2h; fmflag=(); fi
  local ny=0
  for yr in $yrs; do
    local tr=$(tr_of $yr)
    [ -z "$tr" ] && continue
    ny=$((ny+1))
    # прогрев: timerange = [1 января − WARMUP мес; конец года], сделки только с 1 января (MACROSS_TRADE_FROM)
    local tfflag=() trade_from=""
    if [ "$WARMUP" != "0" ]; then
      local s0=${tr%-*} e0=${tr#*-}
      trade_from="${s0:0:4}-${s0:4:2}-${s0:6:2}"
      tr="$(date -d "$trade_from -$WARMUP months" +%Y%m%d)-${e0}"
      tfflag=(-e "MACROSS_TRADE_FROM=$trade_from")
    fi
    local out=$RUN/${cfg}_${yr}.txt
    mkdir -p "$(dirname "$out")" "$ZDIR/$(dirname "$cfg")"
    [ -s "$out" ] && grep -q "Profit factor" "$out" && continue
    # ресурсы ВПС2 (бриф §5): новый контейнер — при MemAvailable ≥ 2500 МБ и load1 < 7
    while :; do
      local ma=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo) l1=$(awk '{print int($1)}' /proc/loadavg)
      [ "$ma" -ge 2500 ] && [ "$l1" -lt 7 ] && break
      sleep 30
    done
    local rdir=$ZDIR/_tmp_${cfg//\//_}_${yr}
    rm -rf "$rdir"; mkdir -p "$rdir"; chmod 777 "$rdir"
    timeout $TMO docker run --rm --dns 1.1.1.1 --dns 8.8.8.8 --cpus=2 --memory=$MEM "${envflag[@]}" "${tfflag[@]}" \
      -v $B/strategies_macross2h_pf2stl:/freqtrade/user_data/strategies_macross2h \
      -v $B/freqai_models_macross2h_pf:/freqtrade/user_data/freqai_models_macross2h \
      -v $B/configs:/freqtrade/user_data/configs -v $B/runs/st_pairs/data:/freqtrade/user_data/data \
      -v $B/models:/freqtrade/user_data/models -v $rdir:/freqtrade/user_data/backtest_results \
      $IMG backtesting --strategy $strat \
        --strategy-path /freqtrade/user_data/strategies_macross2h \
        "${fmflag[@]}" \
        --config /freqtrade/user_data/configs/pairs/${cfg}.json \
        "${detailflag[@]}" \
        --timerange $tr --cache none > "$out" 2>&1
    local z=$(ls $rdir/*.zip 2>/dev/null | head -1)
    if [ -n "$z" ]; then
      mv "$z" $ZDIR/${cfg}_${yr}.zip
      [ -f "${z%.zip}.meta.json" ] && mv "${z%.zip}.meta.json" $ZDIR/${cfg}_${yr}.meta.json
    else
      echo "[$(date -u +%T)] ⚠️ нет zip: $cfg $yr" >> $RUN/_progress.log
    fi
    if [ -n "$trade_from" ] && ! grep -q "trade_from=${trade_from}" "$out"; then
      echo "[$(date -u +%T)] ⚠️ ПРОГРЕВ НЕ ПРИМЕНЁН: $cfg $yr (нет trade_from=$trade_from в логе)" >> $RUN/_progress.log
    fi
    rm -rf "$rdir"
  done
  # identifier FreqAI = имя конфига без подкаталога → models/<имя>; модели после конфига удаляются (бриф §5)
  rm -rf "$B/models/$(basename "$cfg")" "$B/models/${cfg}"
  local ok=$(grep -l "Profit factor" $RUN/${cfg}_*.txt 2>/dev/null | wc -l)
  echo "[$(date -u +%T)] $grp $cfg ${ok}/$ny" >> $RUN/_progress.log
}

# очередь — через process substitution (иначе финальный wait не видит фоновые задачи подоболочки)
CUR_GRP=""
while IFS=$'\t' read -r grp cfg env model yrs; do
  [ $(date +%s) -ge $DEADLINE ] && { echo "ДЕДЛАЙН — останов" >> $RUN/_progress.log; break; }
  [ -f $B/runs/st_pairs/PAUSE ] && { echo "[$(date -u +%T)] ПАУЗА (runs/st_pairs/PAUSE) — останов очереди" >> $RUN/_progress.log; break; }
  if [ "$grp" != "$CUR_GRP" ]; then
    wait
    CUR_GRP="$grp"; echo "── ГРУППА $grp ── $(date -u +%T)" >> $RUN/_progress.log
  fi
  while [ "$(jobs -rp | wc -l)" -ge $WORKERS ]; do sleep 5; done
  run_cfg "$grp" "$cfg" "$env" "${model:-}" "${yrs:-}" &
  sleep 3
done < <(awk -F'\t' '!seen[$2]++' $QUEUE)
wait
echo "БАТЧ $BATCH ЗАВЕРШЁН $(date -u +%F' '%T) UTC · $(find $RUN -name '*.txt' | xargs grep -l 'Profit factor' 2>/dev/null | wc -l) прогонов с PF" >> $RUN/_progress.log
echo BATCH_DONE > $RUN/done.flag
