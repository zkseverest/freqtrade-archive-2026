#!/bin/bash
# m4 it25 (бриф §12.2): № 1 A2 — плечо от ATR, потолок 15; приёмка A0 по логу
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_run.sh m4_n01_A2 1 '{"lev_mode": "atr", "lev_cap": 15, "lev_min": 3, "lev_reserve": 1.0, "liq_log": true}'
