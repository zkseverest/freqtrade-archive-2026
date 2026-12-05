#!/usr/bin/env bash
# ICI цикл 2, итерация 2 (бриф ICI_v2_2026-10.md §2, ступень 1): сочетания осей, прошедших по одной, — 64 узла, 36 пар.
#   nohup bash analytics/runs/ici/run_c2_it2.sh > runs/ici/c2_it2.log 2>&1 < /dev/null &
set -u
cd /root/freqtrade-ai
DATA=runs/grid_m7/data/binance/futures
IMG=freqtradeorg/freqtrade:stable_freqai
run() { docker run --rm --name ici_c2 --network none --memory 2000m --cpus 2 --entrypoint python3 \
        -v /root/freqtrade-ai:/w -w /w "$IMG" "$@"; }
echo "== $(date -u +%H:%M:%S) свип c2it2"; free -m | sed -n 2p
run analytics/runs/ici/ici_stand.py sweep --data $DATA --out runs/ici/stand2 --tag c2it2 --nodes @analytics/runs/ici/nodes_c2_it2.txt | tail -2
run analytics/runs/ici/ici_stand.py report --out runs/ici/stand2 --tag c2it2 > /dev/null
echo "== $(date -u +%H:%M:%S) готово"; free -m | sed -n 2p
echo ok > runs/ici/c2_it2.done
