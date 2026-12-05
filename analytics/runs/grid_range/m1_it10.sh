#!/bin/bash
# Grid-Range M, итерации 10–11 (решение пользователя 14.10) — ВПС3, один контейнер за раз:
#   s20: регрессия стенда после --placebo-dd (выключен): reg_base / fin_s0 и плацебо ml m1_P2 побайтно; плацебо m1_P2 с --placebo-dd — placebo_ml.csv тот же;
#   (10) m1_E10: g / k1 / k3 × ext_3 / ext_12 × q 0.3 / 0.4 + правило «позиция в окне» той же доли, плацебо ml 1000 с --placebo-dd → таблица;
#   (11) m1_V11: срезы / полосы ранга ATR % 365 д (без ML); m1_V11A: срезы ATR % по квантилям пула сигналов (pf100) → таблица.
#   nohup bash runs/m1_it10.sh > runs/m1_it10.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
PA=$P/m1_A_mae_s42,$P/m1_A_hold_s42,$P/m1_A_eo_s42
PE=$P/m1_E7_ext_s42,$P/m1_A_eo_s42
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
date -u
L=s20
memwait
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rb --years 2024-2024 --pairs BTC ZEC --workers 1 --base '{}' > runs/${L}_rb.log 2>&1
memwait
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rf --years 2022-2025 --workers 1 --nodes $A/nodes_fin.json > runs/${L}_rf.log 2>&1
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag ${L}_p2 --years 2022-2025 --workers 1 --nodes $A/nodes_m1_P2.json --pred-dir $PA --placebo 1000 --placebo-kind ml > runs/${L}_p2.log 2>&1
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag ${L}_p2dd --years 2022-2025 --workers 1 --nodes $A/nodes_m1_P2.json --pred-dir $PA --placebo 1000 --placebo-kind ml --placebo-dd > runs/${L}_p2dd.log 2>&1
for p in "reg_base ${L}_rb summary.csv" "reg_base ${L}_rb pairs.csv" "fin_s0 ${L}_rf summary.csv" "fin_s0 ${L}_rf pairs.csv" \
         "m1_P2 ${L}_p2 summary.csv" "m1_P2 ${L}_p2 pairs.csv" "m1_P2 ${L}_p2 placebo_ml.csv" "m1_P2 ${L}_p2dd placebo_ml.csv"; do
  set -- $p
  cmp -s out/$1/$3 out/$2/$3 && echo "OK $1 = $2 $3" || echo "FAIL $1 = $2 $3"
done > out/${L}_reg.txt
cat out/${L}_reg.txt
cat out/${L}_p2dd/placebo_dd.csv
if grep -q FAIL out/${L}_reg.txt; then
  echo REG_FAIL
  touch runs/m1_it10.done
  exit 1
fi
date -u
python3 $A/gl_nodes_V11.py e10 --out $A/nodes_m1_E10.json
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_E10 --years 2022-2025 --workers 1 --nodes $A/nodes_m1_E10.json --pred-dir $PE --placebo 1000 --placebo-kind ml --placebo-dd > runs/m1_E10.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_E10.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_E10 --tags $A/nodes_m1_E10_tags.json > runs/m1_E10_digest.log 2>&1
grep -E "Traceback|Error" runs/m1_E10_digest.log
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_E10_table.py > runs/m1_E10_table.log 2>&1
grep -E "^## |Traceback|Error" runs/m1_E10_table.log
touch runs/m1_it10_e10.done
date -u
python3 $A/gl_nodes_V11.py v11 --out $A/nodes_m1_V11.json
python3 $A/gl_nodes_V11.py v11a --out $A/nodes_m1_V11A.json
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_V11 --years 2022-2026 --workers 1 --nodes $A/nodes_m1_V11.json > runs/m1_V11.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_V11.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_V11 --tags $A/nodes_m1_V11_tags.json > runs/m1_V11_digest.log 2>&1
grep -E "Traceback|Error" runs/m1_V11_digest.log
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_V11A --years 2022-2026 --workers 1 --nodes $A/nodes_m1_V11A.json --pred-dir $P/m1_A_mae_s42 > runs/m1_V11A.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_V11A.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_V11A --tags $A/nodes_m1_V11A_tags.json > runs/m1_V11A_digest.log 2>&1
grep -E "Traceback|Error" runs/m1_V11A_digest.log
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_V11_table.py > runs/m1_V11_table.log 2>&1
grep -E "^## |Traceback|Error" runs/m1_V11_table.log
date -u
echo IT10_DONE
touch runs/m1_it10.done
