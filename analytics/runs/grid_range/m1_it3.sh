#!/bin/bash
# Grid-Range M, итерация 3 (бриф §3 сочетания, §5 В, контроль (а)) — ВПС3, последовательно, один контейнер за раз (MemAvailable ≥ 1500 МБ перед каждым):
#   s18: регрессия стенда (плацебо ml → массивы) → сочетания голов и «правило + ML» по 6 носителям (A2) → ось ранга 0.8 (V8) →
#   плацебо ml 1000 розыгрышей для кандидатов блока А (P1, 2022–2025) → выжимки.
#   nohup bash runs/m1_it3.sh > runs/m1_it3.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
PD=$P/m1_A_mae_s42,$P/m1_A_hold_s42,$P/m1_A_eo_s42
L=s18
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
date -u
memwait
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rb --years 2024-2024 --pairs BTC ZEC --workers 1 --base '{}' > runs/${L}_rb.log 2>&1
memwait
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rf --years 2022-2025 --workers 1 --nodes $A/nodes_fin.json > runs/${L}_rf.log 2>&1
for p in "reg_base ${L}_rb" "fin_s0 ${L}_rf"; do
  set -- $p
  for f in summary.csv pairs.csv; do
    cmp -s out/$1/$f out/$2/$f && echo "OK $1/$f" || echo "FAIL $1/$f"
  done
done > out/${L}_reg.txt
cat out/${L}_reg.txt
python3 $A/gl_nodes_A2.py --dir $A
for c in g k1 k3 gw gn k6; do
  memwait
  CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_A2_$c --years 2022-2026 --workers 1 --nodes $A/nodes_m1_A2_$c.json --pred-dir $PD > runs/m1_A2_$c.log 2>&1
  grep -E "Traceback|Error|готово" runs/m1_A2_$c.log | tail -2
  CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_A2_$c --tags $A/nodes_m1_A2_${c}_tags.json > runs/m1_A2_${c}_digest.log 2>&1
  grep -E "^### |Traceback|Error" runs/m1_A2_${c}_digest.log
done
date -u
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_V8 --years 2022-2026 --workers 1 --nodes $A/nodes_m1_V8.json --pred-dir $PD > runs/m1_V8.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_V8.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_V8 --tags $A/nodes_m1_V8_tags.json > runs/m1_V8_digest.log 2>&1
grep -E "^### |Traceback|Error" runs/m1_V8_digest.log
date -u
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_P1 --years 2022-2025 --workers 1 --nodes $A/nodes_m1_P1.json --pred-dir $PD --placebo 1000 --placebo-kind ml > runs/m1_P1.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_P1.log | tail -2
date -u
echo IT3_DONE
touch runs/m1_it3.done
