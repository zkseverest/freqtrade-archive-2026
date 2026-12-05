#!/bin/bash
# Grid-Range M, итерация 7 (решение пользователя 14.10: экстремум порядков 3 / 9 против 6 / 12 на тех же условиях) — ВПС3, один контейнер за раз:
#   кэш: дописать y_ext_3 / y_ext_9, ref_ext_3 / ref_ext_9, якоря a_past_ret_6 / 18 (сверка ext_6 / ref_ext_6 с кэшем) →
#   скрин и отбор P под ext_3 / ext_9 (окно 2022–2024, hold-out 2025) → дамп одной модели m1_E7_ext_s42 (сид 42) →
#   стенд m1_E7_<носитель>: none, base_dp, seek:ext_O:q (O 3 / 6 / 9 / 12 × q 0.3 / 0.4 / 0.5) и правила seek:ref_ext_O / nref_ext_O той же q → выжимки.
#   nohup bash runs/m1_it7.sh > runs/m1_it7.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
PD=$P/m1_E7_ext_s42,$P/m1_A_eo_s42
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
date -u
memwait
CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_fl_select.py addcols --heads ext_3 ext_9 --workers 1 > runs/m1_E7_addcols.log 2>&1
grep -E "Traceback|Error" runs/m1_E7_addcols.log | tail -2
grep -c "ext_3" runs/m1_E7_addcols.log
date -u
memwait
CPUS=2 MEM=1500m FL_N_JOBS=2 bash runs/run_py_ml.sh $A/gl_fl_select.py screen --heads ext_3 ext_9 > runs/m1_E7_screen.log 2>&1
grep -E "Traceback|Error|verdict" runs/m1_E7_screen.log | tail -3
memwait
CPUS=2 MEM=1500m FL_N_JOBS=2 bash runs/run_py_ml.sh $A/gl_fl_select.py select --heads ext_3 ext_9 > runs/m1_E7_select.log 2>&1
grep -E "Traceback|Error|holdout" runs/m1_E7_select.log | tail -3
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_fl_select.py unionm --heads ext_3 ext_9 > runs/m1_E7_unionm.log 2>&1
cat runs/m1_E7_unionm.log
date -u
memwait
FL_N_JOBS=2 CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_pooled.py --id m1_E7_ext_s42 --heads ext_3 ext_9 > runs/m1_E7_ext.log 2>&1
grep -E "Traceback|Error" runs/m1_E7_ext.log | tail -2
tail -2 runs/m1_E7_ext.log
touch runs/m1_E7_dump.done
date -u
G="none base_dp"
for o in 3 6 9 12; do
  for q in 0.3 0.4 0.5; do
    G="$G seek:ext_$o:$q seek:ref_ext_$o:$q seek:nref_ext_$o:$q"
  done
done
for c in g k1 k3 k6 gw gn; do
  python3 $A/gl_nodes.py --out $A/nodes_m1_E7_$c.json --carriers $c --ml $G
  memwait
  CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_E7_$c --years 2022-2026 --workers 1 --nodes $A/nodes_m1_E7_$c.json --pred-dir $PD > runs/m1_E7_$c.log 2>&1
  grep -E "Traceback|Error|готово" runs/m1_E7_$c.log | tail -2
  CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_E7_$c --tags $A/nodes_m1_E7_${c}_tags.json > runs/m1_E7_${c}_digest.log 2>&1
  grep -E "^### |Traceback|Error" runs/m1_E7_${c}_digest.log
done
date -u
echo IT7_DONE
touch runs/m1_it7.done
