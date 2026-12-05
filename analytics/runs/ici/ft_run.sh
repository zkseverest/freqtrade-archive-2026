#!/bin/bash
# ICI ступень 3 (ВПС2): бэктест freqtrade узла движком ICIBaseline (strategies_ici/), данные — те же, что у стенда (runs/grid_m7/data).
#   bash analytics/runs/ici/ft_run.sh <tag> '<json блока ici>' [пары через , без /USDT] [timerange 20200101-20260930]
# Прогрев (#44): --timerange от начала истории (как стенд), входы с ici.trade_from (2022-01-01). Detail 1h.
# Результат: backtest_results/ici/<tag>.zip, лог runs/ici/ft/<tag>.txt. Переменные: CPUS (3), MEM (3000m).
set -u
R=/root/freqtrade-ai
IMG=${IMG:-freqtrade-ai-freqtrade-freqai:latest}
TAG=$1; ICI=$2; PAIRS=${3:-}; TR=${4:-20200101-20260930}
BT=$R/runs/ici/ft
mkdir -p $BT $R/backtest_results/ici && chmod 777 $BT $R/backtest_results/ici
RDIR=$R/backtest_results/_tmp_ici_$TAG; rm -rf $RDIR; mkdir -p $RDIR; chmod 777 $RDIR
python3 $R/analytics/runs/ici/ft_cfg.py $R/analytics/runs/ici/ft_config.json $BT/$TAG.json "$ICI" "$PAIRS" || exit 1
docker run --rm --name ici_ft --cpus=${CPUS:-3} --memory=${MEM:-3000m} --dns 1.1.1.1 \
  -v $R/strategies_ici:/freqtrade/user_data/strategies_ici \
  -v $R/analytics:/home/dev/trade/analytics \
  -v $R/runs/grid_m7/data:/freqtrade/user_data/data \
  -v $BT:/freqtrade/user_data/configs_ici \
  -v $RDIR:/freqtrade/user_data/backtest_results \
  -e PYTHONPATH=/home/dev/trade \
  $IMG backtesting --strategy ICIBaseline --strategy-path /freqtrade/user_data/strategies_ici \
    --config /freqtrade/user_data/configs_ici/$TAG.json --timeframe-detail 1h --timerange $TR \
    --export trades --cache none > $BT/$TAG.txt 2>&1
RC=$?
Z=$(ls $RDIR/*.zip 2>/dev/null | head -1)
if [ -n "$Z" ]; then
  mv "$Z" $R/backtest_results/ici/$TAG.zip; rm -rf $RDIR
  echo "OK $TAG → backtest_results/ici/$TAG.zip"
  grep -E "Total/Daily Avg Trades|Absolute profit|Profit factor" $BT/$TAG.txt | head -4
else
  echo "FAIL $TAG (код $RC)"; tail -25 $BT/$TAG.txt
fi
echo done > $BT/$TAG.done
