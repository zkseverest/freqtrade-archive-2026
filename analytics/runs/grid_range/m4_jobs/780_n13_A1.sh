#!/bin/bash
# m4 it27 (бриф §12.1, ступень 2): № 13 A1 — плечо от ATR, потолок 10 (опора для B × A1 / A2 ступени 2)
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_run2.sh m4_n13_A1 13 '{"lev_mode": "atr", "lev_cap": 10, "lev_min": 3, "lev_reserve": 1.0, "liq_log": true}'
