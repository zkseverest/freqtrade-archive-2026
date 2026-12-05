#!/bin/bash
# Grid 1h, часть 7 (ВПС2, фабрика Grid_1h4h_P7): офлайн-стенд в контейнере freqtrade — по умолчанию gc_stand.py (стенд части 5; STAND=ge_stand.py — копия части 7 с гейтами по сторонам).
# Копия на ВПС2 — runs/grid_1h4h_p7/run_stand.sh (образец — runs/grid_1h4h_p6/run_stand.sh). Ресурсы CPUS (4), MEM (4g) — бриф §4 (ВПС2 общий: --workers 4).
#   bash runs/grid_1h4h_p7/run_stand.sh --tf 1h --tag e_0a --years 2022-2026 --workers 4 --nodes analytics/runs/grid_range/nodes_e_0a.json
set -u
R=${R:-/root/freqtrade-ai}
IMG=${IMG:-freqtrade-ai-freqtrade-freqai:latest}
OUT=$R/analytics/runs/grid_range/out
mkdir -p $OUT && chmod -R a+rwX $OUT 2>/dev/null
docker run --rm --cpus=${CPUS:-4} --memory=${MEM:-4g} --network none \
  -v $R/analytics:/home/dev/trade/analytics \
  -v $R/data:/home/dev/trade/user-data-ai/data:ro \
  -v $R/runs/grid_1h4h:/home/dev/trade/runs/grid_1h4h:ro \
  -v $R/runs/grid_1h4h_p7:/home/dev/trade/runs/grid_1h4h_p7 \
  -e GRID_XFLAT=${GRID_XFLAT:-/home/dev/trade/analytics/runs/grid_range/out/c_x/ranks_1h.parquet} \
  -e GRID_XCACHE=${GRID_XCACHE:-} \
  -e PYTHONPATH=/home/dev/trade -e PYTHONUNBUFFERED=1 -e GRID_SLIP=${GRID_SLIP:-0.0002} -e GRID_PHASE=${GRID_PHASE:-} \
  -e GRID_M5_COLS=${GRID_M5_COLS:-1} -e GRID_PLC_K2E=${GRID_PLC_K2E:-} -e GRID_MMR=${GRID_MMR:-/home/dev/trade/analytics/runs/grid_range/gv_mmr.json} \
  -e GRID_P4_COLS=${GRID_P4_COLS:-1} -e GRID_PLC_FULL=${GRID_PLC_FULL:-} \
  -w /home/dev/trade --entrypoint python $IMG analytics/runs/grid_range/${STAND:-gc_stand.py} "$@"
