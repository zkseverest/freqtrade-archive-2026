#!/bin/bash
# Универсальный батч JKS: jks_batch.sh <имя_батча> <каталог_конфигов> [timerange]
# 3 воркера по 2 CPU / 2 ГБ, результаты runs/<батч>/<конфиг>.{txt,zip}, done.flag в конце.
set -u
NAME=$1
CFGDIR=$2
TR=${3:-20240101-20250101}
B=/root/freqtrade-ai
RUN=$B/runs/$NAME; mkdir -p $RUN; chmod 777 $RUN
run_cfg () {
  local CFG=$1
  local tag=$(basename $CFG .json)
  local rdir=$RUN/_tmp_$tag; rm -rf $rdir; mkdir -p $rdir; chmod 777 $rdir
  timeout 1800 docker run --rm --cpus=2 --memory=2g \
    -v $B/strategies_jks:/freqtrade/user_data/strategies_jks \
    -v $B/configs/$CFGDIR:/freqtrade/user_data/configs/$CFGDIR \
    -v $B/data:/freqtrade/user_data/data \
    -v $rdir:/freqtrade/user_data/backtest_results \
    freqtrade-ai-freqtrade-freqai:latest backtesting --strategy JKSLevels_15m \
    --strategy-path /freqtrade/user_data/strategies_jks \
    --config /freqtrade/user_data/configs/$CFGDIR/$tag.json \
    --timerange $TR --cache none --enable-protections \
    --export trades > $RUN/$tag.txt 2>&1
  local z=$(ls $rdir/*.zip 2>/dev/null | head -1)
  [ -n "$z" ] && mv "$z" $RUN/$tag.zip
  rm -rf $rdir
  echo "[$(date -u +%T)] $tag" >> $RUN/_progress.log
}
i=0
for CFG in $B/configs/$CFGDIR/*.json; do
  run_cfg $CFG &
  i=$((i+1)); [ $((i % 3)) -eq 0 ] && wait
done
wait
touch $RUN/done.flag
