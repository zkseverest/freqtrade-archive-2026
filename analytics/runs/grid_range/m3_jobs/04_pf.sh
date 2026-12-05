#!/bin/bash
# m3 (бриф §10.2): портфельная ось стенда — П2 лимит позиций {10, 15, 20}, П3 пауза 24 / 48 ч (входы; входы + докупки) на № 1, 2, 6, 8, 9;
# П5 вето воскресенья / 00 UTC на № 1, 2, 5, 8; плацебо 200 розыгрышей; регрессия «оси выкл = стенд».
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_pf.py --tag m3_pf --p23 1 2 6 8 9 --p5 1 2 5 8 --draws 200
