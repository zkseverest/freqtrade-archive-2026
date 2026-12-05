#!/bin/bash
# Серия jks9: jks9_batch.sh <блок> <год> [<год> ...]
# Один прогон = один конфиг блока × один год × ВСЕ пары whitelist (max_open_trades = число пар,
# стейк 1000, кошелёк 100000 → пары независимы).
#
# Тайминг (замер 14.09, 28 пар, 2022): загрузка данных 12 c + расчёт уровней 6:48 + цикл
# бэктеста 4:04. Уровни кэшируются на диск (ключ = пара+год+параметры модуля), поэтому:
#   - ПЕРВЫЙ конфиг года запускается ОДИН (строит кэш на 28 пар, ~11 мин);
#   - остальные идут параллельно по WORKERS штук (~5 мин каждый, ~1 ядро и 1.4 ГБ на прогон).
# WORKERS задаётся переменной окружения (по умолчанию 4).
set -u
BLOCK=$1; shift
YEARS="$@"
WORKERS=${WORKERS:-4}
B=/root/freqtrade-ai
RUN=$B/runs/jks9/$BLOCK; mkdir -p $RUN; chmod 777 $RUN
CACHE=$B/runs/jks9_levels_cache; mkdir -p $CACHE; chmod 777 $CACHE
declare -A TR=( [2022]=20220101-20230101 [2023]=20230101-20240101 [2024]=20240101-20250101 \
                [2025]=20250101-20260101 [2026H1]=20260101-20260701 )
run_cfg () {
  local CFG=$1 YEAR=$2
  local tag=$(basename $CFG .json)
  local out=${tag}_${YEAR}
  [ -s $RUN/$out.zip ] && return          # уже посчитан (возобновление после сбоя)
  local rdir=$RUN/_tmp_$out; rm -rf $rdir; mkdir -p $rdir; chmod 777 $rdir
  local t0=$(date +%s)
  timeout 5400 docker run --rm --cpus=2 --memory=2500m \
    -v $B/strategies_jks:/freqtrade/user_data/strategies_jks \
    -v $B/configs/jks9:/freqtrade/user_data/configs/jks9 \
    -v $B/data:/freqtrade/user_data/data \
    -v $CACHE:/freqtrade/user_data/jks_cache \
    -v $rdir:/freqtrade/user_data/backtest_results \
    freqtrade-ai-freqtrade-freqai:latest backtesting --strategy JKSLevels_15m \
    --strategy-path /freqtrade/user_data/strategies_jks \
    --config /freqtrade/user_data/configs/jks9/$BLOCK/$tag.json \
    --timerange ${TR[$YEAR]} --cache none --enable-protections \
    --export trades > $RUN/$out.txt 2>&1
  local z=$(ls $rdir/*.zip 2>/dev/null | head -1)
  [ -n "$z" ] && mv "$z" $RUN/$out.zip
  rm -rf $rdir
  echo "[$(date -u +%F' '%T)] $out $(( $(date +%s) - t0 ))c $( [ -s $RUN/$out.zip ] && echo ok || echo НЕТ_ZIP )" >> $RUN/_progress.log
}
for YEAR in $YEARS; do
  mapfile -t CFGS < <(ls $B/configs/jks9/$BLOCK/*.json)
  echo "[$(date -u +%F' '%T)] блок $BLOCK год $YEAR: конфигов ${#CFGS[@]}, воркеров $WORKERS" >> $RUN/_progress.log
  # прогрев кэша уровней на этот год — один прогон, без параллели
  run_cfg "${CFGS[0]}" $YEAR
  i=0
  for CFG in "${CFGS[@]:1}"; do
    run_cfg $CFG $YEAR &
    i=$((i+1)); [ $((i % WORKERS)) -eq 0 ] && wait
  done
  wait
  echo "[$(date -u +%F' '%T)] блок $BLOCK год $YEAR завершён" >> $RUN/_progress.log
done
touch $RUN/done.flag
