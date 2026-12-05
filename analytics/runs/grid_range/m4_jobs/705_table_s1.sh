#!/bin/bash
# m4 it26: таблица ступени 1 полностью (№ 1, 6, 9: A и B)
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m4_table.py --nums 1 6 9 --out m4_table_s1 | tail -3
