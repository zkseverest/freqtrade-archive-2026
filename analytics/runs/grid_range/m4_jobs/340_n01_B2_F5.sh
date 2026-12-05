#!/bin/bash
# m4 it26 (бриф §12.3): № 1 B2 (1 × 0.75) × плечо F5
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_run.sh m4_n01_B2_F5 1 '{"max_adds": 1, "step": 0.75, "leverage": 5, "liq_log": true}'
