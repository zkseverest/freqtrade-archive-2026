#!/bin/bash
# m4 it26: промежуточная таблица ступени 1 B (№ 1, 6 полностью; № 9 — готовые строки) — выбор вариантов B для ступени 2
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m4_table.py --nums 1 6 9 --out m4_table_s1b
