#!/bin/bash
# m5 it32 (бриф §13.2 / §13.3 / §13.1): стенд — блок S (162 узла), блок R (126 узлов), блок N на стенде (36 узлов, модель ликвидации) + таблицы
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
for M in s r n; do python3 $A/gl_m5_nodes.py $M --out out/m5/m5_${M^^}_nodes.json; done
for M in S R N; do
  CPUS=1 MEM=1500m bash runs/run_stand_m5.sh --tag m5_$M --years 2022-2026 --workers 1 --nodes $A/out/m5/m5_${M}_nodes.json --pred-dir $A/pred/m2_top15 > runs/m5_$M.log 2>&1
  grep -E "Traceback|Error|готово" runs/m5_$M.log | tail -2
  CPUS=1 MEM=1500m bash runs/run_py_m3.sh $A/gl_m5_stand_table.py --tag m5_$M --tags-file $A/out/m5/m5_${M}_nodes_tags.json > runs/m5_${M}_table.log 2>&1
  tail -1 runs/m5_${M}_table.log
done
