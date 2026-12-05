#!/usr/bin/env bash
# x2a (бриф §3 x2): сочетания двух D-осей из прошедших по одной (карта осей x1) на том же носителе × выходе, 2h, 36 пар.
set -uo pipefail
cd /root/freqtrade-ai
D=runs/extrema/stand
mkdir -p $D/x2 && chmod 777 $D/x2
bash analytics/runs/extrema/stand_run.sh x2a_gen gen --set x2a --axes $D/x1/axes_x1.csv --file $D/x2/nodes_x2a.txt
bash analytics/runs/extrema/stand_run.sh x2a sweep --data runs/grid_m7/data/binance/futures --out $D/x2 --tag x2a \
    --nodes @$D/x2/nodes_x2a.txt
cp $D/x1/nodes_x1a.json $D/x1/nodes_x1b.json $D/x2/
bash analytics/runs/extrema/stand_run.sh x2a_rep axes --out $D/x2 --tag x2a --src x1a,x1b,x2a
