#!/bin/bash
# m3 (бриф §10.3): регрессия движка GridRangePredFile после правок m3 — liq_log вкл, пауза выкл, плечо 3, узел № 1, BTC + ZEC = m2 (m2_rc01_p1.zip) бит-в-бит.
set -u
cd /home/dev/research/grid_range
export R=$PWD
GX='{"liq_log": true}' bash runs/run_chunks_m3.sh m3_rg_liq 1 "BTC ZEC"
CPUS=1 MEM=1000m bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m2_ftcheck.py regress --a /home/dev/trade/backtest_results/grid/m2_rc01_p1.zip \
  --b /home/dev/trade/backtest_results/grid/m3_rg_liq_p1.zip
echo "строк LIQ: $(grep -c 'LIQ|' runs/bt/m3_rg_liq_p1.txt)"
grep 'LIQ|' runs/bt/m3_rg_liq_p1.txt | head -3
