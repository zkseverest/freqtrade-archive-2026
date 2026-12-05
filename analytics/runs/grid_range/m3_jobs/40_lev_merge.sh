#!/bin/bash
# m3 (бриф §10.3): слияние частей прогонов плеча 5 / 10 (18 единых результатов) и таблица плеча 3 / 5 / 10 с ликвидациями.
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_merge.py --batch analytics/runs/grid_range/out/m3/merge_spec_lev.json --map merge_map_lev.json
CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m3_lev.py --nums 1 2 4 6 7 9 11 13 15
