#!/bin/bash
# Grid-Range 13.10 (указание пользователя: тейк по противоположной границе области, тейки по ногам): регрессия стенда (побайтно) →
#   прогон tp_g (G / К3 × 17 вариантов цели и частичных тейков, 36 пар 2022–2026) → таблица.   nohup bash runs/tp_chain.sh > runs/tp_chain.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
L=s15
date -u
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rb --years 2024-2024 --pairs BTC ZEC --workers 1 --base '{}' > runs/${L}_rb.log 2>&1
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rf --years 2022-2025 --workers 1 --nodes $A/nodes_fin.json > runs/${L}_rf.log 2>&1
{
  for p in "reg_base ${L}_rb" "fin_s0 ${L}_rf"; do
    set -- $p
    for f in summary.csv pairs.csv; do
      cmp -s out/$1/$f out/$2/$f && echo "OK $1/$f" || echo "FAIL $1/$f"
    done
  done
} > out/${L}_reg.txt
cat out/${L}_reg.txt
date -u
bash runs/run_stand.sh --tag tp_g --years 2022-2026 --workers 1 --nodes $A/nodes_tp.json > runs/tp_g.log 2>&1
bash runs/run_py.sh $A/stops_table.py --dir $A/out/tp_g --tags $A/nodes_tp_tags.json --out $A/out/tp_g/table.md > runs/tp_table.log 2>&1
date -u
echo CHAIN_DONE
