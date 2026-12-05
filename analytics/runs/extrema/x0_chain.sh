#!/usr/bin/env bash
# x0 часть 2 (очередь за регрессией x0): узлы всех режимов на BTC / ZEC с сохранением сделок → пошаговая сверка.
set -uo pipefail
cd /root/freqtrade-ai
D=runs/extrema/stand
until [[ -f $D/x0.done || -f $D/x0.fail || -f $D/x0.nomem ]]; do sleep 10; done
bash analytics/runs/extrema/stand_run.sh x0t sweep --data runs/grid_m7/data/binance/futures --out $D/x0 --tag x0t \
    --nodes @analytics/runs/extrema/nodes_x0t.txt --pairs BTC,ZEC --save all
SCRIPT=analytics/runs/extrema/x0_check_trades.py bash analytics/runs/extrema/stand_run.sh x0c \
    --data runs/grid_m7/data/binance/futures --trades $D/x0/trades_x0t.parquet
