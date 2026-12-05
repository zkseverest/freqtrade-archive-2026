#!/bin/bash
# m4 it27 (бриф §12.3, ступень 2): № 13 B1 (1 × 1.25 — одна докупка, лучший вариант ступени 1) × A2
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_a2.sh m4_n13_B1_A2 13 '{"max_adds": 1, "step": 1.25, "lev_mode": "atr", "lev_cap": 15, "lev_min": 3, "lev_reserve": 1.0, "liq_log": true}'
