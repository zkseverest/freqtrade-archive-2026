#!/usr/bin/env bash
# Extrema_Swing цикл 4 — w2, часть 2 (бриф v4 §2 / §3 w2): сочетания ≤ 2 осей на узлах класса B (`z_stand.py gen --set w2b`, 17 узлов) +
# общие таблицы w2 (ядро + соседи + сочетания).
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/w2b_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
W=$Z/w2
IMG=freqtradeorg/freqtrade:stable_freqai
py() { docker run --rm --network none --memory 800m --cpus 1 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG "$@"; }
py $S gen --set w2b --file $W/nodes_w2b.txt --skip $Z/z2/nodes_z1r.json,$Z/w0/nodes_w0s.json,$W/nodes_w2.json > $W/gen_w2b.log 2>&1
SCRIPT=$S bash $R w2b sweep --data $D --out $W --tag w2b --nodes @$W/nodes_w2b_todo.txt
cat $W/nodes_w2.txt $W/nodes_w2b.txt > $W/nodes_w2all.txt
py analytics/runs/extrema/w_tables.py --json $Z/z2/nodes_z1r.json,$Z/w0/nodes_w0s.json,$W/nodes_w2.json,$W/nodes_w2b.json \
    --nodes @$W/nodes_w2b.txt --out $W --tag w2b > $W/tables_w2b.log 2>&1
echo ok > runs/extrema/stand/w2bc.done
