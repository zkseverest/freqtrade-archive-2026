#!/bin/bash
# m4 it25 (бриф §12.2): № 6 A3 — фикс = медиана плеч A1 (то же среднее плечо без связи с ATR)
set -u
cd /home/dev/research/grid_range
export R=$PWD
M=$(python3 -c "import json; print(json.load(open('out/m4/lev_assign.json'))['6']['median'])")
echo "медиана A1: $M"
bash runs/m4_run.sh m4_n06_A3 6 "{\"leverage\": $M, \"liq_log\": true}"
