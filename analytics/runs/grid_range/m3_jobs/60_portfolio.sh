#!/bin/bash
# m3 (бриф §10.4): портфели Grid (№ 1, 2, 6, 9; плечо 3 / 5 / 10) + MR-Range (bot41 / bot42 / bot43).
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m3_portfolio.py
