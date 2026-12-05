#!/bin/bash
# m5 it32 (бриф §13.2 / §13.3): плацебо для кандидатов S / R (прошли правило «лучше опоры» с плато без плацебо; ≤ 4 узла на блок, 100 розыгрышей; ≈ 0.2 с на пару × розыгрыш)
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
CPUS=1 MEM=1500m bash runs/run_py_m3.sh $A/gl_m5_pick.py --max 4 | tee runs/m5_pick.txt
for B in exit re; do
  N=$(cat out/m5/pick_${B}.n 2>/dev/null || echo 0)
  [ "$N" -gt 0 ] || { echo "блок $B: кандидатов нет — плацебо не нужно"; continue; }
  K=$([ $B = exit ] && echo exit || echo reentry)
  CPUS=1 MEM=1500m bash runs/run_stand_m5.sh --tag m5_P_$B --years 2022-2026 --workers 1 --nodes $A/out/m5/pick_${B}_nodes.json --pred-dir $A/pred/m2_top15 \
    --placebo 100 --placebo-kind $K > runs/m5_P_$B.log 2>&1
  grep -E "Traceback|Error|готово" runs/m5_P_$B.log | tail -2
  CPUS=1 MEM=1500m bash runs/run_py_m3.sh $A/gl_m5_stand_table.py --tag m5_P_$B --tags-file $A/out/m5/pick_${B}_nodes_tags.json > runs/m5_P_${B}_table.log 2>&1
  grep -A40 "^| база" out/m5/m5_P_${B}_table.md | head -20
done
