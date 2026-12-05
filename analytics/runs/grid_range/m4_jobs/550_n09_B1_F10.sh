#!/bin/bash
# m4 it26 (бриф §12.3): № 9 B1 (2 × 0.75) × плечо F10
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_run.sh m4_n09_B1_F10 9 '{"max_adds": 2, "step": 0.75, "leverage": 10, "liq_log": true}'
