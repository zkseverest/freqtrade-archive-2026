#!/bin/bash
# Grid-Range M, блок А (бриф §5 А) — ВПС3, последовательно, один контейнер за раз; ждёт итерацию 1 (наборы P):
#   s17: регрессия стенда после кэша сигналов (побайтно) → 3 дампа одной модели (сид 42, вес 1, sub 1.0, маска any, C30):
#   mae / maes × H 5 / 8 / 13 / 24; hold / holds × H; ext 6 / 12 + rg / dg × 6 носителей → стенд по носителям (100 узлов: гейты голов
#   × q / h + правила ref / nref при тех же q; 2022–2026, 2026 — отдельная строка) → выжимки digest.
#   nohup bash runs/m1_A.sh > runs/m1_A.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
L=s17
memchk() { free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
until [ -f runs/m1_it1.done ]; do sleep 30; done
date -u; memchk
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rb --years 2024-2024 --pairs BTC ZEC --workers 1 --base '{}' > runs/${L}_rb.log 2>&1
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rf --years 2022-2025 --workers 1 --nodes $A/nodes_fin.json > runs/${L}_rf.log 2>&1
bash runs/run_stand.sh --tag ${L}_rs --years 2022-2026 --workers 1 --nodes $A/nodes_stops.json > runs/${L}_rs.log 2>&1
for p in "reg_base ${L}_rb" "fin_s0 ${L}_rf" "stops_g ${L}_rs"; do
  set -- $p
  for f in summary.csv pairs.csv; do
    cmp -s out/$1/$f out/$2/$f && echo "OK $1/$f" || echo "FAIL $1/$f"
  done
done > out/${L}_reg.txt
cat out/${L}_reg.txt
date -u; memchk
FL_N_JOBS=2 CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_pooled.py --id m1_A_mae_s42 --heads mae_5 mae_8 mae_13 mae_24 maes_5 maes_8 maes_13 maes_24 > runs/m1_A_mae.log 2>&1
tail -1 runs/m1_A_mae.log
date -u; memchk
FL_N_JOBS=2 CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_pooled.py --id m1_A_hold_s42 --heads hold_5 hold_8 hold_13 hold_24 holds_5 holds_8 holds_13 holds_24 > runs/m1_A_hold.log 2>&1
tail -1 runs/m1_A_hold.log
date -u; memchk
FL_N_JOBS=2 CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_pooled.py --id m1_A_eo_s42 --heads ext_6 ext_12 rg_g rg_k1 rg_k3 rg_gw rg_gn rg_k6 dg_g dg_k1 dg_k3 dg_gw dg_gn dg_k6 > runs/m1_A_eo.log 2>&1
tail -1 runs/m1_A_eo.log
date -u; memchk
touch runs/m1_A_dumps.done
python3 $A/gl_nodes_A.py --out $A/nodes_m1_A1_all.json
for c in g k1 k3 gw gn k6; do
  python3 $A/gl_nodes_A.py --out $A/nodes_m1_A1_$c.json --carriers $c
  CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_A1_$c --years 2022-2026 --workers 1 --nodes $A/nodes_m1_A1_$c.json \
    --pred-dir $P/m1_A_mae_s42,$P/m1_A_hold_s42,$P/m1_A_eo_s42 > runs/m1_A1_$c.log 2>&1
  grep -E "Traceback|Error|готово" runs/m1_A1_$c.log | tail -2
  CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_A1_$c --tags $A/nodes_m1_A1_${c}_tags.json > runs/m1_A1_${c}_digest.log 2>&1
  grep -E "^### |Traceback|Error" runs/m1_A1_${c}_digest.log
  date -u; memchk
done
echo A1_DONE
touch runs/m1_A1.done
