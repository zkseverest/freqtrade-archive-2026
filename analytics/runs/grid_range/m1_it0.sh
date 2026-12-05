#!/bin/bash
# Grid-Range M, итерация 0 (бриф Grid_Range_ML_2026-10 §5·0) — ВПС3, последовательно, один контейнер за раз:
#   s16: регрессия стенда после оси ml / кэша симуляций (reg_base, fin_s0 — slip 0; stops_g — 30 узлов 2022–2026) — побайтно summary/pairs;
#   паритет масок grid_labels ↔ стенд (BTC ZEC IOTA × 6 носителей); метка rg_g ↔ P&L стенда (ZEC BTC 2024–25);
#   кэш признаков и меток 36 пар → аудит масштаба grid_geometry → популяция m_dp.
#   nohup bash runs/m1_it0.sh > runs/m1_it0.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
L=s16
memchk() { free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
date -u; memchk
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rb --years 2024-2024 --pairs BTC ZEC --workers 1 --base '{}' > runs/${L}_rb.log 2>&1
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rf --years 2022-2025 --workers 1 --nodes $A/nodes_fin.json > runs/${L}_rf.log 2>&1
bash runs/run_stand.sh --tag ${L}_rs --years 2022-2026 --workers 1 --nodes $A/nodes_stops.json > runs/${L}_rs.log 2>&1
for p in "reg_base ${L}_rb" "fin_s0 ${L}_rf" "stops_g ${L}_rs"; do
  set -- $p
  for f in summary.csv pairs.csv nodes.csv; do
    cmp -s out/$1/$f out/$2/$f && echo "OK $1/$f" || echo "FAIL $1/$f"
  done
done > out/${L}_reg.txt
cat out/${L}_reg.txt
date -u; memchk
CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_checks.py masks --pairs BTC ZEC IOTA > runs/m1_masks.log 2>&1
tail -3 runs/m1_masks.log
CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_checks.py rg --pairs ZEC BTC --carrier g --years 2024-2025 > runs/m1_rg.log 2>&1
tail -3 runs/m1_rg.log
date -u; memchk
mkdir -p out/ml_pool
cp -n /home/dev/research/mr_range/out/ml_pool/pool_features_2h.json out/ml_pool/pool_features_mr_2h.json
CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_fl_select.py cache --workers 2 > runs/m1_cache.log 2>&1
tail -40 runs/m1_cache.log
date -u; memchk
CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_fl_select.py audit > runs/m1_audit.log 2>&1
cat runs/m1_audit.log
CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_fl_select.py dp --workers 2 > runs/m1_dp.log 2>&1
cat runs/m1_dp.log
date -u
echo IT0_DONE
touch runs/m1_it0.done
