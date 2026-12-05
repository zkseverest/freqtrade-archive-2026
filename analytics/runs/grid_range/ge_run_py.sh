#!/bin/bash
# Grid 1h, часть 7 (ВПС2, фабрика Grid_1h4h_P7, фаза ML): python-скрипт аналитики / ML в контейнере freqtrade (pandas / pyarrow / xgboost). Копия на ВПС2 — runs/grid_1h4h_p7/run_py.sh
# (образец — runs/grid_1h4h_p6/run_py.sh; кэш признаков части 1 — runs/grid_1h4h/ml_ws только чтение; runs/grid_1h4h_p7 — запись; части 2–6 — только чтение).
#   CPUS=4 MEM=4g bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_labels.py …
# Ресурсы: CPUS (1), MEM (1500m); XGBoost — nthread ≤ 4 (бриф §4).
set -u
R=${R:-/root/freqtrade-ai}
IMG=${IMG:-freqtrade-ai-freqtrade-freqai:latest}
OUT=$R/analytics/runs/grid_range/out
mkdir -p $OUT $R/analytics/runs/grid_range/pred_h $R/runs/grid_1h4h_p7 && chmod -R a+rwX $OUT $R/runs/grid_1h4h_p7 2>/dev/null
chmod a+rwX $R/analytics/runs/grid_range/pred_h 2>/dev/null
docker run --rm --cpus=${CPUS:-1} --memory=${MEM:-1500m} --network none \
  -v $R/analytics:/home/dev/trade/analytics \
  -v $R/data:/home/dev/trade/user-data-ai/data:ro \
  -v $R/backtest_results:/home/dev/trade/backtest_results \
  -v $R/runs/grid_1h4h_p7:/home/dev/trade/runs/grid_1h4h_p7 \
  -v $R/runs/grid_1h4h_p6:/home/dev/trade/runs/grid_1h4h_p6:ro \
  -v $R/runs/grid_1h4h_p5:/home/dev/trade/runs/grid_1h4h_p5:ro \
  -v $R/runs/grid_1h4h_p2:/home/dev/trade/runs/grid_1h4h_p2:ro \
  -v $R/runs/grid_1h4h:/home/dev/trade/runs/grid_1h4h:ro \
  -v $R/strategies_gs:/home/dev/trade/strategies_gs:ro \
  -e PYTHONPATH=/home/dev/trade -e PYTHONUNBUFFERED=1 -e GRID_SLIP=${GRID_SLIP:-0.0002} -e FL_N_JOBS=${FL_N_JOBS:-1} \
  -e GRID_XFLAT=${GRID_XFLAT:-/home/dev/trade/analytics/runs/grid_range/out/c_x/ranks_1h.parquet} \
  -e GRID_MMR=${GRID_MMR:-/home/dev/trade/analytics/runs/grid_range/gv_mmr.json} -e GRID_M5_COLS=${GRID_M5_COLS:-1} \
  -e GRID_P4_COLS=${GRID_P4_COLS:-1} -e GRID_XCACHE=${GRID_XCACHE:-} -w /home/dev/trade --entrypoint python $IMG "$@"
