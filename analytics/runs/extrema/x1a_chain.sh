#!/usr/bin/env bash
# x1a (бриф §3 x1, часть 1): 5 детекторов × 2 стороны × сетка E / F (переворот / тейк / трейлинг × стопы) + контроль
# «переворот без стопа», барьер 120 ч, без фильтров — 130 узлов на 2h, 36 пар.
set -uo pipefail
cd /root/freqtrade-ai
D=runs/extrema/stand
mkdir -p $D/x1 && chmod 777 $D/x1
bash analytics/runs/extrema/stand_run.sh x1a_gen gen --set x1a --file $D/x1/nodes_x1a.txt
bash analytics/runs/extrema/stand_run.sh x1a sweep --data runs/grid_m7/data/binance/futures --out $D/x1 --tag x1a \
    --nodes @$D/x1/nodes_x1a.txt
bash analytics/runs/extrema/stand_run.sh x1a_rep report --out $D/x1 --tag x1a
