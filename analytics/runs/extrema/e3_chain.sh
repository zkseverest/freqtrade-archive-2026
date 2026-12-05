#!/usr/bin/env bash
# Extrema_Swing цикл 5 — Итерация 3 (e3, бриф `agent/factory/briefs/Extrema_Swing_v5_2026-10.md` §3): составной выход «первый сработавший»
# (35 узлов, пре-регистрация — журнал §6 e2): стенд 36 пар (сделки всех узлов) → контроль (а) 200 розыгрышей → таблица против опорных 2R (e2).
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/e3_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
X=analytics/runs/extrema/e_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
IMG=freqtradeorg/freqtrade:stable_freqai
py() { docker run --rm --network none --memory 1500m --cpus 1 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG "$@"; }
mkdir -p $Z/e3 && chmod -R 777 $Z/e3
py $S gen --set e3 --file $Z/e3/nodes_e3.txt > $Z/e3/gen.log 2>&1
SCRIPT=$S bash $R e3s sweep --data $D --out $Z/e3 --tag e3 --nodes @$Z/e3/nodes_e3.txt --save all
SCRIPT=$X bash $R e3x xctl --data $D --out $Z/e3 --tag e3x --nodes @$Z/e3/nodes_e3.txt --draws 200 --selfcheck
py analytics/runs/extrema/e_tables.py --dir $Z/e3 --tag e3 --xctl e3x --refs $Z/e2/e2 --rule e3 --out $Z/e3/table_e3.md > $Z/e3/table.log 2>&1
echo ok > runs/extrema/stand/e3chain.done
