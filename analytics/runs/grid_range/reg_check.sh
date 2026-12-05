#!/bin/bash
# Grid-Range, фабрика f1: регрессия стенда после правки (бриф §5) — умолчания (reg_base ↔ smoke3: 159 / Σ −140.0) и финалист (fin_s0: Σ 8657.6),
# slip 0; summary.csv и pairs.csv должны совпасть побайтно с эталонами out/reg_base и out/fin_s0.
#   bash analytics/runs/grid_range/reg_check.sh <метка>      (на ВПС3 из /home/dev/research/grid_range; итог — out/<метка>_reg.txt)
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
L=$1
GRID_SLIP=0 CPUS=2 MEM=1800m bash runs/run_stand.sh --tag ${L}_rb --years 2024-2024 --pairs BTC ZEC --workers 2 --base '{}' > runs/${L}_rb.log 2>&1
GRID_SLIP=0 CPUS=2 MEM=1800m bash runs/run_stand.sh --tag ${L}_rf --years 2022-2025 --workers 2 --nodes analytics/runs/grid_range/nodes_fin.json > runs/${L}_rf.log 2>&1
{
  for p in "reg_base ${L}_rb" "fin_s0 ${L}_rf"; do
    set -- $p
    for f in summary.csv pairs.csv; do
      cmp -s out/$1/$f out/$2/$f && echo "OK $1/$f" || echo "FAIL $1/$f"
    done
  done
} > out/${L}_reg.txt
cat out/${L}_reg.txt
