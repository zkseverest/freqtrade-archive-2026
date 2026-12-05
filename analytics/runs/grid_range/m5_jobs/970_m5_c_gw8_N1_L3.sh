#!/bin/bash
# m5 it31 (бриф §13.1): контроль — носитель gw8 без ML, без стопа N1, плечо 3
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
bash runs/m5_ft36c.sh m5_c_gw8_N1_L3 gw8 '{"sl_mode": "off", "leverage": 3, "liq_log": true}'
