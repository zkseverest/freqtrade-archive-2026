#!/bin/bash
# m4 it24: повтор m4_n01_A2 правилом с округлением цены ликвидации до шага (первый прогон → m4_n01_A2_v1)
set -u
cd /home/dev/research/grid_range
export R=$PWD
[ -f backtest_results/grid/m4_n01_A2.zip ] && mv backtest_results/grid/m4_n01_A2.zip backtest_results/grid/m4_n01_A2_v1.zip
[ -f runs/bt/m4_n01_A2.txt ] && mv runs/bt/m4_n01_A2.txt runs/bt/m4_n01_A2_v1.txt
bash runs/m4_run2.sh m4_n01_A2 1 '{"lev_mode": "atr", "lev_cap": 15, "lev_min": 3, "lev_reserve": 1.0, "liq_log": true}'
