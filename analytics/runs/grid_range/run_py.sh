#!/bin/bash
# Grid-Range: запуск python-скрипта аналитики в контейнере freqtrade (на хосте ВПС3 нет pandas).
#   bash runs/run_py.sh analytics/runs/grid_range/grid_report.py --tag base ...
set -u
R=${R:-/home/dev/research/grid_range}
DATA=${DATA:-/home/dev/research/mr_range/data}
IMG=${IMG:-user-data-ai-freqtrade-freqai:latest}
mkdir -p $R/out && chmod -R a+rwX $R/out 2>/dev/null
docker run --rm --cpus=${CPUS:-1} --memory=${MEM:-1500m} --network none \
  -v $R/analytics:/home/dev/trade/analytics \
  -v $DATA:/home/dev/trade/user-data-ai/data \
  -v $R/out:/home/dev/trade/analytics/runs/grid_range/out \
  -v $R/backtest_results:/home/dev/trade/backtest_results \
  -e PYTHONPATH=/home/dev/trade -e PYTHONUNBUFFERED=1 \
  -w /home/dev/trade --entrypoint python $IMG "$@"
