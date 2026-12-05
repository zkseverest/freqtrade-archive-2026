#!/bin/bash
# m4: пробный прогон таблицы §12.5 на строках № 1 (опорные m3 + готовые m4) — проверка скрипта до основных таблиц
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m4_table.py --nums 1 --out m4_table_test
