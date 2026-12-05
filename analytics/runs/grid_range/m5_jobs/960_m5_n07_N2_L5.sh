#!/bin/bash
# m5 it31 (бриф §13.1): № 7 N2 (без стопа, без барьера) × плечо 5
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
bash runs/m3_ft36.sh m5_n07_N2_L5 7 36 '{"sl_mode": "off", "leverage": 5, "liq_log": true, "hb": 0}'
