#!/usr/bin/env bash
# Extrema_Swing цикл 3 — z2 (бриф v3 §2): регрессия облегчённого пакета к z1 → контроли (а)/(б)/(в) на кандидатах → джиттер старта 1 / 2 дня.
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/z2_chain.sh > /dev/null 2>&1 &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
D=runs/grid_m7/data/binance/futures
O=runs/extrema/z/z2
mkdir -p "$O" && chmod 777 "$O"
cat runs/extrema/z/z1/nodes_z1.txt runs/extrema/z/z1/nodes_z1b.txt > "$O/nodes_z1all.txt"
SCRIPT=$S bash $R z2reg sweep --data $D --out "$O" --tag z1r --nodes @"$O/nodes_z1all.txt"
SCRIPT=$S bash $R z2c controls --data $D --out "$O" --tag z2c --nodes @"$O/nodes_z2.txt" --draws 200 --shuffle_draws 200 --workers 2
SCRIPT=$S bash $R z2j1 sweep --data $D --out "$O" --tag z2j1 --nodes @"$O/nodes_z2.txt" --cut_days 1
SCRIPT=$S bash $R z2j2 sweep --data $D --out "$O" --tag z2j2 --nodes @"$O/nodes_z2.txt" --cut_days 2
echo ok > runs/extrema/stand/z2chain.done
