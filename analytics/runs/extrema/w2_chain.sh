#!/usr/bin/env bash
# Extrema_Swing цикл 4 — w2 (бриф `agent/factory/briefs/Extrema_Swing_v4_2026-10.md` §3): стенд — ядро 12 узлов (ТФ 2h / 4h × крест / без ×
# EMA200 / EMA50 / EMA100 4h) + соседи по одной оси от четырёх опорных узлов EMA200 4h. Узлы, уже посчитанные тем же кодом (84 узла z1 цикла 3 —
# регрессия w0 0 расхождений; 2 узла w0), не пересчитываются (`z_stand.py gen --set w2 --skip …` → nodes_w2_todo.txt). Таблицы — w_tables.py.
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/w2_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
W=$Z/w2
IMG=freqtradeorg/freqtrade:stable_freqai
py() { docker run --rm --network none --memory 800m --cpus 1 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG "$@"; }
mkdir -p $W && chmod 777 $W
SCRIPT=$S bash $R w2 sweep --data $D --out $W --tag w2 --nodes @$W/nodes_w2_todo.txt
py analytics/runs/extrema/w_tables.py --json $Z/z2/nodes_z1r.json,$Z/w0/nodes_w0s.json,$W/nodes_w2.json --nodes @$W/nodes_w2.txt \
    --out $W --tag w2 > $W/tables.log 2>&1
echo ok > runs/extrema/stand/w2c.done
