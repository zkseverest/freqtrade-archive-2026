#!/bin/bash
# m4 it24 (бриф §12.2): № 1 A1 (плечо от ATR, потолок 10) + приёмка A0 (нарушения / ликвидации → остановка очереди)
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_run.sh m4_n01_A1 1 '{"lev_mode": "atr", "lev_cap": 10, "lev_min": 3, "lev_reserve": 1.0, "liq_log": true}'
