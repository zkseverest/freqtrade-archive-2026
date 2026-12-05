#!/bin/bash
# m4 it25 (бриф §12.2): № 1 A4 — плацебо: плечи A1 перемешаны между сделками, сид 44
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_run.sh m4_n01_A4s44 1 '{"lev_mode": "file", "lev_file": "/freqtrade/user_data/strategies_grid/grid_m4/lev_n01_s44.csv", "lev_min": 3, "liq_log": true}'
