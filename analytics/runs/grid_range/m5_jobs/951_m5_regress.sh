#!/bin/bash
# m5 it30: регрессии — движок (sl_mode atr, fixed 3, № 1, BTC + ZEC = m2 бит-в-бит) и стенд (узлы m2_s, сделки = out/m2_s бит-в-бит)
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
GX='{"liq_log": true}' bash runs/run_chunks_m3.sh m5_rg_liq 1 "BTC ZEC"
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_ftcheck.py regress --a /home/dev/trade/backtest_results/grid/m2_rc01_p1.zip \
  --b /home/dev/trade/backtest_results/grid/m5_rg_liq_p1.zip | tee runs/m5_regress.txt
grep -q REGRESS_OK runs/m5_regress.txt || { echo "REGRESS_FAIL — остановка"; touch runs/m4_chain.stop; exit 2; }
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m5_rg_s --years 2022-2026 --workers 1 --nodes $A/nodes_m2_s.json --pred-dir $A/pred/m2_top15 > runs/m5_rg_s.log 2>&1
tail -1 runs/m5_rg_s.log
CPUS=1 MEM=1500m bash runs/run_py_m3.sh $A/gl_m5_check.py --a m2_s --b m5_rg_s | tee runs/m5_stand_reg.txt
grep -q STAND_REG_OK runs/m5_stand_reg.txt || { echo "STAND_REG_FAIL — остановка"; touch runs/m4_chain.stop; exit 2; }
