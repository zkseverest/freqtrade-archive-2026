#!/usr/bin/env bash
# x1b (бриф §3 x1, часть 2): оси D1–D8 по одному значению + контрольные строки + барьер 48 / 240 ч на zz20hl / ext6 × L / S
# при трёх опорных выходах (rev стоп 2, take 2 / 4, trail 2), барьер 120 ч — 312 узлов на 2h, 36 пар.
set -uo pipefail
cd /root/freqtrade-ai
D=runs/extrema/stand
mkdir -p $D/x1 && chmod 777 $D/x1
bash analytics/runs/extrema/stand_run.sh x1b_gen gen --set x1b --refs "rev:2:0;take:2:4;trail:2:0" --file $D/x1/nodes_x1b.txt
bash analytics/runs/extrema/stand_run.sh x1b sweep --data runs/grid_m7/data/binance/futures --out $D/x1 --tag x1b \
    --nodes @$D/x1/nodes_x1b.txt
bash analytics/runs/extrema/stand_run.sh x1b_rep report --out $D/x1 --tag x1b
