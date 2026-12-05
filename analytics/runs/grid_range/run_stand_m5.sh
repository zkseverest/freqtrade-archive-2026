#!/bin/bash
# Grid-Range m5 (бриф §13): офлайн-стенд с осью ml (как run_stand_ml.sh) + окружение m5: GRID_MMR (ставки поддерживающей маржи пар, out/m5/mmr.json — модель ликвидации),
# GRID_M5_COLS=1 (колонки re / legs_h в trades.feather — перезаходы и пик маржи). DATA — каталог данных (ETH/BTC: $R/data_ethbtc).
#   CPUS=2 MEM=1500m bash runs/run_stand_m5.sh --tag m5_S --years 2022-2026 --nodes ... --pred-dir analytics/runs/grid_range/pred/m2_top15 [--placebo 200 --placebo-kind exit]
set -u
R=${R:-/home/dev/research/grid_range}
DATA=${DATA:-/home/dev/research/mr_range/data}
IMG=${IMG:-user-data-ai-freqtrade-freqai:latest}
mkdir -p $R/out && chmod -R a+rwX $R/out 2>/dev/null
docker run --rm --cpus=${CPUS:-1} --memory=${MEM:-1300m} --network none \
  -v $R/analytics:/home/dev/trade/analytics \
  -v $DATA:/home/dev/trade/user-data-ai/data \
  -v $R/out:/home/dev/trade/analytics/runs/grid_range/out \
  -v $R/runs/pred:/home/dev/trade/analytics/runs/grid_range/pred \
  -e PYTHONPATH=/home/dev/trade -e PYTHONUNBUFFERED=1 -e GRID_SLIP=${GRID_SLIP:-0.0002} -e GRID_PHASE=${GRID_PHASE:-} \
  -e GRID_MMR=/home/dev/trade/analytics/runs/grid_range/out/m5/mmr.json -e GRID_M5_COLS=1 \
  -w /home/dev/trade --entrypoint python $IMG analytics/runs/grid_range/grid_stand.py "$@"
