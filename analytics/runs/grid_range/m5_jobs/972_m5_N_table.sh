#!/bin/bash
# m5 it31: таблица блока N — две просадки, K2 / K2′, длительности, бывшие стопы
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
CPUS=1 MEM=1500m bash runs/run_py_m3.sh $A/gl_m5_equity.py --spec $A/out/m5/n_spec.json --out m5_N_table | tail -40
