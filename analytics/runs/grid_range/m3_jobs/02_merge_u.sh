#!/bin/bash
# m3 (бриф §10.1(а)): слияние трёх частей 15 узлов m2 в единые результаты + сверка «одиночный прогон 36 пар (проба trade-b6) = слияние» по сделкам № 1.
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_merge.py --batch analytics/runs/grid_range/out/m3/merge_spec_u.json
Z=$(python3 -c "import json; print([r for r in json.load(open('out/m3/merge_map.json')) if r['tag'] == 'm3_n01'][0]['zip'])")
CPUS=1 MEM=1500m bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_merge.py --compare /home/dev/trade/backtest_results/grid/m3_probe36.zip $Z
