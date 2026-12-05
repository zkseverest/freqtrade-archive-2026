#!/bin/bash
# m4 it24: повтор m4_n01_A1 правилом с округлением цены ликвидации до шага (первый прогон → m4_n01_A1_v1)
set -u
cd /home/dev/research/grid_range
export R=$PWD
[ -f backtest_results/grid/m4_n01_A1.zip ] && mv backtest_results/grid/m4_n01_A1.zip backtest_results/grid/m4_n01_A1_v1.zip
[ -f runs/bt/m4_n01_A1.txt ] && mv runs/bt/m4_n01_A1.txt runs/bt/m4_n01_A1_v1.txt
bash runs/m4_run2.sh m4_n01_A1 1 '{"lev_mode": "atr", "lev_cap": 10, "lev_min": 3, "lev_reserve": 1.0, "liq_log": true}'
