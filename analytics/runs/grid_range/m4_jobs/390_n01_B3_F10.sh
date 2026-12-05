#!/bin/bash
# m4 it26 (бриф §12.3): № 1 B3 (2 × 1.125) × плечо F10
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m4_run.sh m4_n01_B3_F10 1 '{"max_adds": 2, "step": 1.125, "leverage": 10, "liq_log": true}'
