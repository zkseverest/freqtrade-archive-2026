#!/bin/bash
# m3 (бриф §10.2): метрики «как во FreqUI» единых прогонов 36 пар П2 / П3 (№ 1, № 6) — доход на K, пик маржи, просадка; без PNG.
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m3_view.py --map ft36_map.json --suffix _ft36 --no-png
