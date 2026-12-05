#!/bin/bash
# m4 it24: регрессия после правки шага цены (шаг сделки из истории свечей, как Backtesting.get_pair_precision) — fixed 3, № 1, BTC + ZEC = m2 бит-в-бит
set -u
cd /home/dev/research/grid_range
export R=$PWD
GX='{"liq_log": true}' bash runs/run_chunks_m3.sh m4_rg3_liq 1 "BTC ZEC"
CPUS=1 MEM=1000m bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m2_ftcheck.py regress --a /home/dev/trade/backtest_results/grid/m2_rc01_p1.zip \
  --b /home/dev/trade/backtest_results/grid/m4_rg3_liq_p1.zip | tee runs/m4_regress3.txt
grep -q REGRESS_OK runs/m4_regress3.txt || { echo "REGRESS_FAIL — очередь остановлена"; touch runs/m4_chain.stop; exit 2; }
