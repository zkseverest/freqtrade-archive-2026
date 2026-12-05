#!/bin/bash
# Grid-Range M, итерация 9б — контроль «правило вместо модели» той же доли для GW8 + abs:mae_13:1.5 (доля сделок 0.42 → отсев 0.58), ВПС3; ждёт runs/m1_it9.done.
#   nohup bash runs/m1_it9b.sh > runs/m1_it9b.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
until [ -f runs/m1_it9.done ]; do sleep 20; done
date -u
python3 $A/gl_nodes.py --out $A/nodes_m1_R8.json --carriers gw8 --ml none abs:mae_13:1.5 veto:ref_volrank:0.58 veto:ref_mae:0.58 veto:nref_volrank:0.58 veto:nref_mae:0.58 \
  "veto:ref_volrank:0.3+veto:ref_mae:0.4"
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_R8 --years 2022-2026 --workers 1 --nodes $A/nodes_m1_R8.json --pred-dir $P/m1_A_mae_s42 > runs/m1_R8.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_R8.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_R8 --tags $A/nodes_m1_R8_tags.json > runs/m1_R8_digest.log 2>&1
cat runs/m1_R8_digest.log
date -u
echo IT9B_DONE
touch runs/m1_it9b.done
