#!/bin/bash
# m4 it25 (бриф §12.2): A3 — медиана плеч A1; A4 — плечи A1 перемешаны между сделками (сиды 42 / 44) → CSV в strategies_grid/grid_m4
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m4_mklev.py --nums 1 6 9 | tee runs/m4_mklev.txt
grep -q MKLEV_OK runs/m4_mklev.txt || { touch runs/m4_chain.stop; exit 2; }
mkdir -p strategies_grid/grid_m4 && cp out/m4/lev_n*_s*.csv strategies_grid/grid_m4/ && ls strategies_grid/grid_m4/
