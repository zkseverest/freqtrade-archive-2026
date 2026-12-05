#!/bin/bash
# Extrema_Swing x4 (ВПС2): бэктест freqtrade узла движком ExtremaSwingBaseline (strategies_extrema/), данные — те же, что у стенда.
#   bash analytics/runs/extrema/xs_ft_run.sh <tag> '<строка узла>' [пары через , без /USDT] [timerange 20200101-20260930] [плечо]
# Прогрев (#44): --timerange от начала истории (как стенд), входы с xs.trade_from (2022-01-01). Detail 1h. Класс — по ТФ узла
# (2h — ExtremaSwingBaseline, 4h — ExtremaSwingBaseline4h). Ждёт MemAvailable ≥ 3000 МБ и отсутствия своего контейнера.
# Результат: backtest_results/extrema/<tag>.zip, лог runs/extrema/ft/<tag>.txt, флаг <tag>.done / <tag>.fail.
set -u
R=/root/freqtrade-ai
IMG=${IMG:-freqtrade-ai-freqtrade-freqai:latest}
TAG=$1; NODE=$2; PAIRS=${3:-}; TR=${4:-20200101-20260930}; LEV=${5:-3}
BT=$R/runs/extrema/ft
mkdir -p $BT $R/backtest_results/extrema && chmod 777 $BT $R/backtest_results/extrema
rm -f $BT/$TAG.done $BT/$TAG.fail
waited=0
while true; do
  mem=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)
  busy=$(docker ps --format '{{.Names}}' | grep -c '^extrema_' || true)
  [[ "$mem" -ge 3000 && "$busy" -eq 0 ]] && break
  [[ "$waited" -ge 5400 ]] && { echo "нет памяти: $mem МБ" > $BT/$TAG.fail; exit 2; }
  sleep 15; waited=$((waited + 15))
done
TF=$(echo "$NODE" | sed -E 's/.*\|tf=([0-9a-z]+)\|.*/\1/')
STRAT=ExtremaSwingBaseline; [ "$TF" = "4h" ] && STRAT=ExtremaSwingBaseline4h
# цикл 3: узлы Z (строка «z=…») — исполнитель ExtremaSwingZ того же файла; цикл 4: ТФ проверяется после префикса — tf=4h → ExtremaSwingZ4h
if [[ "$NODE" == z=* ]]; then
  STRAT=ExtremaSwingZ; [ "$TF" = "4h" ] && STRAT=ExtremaSwingZ4h
fi
# detail: по умолчанию 1h (как цикл 2); DETAIL= (пусто) — без detail (узлы 1h: исполнение по барам ТФ, как стенд)
DETAIL=${DETAIL-1h}
DETAIL_ARG=""; [ -n "$DETAIL" ] && DETAIL_ARG="--timeframe-detail $DETAIL"
RDIR=$R/backtest_results/_tmp_xs_$TAG; rm -rf $RDIR; mkdir -p $RDIR; chmod 777 $RDIR
python3 $R/analytics/runs/extrema/xs_ft_cfg.py $R/analytics/runs/extrema/ft_config.json $BT/$TAG.json "$NODE" "$PAIRS" "$LEV" || exit 1
echo "$(date -u '+%F %T') старт $STRAT (MemAvailable $mem МБ, ждал $waited с)" > $BT/$TAG.txt
docker run --rm --name extrema_ft_$TAG --cpus=${CPUS:-3} --memory=${MEM:-3000m} --dns 1.1.1.1 \
  -v $R/strategies_extrema:/freqtrade/user_data/strategies_extrema \
  -v $R/analytics:/home/dev/trade/analytics \
  -v $R/runs/grid_m7/data:/freqtrade/user_data/data \
  -v $BT:/freqtrade/user_data/configs_extrema \
  -v $RDIR:/freqtrade/user_data/backtest_results \
  -e PYTHONPATH=/home/dev/trade \
  $IMG backtesting --strategy $STRAT --strategy-path /freqtrade/user_data/strategies_extrema \
    --config /freqtrade/user_data/configs_extrema/$TAG.json ${DETAIL_ARG} --timerange $TR \
    --export trades --cache none >> $BT/$TAG.txt 2>&1
RC=$?
Z=$(ls $RDIR/*.zip 2>/dev/null | head -1)
if [ -n "$Z" ]; then
  mv "$Z" $R/backtest_results/extrema/$TAG.zip; rm -rf $RDIR
  echo "OK $TAG → backtest_results/extrema/$TAG.zip" >> $BT/$TAG.txt
  echo ok > $BT/$TAG.done
else
  echo "FAIL $TAG (код $RC)" >> $BT/$TAG.txt
  echo $RC > $BT/$TAG.fail
fi
