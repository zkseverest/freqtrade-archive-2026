#!/bin/bash
# m4 it26 (бриф §12.3): № 9 B3 (2 × 1.125) × плечо A1
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_run.sh m4_n09_B3_A1 9 '{"max_adds": 2, "step": 1.125, "lev_mode": "atr", "lev_cap": 10, "lev_min": 3, "lev_reserve": 1.0, "liq_log": true}'
