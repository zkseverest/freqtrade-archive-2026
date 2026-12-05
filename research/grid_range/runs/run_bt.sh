#!/bin/bash
# Grid-Range: бэктест freqtrade одного конфига (ВПС3 research-контур / ВПС2). Detail 1h, экспорт сделок, zip → backtest_results/grid/.
#   bash runs/run_bt.sh <config.json> <tag> [timerange 20220101-20260101] ; переменные: WARMUP (мес., по умолчанию 12), CPUS, MEM, EXTRA
# Прогрев (#44): --timerange сдвигается назад на WARMUP месяцев, входы запрещены до начала окна через grid.trade_from (копия конфига).
set -u
R=${R:-/home/dev/research/grid_range}
DATA=${DATA:-/home/dev/research/mr_range/data}
IMG=${IMG:-user-data-ai-freqtrade-freqai:latest}
CFG=$1; TAG=$2; TR=${3:-20220101-20260101}; WARMUP=${WARMUP:-12}
S0=${TR%-*}; E0=${TR#*-}
TRADE_FROM="${S0:0:4}-${S0:4:2}-${S0:6:2}"
TR2="$(date -d "$TRADE_FROM -$WARMUP months" +%Y%m%d)-${E0}"
mkdir -p $R/backtest_results/grid $R/runs/bt && chmod -R a+rwX $R/backtest_results $R/runs/bt 2>/dev/null
RDIR=$R/backtest_results/_tmp_$TAG; rm -rf $RDIR; mkdir -p $RDIR; chmod 777 $RDIR
python3 - "$CFG" "$TRADE_FROM" "$R/runs/bt/${TAG}.json" <<'EOF'
import json, sys
c = json.load(open(sys.argv[1])); c["grid"]["trade_from"] = sys.argv[2]; json.dump(c, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)
EOF
docker run --rm --cpus=${CPUS:-1} --memory=${MEM:-1500m} --dns 1.1.1.1 \
  -v $R/strategies_grid:/freqtrade/user_data/strategies_grid \
  -v $R/analytics:/home/dev/trade/analytics \
  -v $DATA:/freqtrade/user_data/data \
  -v $R/runs/bt:/freqtrade/user_data/configs_grid \
  -v $RDIR:/freqtrade/user_data/backtest_results \
  -e PYTHONPATH=/home/dev/trade \
  $IMG backtesting --strategy GridRangeBaseline --strategy-path /freqtrade/user_data/strategies_grid \
    --config /freqtrade/user_data/configs_grid/${TAG}.json --timeframe-detail 1h --timerange $TR2 \
    --export trades --cache none ${EXTRA:-} > $R/runs/bt/${TAG}.txt 2>&1
Z=$(ls $RDIR/*.zip 2>/dev/null | head -1)
if [ -n "$Z" ]; then mv "$Z" $R/backtest_results/grid/${TAG}.zip; rm -rf $RDIR; echo "OK $TAG → backtest_results/grid/${TAG}.zip"
  grep -E "trade_from|Loading data from|Profit factor|Total/Daily Avg Trades|Absolute profit|Max % of account underwater|Absolute Drawdown \(Account\)" $R/runs/bt/${TAG}.txt | head -8
else echo "FAIL $TAG"; tail -20 $R/runs/bt/${TAG}.txt; fi
