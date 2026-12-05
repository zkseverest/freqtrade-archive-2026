#!/bin/bash
# m4 it24 (бриф §12.2 A0(а)): регрессия движка после правок m4 — lev_mode fixed 3, liq_log вкл, узел № 1, BTC + ZEC = m2 (m2_rc01_p1.zip) бит-в-бит;
# строки LIQ = m3 (m3_rg_liq_p1), строки LIQX — на каждое исполнение. Провал — остановка очереди.
set -u
cd /home/dev/research/grid_range
export R=$PWD
GX='{"liq_log": true}' bash runs/run_chunks_m3.sh m4_rg_liq 1 "BTC ZEC"
CPUS=1 MEM=1000m bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m2_ftcheck.py regress --a /home/dev/trade/backtest_results/grid/m2_rc01_p1.zip \
  --b /home/dev/trade/backtest_results/grid/m4_rg_liq_p1.zip | tee runs/m4_regress.txt
echo "строк LIQ: $(grep -c 'LIQ|' runs/bt/m4_rg_liq_p1.txt), LIQX: $(grep -c 'LIQX|' runs/bt/m4_rg_liq_p1.txt), LEV: $(grep -c 'LEV|' runs/bt/m4_rg_liq_p1.txt)"
diff <(grep -o 'LIQ|.*' runs/bt/m3_rg_liq_p1.txt) <(grep -o 'LIQ|.*' runs/bt/m4_rg_liq_p1.txt) > /dev/null && echo "LIQ_SAME (строки LIQ = m3)" || echo "LIQ_DIFF"
grep -o 'LIQX|.*' runs/bt/m4_rg_liq_p1.txt | head -4
grep -q REGRESS_OK runs/m4_regress.txt || { echo "REGRESS_FAIL — очередь остановлена"; touch runs/m4_chain.stop; exit 2; }
