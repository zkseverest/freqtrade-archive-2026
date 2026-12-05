#!/bin/bash
# m4 it25 (бриф §12.2): № 9 A3 — фикс = медиана плеч A1 (то же среднее плечо без связи с ATR)
set -u
cd /home/dev/research/grid_range
export R=$PWD
M=$(python3 -c "import json; print(json.load(open('out/m4/lev_assign.json'))['9']['median'])")
echo "медиана A1: $M"
bash runs/m4_run.sh m4_n09_A3 9 "{\"leverage\": $M, \"liq_log\": true}"
