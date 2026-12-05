#!/usr/bin/env bash
# x2b (бриф §3 x2): перенос кандидатов B (плато по значениям или без соседей по значению) на 4h и соседние детекторы 2h
# без переподбора порогов + лимит портфеля 10 / 5 на 4 лучших (список — cands x2: nodes_x2_transfer.txt).
set -uo pipefail
cd /root/freqtrade-ai
D=runs/extrema/stand
bash analytics/runs/extrema/stand_run.sh x2b sweep --data runs/grid_m7/data/binance/futures --out $D/x2 --tag x2b \
    --nodes @$D/x2/nodes_x2_transfer.txt
bash analytics/runs/extrema/stand_run.sh x2b_rep report --out $D/x2 --tag x2b
