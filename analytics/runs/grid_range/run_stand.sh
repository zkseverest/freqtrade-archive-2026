#!/bin/bash
# Grid-Range: офлайн-стенд в контейнере freqtrade (ВПС3). Монтирование как у run_py.sh; ресурсы CPUS (1), MEM (1300m), GRID_SLIP (0.0002; 0 — сверка),
# GRID_PHASE (пусто — свечи ТФ с диска; 0 / 1 — ТФ собраны из 1h со сдвигом 0 / 1 ч — джиттер фазы бара, фабрика f1).
#   bash runs/run_stand.sh --tag v1 --years 2022-2025 --base '{...}' --grid '{...}' [--pairs BTC ZEC] [--workers 1] [--facts]
set -u
R=${R:-/home/dev/research/grid_range}
DATA=${DATA:-/home/dev/research/mr_range/data}
IMG=${IMG:-user-data-ai-freqtrade-freqai:latest}
mkdir -p $R/out && chmod -R a+rwX $R/out 2>/dev/null
docker run --rm --cpus=${CPUS:-1} --memory=${MEM:-1300m} --network none \
  -v $R/analytics:/home/dev/trade/analytics \
  -v $DATA:/home/dev/trade/user-data-ai/data \
  -v $R/out:/home/dev/trade/analytics/runs/grid_range/out \
  -e PYTHONPATH=/home/dev/trade -e PYTHONUNBUFFERED=1 -e GRID_SLIP=${GRID_SLIP:-0.0002} -e GRID_PHASE=${GRID_PHASE:-} \
  -w /home/dev/trade --entrypoint python $IMG analytics/runs/grid_range/grid_stand.py "$@"
