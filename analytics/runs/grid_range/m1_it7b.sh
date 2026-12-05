#!/bin/bash
# Grid-Range M, итерация 7б — контроли строк ext с гейтом M (ВПС3, один контейнер за раз; ждёт runs/m1_it7.done):
#   выбор строк (gl_E7_pick.py) → дампы сидов 44 / 46 для их голов (m1_E7_ext_s44 / s46) → стенд m1_E7_S44 / S46 → плацебо ml 1000 (m1_E7_P, 2022–2025) → таблица.
#   nohup bash runs/m1_it7b.sh > runs/m1_it7b.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
PD=$P/m1_E7_ext_s42,$P/m1_A_eo_s42
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
until [ -f runs/m1_it7.done ]; do sleep 20; done
date -u
R=$R python3 $A/gl_E7_pick.py --max-placebo 16 > runs/m1_E7_pick.log 2>&1
cat runs/m1_E7_pick.log
HEADS=$(grep '^HEADS=' runs/m1_E7_pick.log | cut -d= -f2)
if [ -n "$HEADS" ]; then
  for s in 44 46; do
    memwait
    FL_N_JOBS=2 CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_pooled.py --id m1_E7_ext_s$s --heads $HEADS --seed $s > runs/m1_E7_ext_s$s.log 2>&1
    grep -E "Traceback|Error" runs/m1_E7_ext_s$s.log | tail -2
    memwait
    CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_E7_S$s --years 2022-2026 --workers 1 --nodes $A/nodes_m1_E7_S.json --pred-dir $P/m1_E7_ext_s$s > runs/m1_E7_S$s.log 2>&1
    grep -E "Traceback|Error|готово" runs/m1_E7_S$s.log | tail -2
    CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_E7_S$s --tags $A/nodes_m1_E7_S_tags.json > runs/m1_E7_S${s}_digest.log 2>&1
    grep -E "^### |Traceback|Error" runs/m1_E7_S${s}_digest.log
  done
  touch runs/m1_E7_seeds.done
  date -u
  memwait
  CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_E7_P --years 2022-2025 --workers 1 --nodes $A/nodes_m1_E7_P.json --pred-dir $PD --placebo 1000 --placebo-kind ml > runs/m1_E7_P.log 2>&1
  grep -E "Traceback|Error|готово" runs/m1_E7_P.log | tail -2
fi
date -u
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_E7_table.py > runs/m1_E7_table.log 2>&1
grep -E "^## |Traceback|Error" runs/m1_E7_table.log
echo IT7B_DONE
touch runs/m1_it7b.done
