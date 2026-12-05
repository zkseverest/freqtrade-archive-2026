#!/bin/bash
# m4 it27 (бриф §12.3, ступень 2): № 4 B2 (1 × 0.75 — одна докупка, лучший вариант ступени 1) × A1
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_run2.sh m4_n04_B2_A1 4 '{"max_adds": 1, "step": 0.75, "lev_mode": "atr", "lev_cap": 10, "lev_min": 3, "lev_reserve": 1.0, "liq_log": true}'
