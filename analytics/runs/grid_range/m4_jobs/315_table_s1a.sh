#!/bin/bash
# m4 it25: таблица ступени 1 A (№ 1, 6, 9; строки B — какие готовы)
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m4_table.py --nums 1 6 9 --out m4_table_s1a
