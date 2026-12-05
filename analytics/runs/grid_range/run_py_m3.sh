#!/bin/bash
# Grid-Range m3: python-скрипт в контейнере freqtrade, как run_py_ml.sh, + matplotlib из /home/dev/research/m2h_mlexit/pylib (только чтение; скрипт добавляет /pylib
# в КОНЕЦ sys.path — библиотеки образа приоритетнее).
#   CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m3_view.py --map merge_map.json
set -u
R=${R:-/home/dev/research/grid_range}
IMG=${IMG:-user-data-ai-freqtrade-freqai:latest}
mkdir -p $R/out && chmod -R a+rwX $R/out 2>/dev/null
docker run --rm --cpus=${CPUS:-1} --memory=${MEM:-1500m} --network none \
  -v $R/analytics:/home/dev/trade/analytics \
  -v /home/dev/research/mr_range/data:/home/dev/trade/user-data-ai/data \
  -v $R/out:/home/dev/trade/analytics/runs/grid_range/out \
  -v $R/backtest_results:/home/dev/trade/backtest_results \
  -v /home/dev/research/mr_range/backtest_results:/home/dev/trade/backtest_results_mr:ro \
  -v $R/runs/pred:/home/dev/trade/analytics/runs/grid_range/pred \
  -v $R/runs/bt:/home/dev/trade/runs_bt:ro \
  -v /home/dev/research/m2h_mlexit/pylib:/pylib:ro \
  -e PYTHONPATH=/home/dev/trade -e PYTHONUNBUFFERED=1 -e GRID_SLIP=${GRID_SLIP:-0.0002} -e MPLCONFIGDIR=/tmp/mpl \
  -w /home/dev/trade --entrypoint python $IMG "$@"
