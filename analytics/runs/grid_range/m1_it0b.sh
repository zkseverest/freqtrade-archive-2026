#!/bin/bash
# Grid-Range M, итерация 0b: после m1_it0 (кэш) — повтор проверок паритета (gl_checks: путь target_lab исправлен), затем итерация 1.
#   nohup bash runs/m1_it0b.sh > runs/m1_it0b.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
until [ -f runs/m1_it0.done ]; do sleep 20; done
date -u
CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_checks.py masks --pairs BTC ZEC IOTA > runs/m1_masks.log 2>&1
grep -E "ИТОГ|Traceback|Error" runs/m1_masks.log
CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_checks.py rg --pairs ZEC BTC --carrier g --years 2024-2025 > runs/m1_rg.log 2>&1
grep -E "^\{|Traceback|Error" runs/m1_rg.log
date -u
echo IT0B_DONE
touch runs/m1_it0b.done
bash runs/m1_it1.sh > runs/m1_it1.log 2>&1
