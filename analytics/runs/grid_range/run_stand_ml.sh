#!/bin/bash
# Grid-Range M: офлайн-стенд с осью ml (ВПС3) — как run_stand.sh + каталог дампов предсказаний runs/pred → analytics/runs/grid_range/pred.
#   bash runs/run_stand_ml.sh --tag m1_A1_g --years 2022-2026 --nodes ... --pred-dir analytics/runs/grid_range/pred/<id>[,...] [--placebo 1000 --placebo-kind ml]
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
  -w /home/dev/trade --entrypoint python $IMG analytics/runs/grid_range/grid_stand.py "$@"
