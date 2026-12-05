#!/bin/bash
# m3 (бриф §10.2 П4): окно области стоимости vp_n {50, 55, 60, 70, 80} на № 9, 7, 10, 6, 8 — стенд m3_vp (vp_n — внешний цикл), таблица и правило плато.
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
python3 $A/gl_m3_vp_table.py nodes --out $A/nodes_m3_vp.json
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m3_vp --years 2022-2026 --workers 1 --nodes $A/nodes_m3_vp.json --pred-dir $A/pred/m2_top15
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_m3_vp_table.py table --tag m3_vp --tags $A/nodes_m3_vp_tags.json
