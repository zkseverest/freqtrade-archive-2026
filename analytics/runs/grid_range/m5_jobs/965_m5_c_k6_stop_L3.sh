#!/bin/bash
# m5 it31 (бриф §13.1): контроль — носитель k6 без ML, стоп 3.5 ATR (опора), плечо 3
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
bash runs/m5_ft36c.sh m5_c_k6_stop_L3 k6 '{"leverage": 3, "liq_log": true}'
