#!/bin/bash
# Grid-Range M, итерация 1 (бриф Grid_Range_ML_2026-10 §4, §5·0 / А) — ВПС3, последовательно, один контейнер за раз:
#   замер времени одного окна обучения (временный набор probe: 15 первых признаков пула; mae_8, maes_8, rg_gw) →
#   скрин 30 меток под маской по умолчанию → отбор признаков P под каждую голову (маска b = объединение носителей + 10 % прочих;
#   rg / dg — сетап своего носителя) → наборы sets_2h.json["P"].
#   nohup bash runs/m1_it1.sh > runs/m1_it1.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
HEADS="mae_5 mae_8 mae_13 mae_24 maes_5 maes_8 maes_13 maes_24 hold_5 hold_8 hold_13 hold_24 holds_5 holds_8 holds_13 holds_24 ext_6 ext_12 rg_g rg_k1 rg_k3 rg_gw rg_gn rg_k6 dg_g dg_k1 dg_k3 dg_gw dg_gn dg_k6"
memchk() { free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
date -u; memchk
CPUS=2 MEM=1500m FL_N_JOBS=2 bash runs/run_py_ml.sh $A/gl_probe_set.py > runs/m1_probe_set.log 2>&1
CPUS=2 MEM=1500m FL_N_JOBS=2 bash runs/run_py_ml.sh $A/gl_pooled.py --id m1_probe --heads mae_8 maes_8 rg_gw --set probe --probe 2 > runs/m1_probe.log 2>&1
tail -3 runs/m1_probe.log
date -u; memchk
CPUS=2 MEM=1500m FL_N_JOBS=2 bash runs/run_py_ml.sh $A/gl_fl_select.py screen --heads $HEADS > runs/m1_screen.log 2>&1
date -u; memchk
CPUS=2 MEM=1500m FL_N_JOBS=2 bash runs/run_py_ml.sh $A/gl_fl_select.py select --heads $HEADS > runs/m1_select.log 2>&1
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_fl_select.py unionm --heads $HEADS > runs/m1_unionm.log 2>&1
cat runs/m1_unionm.log
date -u
echo IT1_DONE
touch runs/m1_it1.done
