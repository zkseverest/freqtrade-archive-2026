#!/bin/bash
# Grid-Range 13.10 (указание пользователя: стоп ближе к входу): на ВПС3 последовательно, 1 CPU / 1.3 ГБ —
#   регрессия стенда после правки `sl_mode pct` (умолчания reg_base и финалист fin_s0 побайтно, slip 0) → прогон стопов `stops_g`
#   (носители G / К1 / К3 × стоп 3.5…1.5 ATR и 6…2 %, 36 пар 2022–2026) → MAE по базовым узлам → сводная таблица.
#   nohup bash runs/stops_chain.sh > runs/stops_chain.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
L=s13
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
bash runs/run_stand.sh --tag stops_g --years 2022-2026 --workers 1 --nodes $A/nodes_stops.json > runs/stops_g.log 2>&1
date -u
for n in 0 10 20; do
  bash runs/run_py.sh $A/mae_stops.py --tag stops_g --node $n --years 2022-2026 > runs/stops_mae$n.log 2>&1
done
bash runs/run_py.sh $A/stops_table.py --dir $A/out/stops_g --tags $A/nodes_stops_tags.json --out $A/out/stops_g/table.md > runs/stops_table.log 2>&1
date -u
echo CHAIN_DONE
