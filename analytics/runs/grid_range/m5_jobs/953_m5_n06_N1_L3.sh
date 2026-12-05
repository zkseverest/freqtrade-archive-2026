#!/bin/bash
# m5 it31 (бриф §13.1): № 6 N1 (без стопа) × плечо 3
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
bash runs/m3_ft36.sh m5_n06_N1_L3 6 36 '{"sl_mode": "off", "leverage": 3, "liq_log": true}'
