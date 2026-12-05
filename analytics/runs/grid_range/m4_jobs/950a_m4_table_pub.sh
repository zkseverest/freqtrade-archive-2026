#!/bin/bash
# m4 it29: итоговая таблица m4 с Filename FreqUI (карта out/m4/publish_map.json, 69 единых результатов) — без расчётов freqtrade
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m4_table.py --nums 1 6 9 2 4 7 11 13 15 --out m4_table | tail -2
