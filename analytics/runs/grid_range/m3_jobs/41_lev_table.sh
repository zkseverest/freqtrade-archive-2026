#!/bin/bash
# m3 (бриф §10.3): таблица плеча 3 / 5 / 10 с ликвидациями (повтор: цена ликвидации — из лога движка LIQ, в экспорте сделок её нет).
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m3_lev.py --nums 1 2 4 6 7 9 11 13 15
