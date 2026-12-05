#!/bin/bash
# m4 it26 (бриф §12.3): № 6 B2 (1 × 0.75) × плечо F5
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_run.sh m4_n06_B2_F5 6 '{"max_adds": 1, "step": 0.75, "leverage": 5, "liq_log": true}'
