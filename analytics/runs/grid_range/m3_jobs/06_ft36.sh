#!/bin/bash
# m3 (бриф §10.0 / §10.2): подтверждение П2 / П3 во freqtrade единым прогоном 36 пар одним ботом (решение пользователя 14.10) — № 1 и № 6:
# лимит позиций 10 (max_open_trades) и пауза 24 ч «входы» (grid.pause_h); опорные — m3_probe36 (№ 1) и единый результат слияния № 6; сверка со стендом slip 0.
set -u
cd /home/dev/research/grid_range
export R=$PWD
bash runs/m3_ft36.sh m3_u_n01_L10 1 10
bash runs/m3_ft36.sh m3_u_n06_L10 6 10
bash runs/m3_ft36.sh m3_u_n01_P24e 1 36 '{"pause_h": 24}'
bash runs/m3_ft36.sh m3_u_n06_P24e 6 36 '{"pause_h": 24}'
B=/home/dev/trade/backtest_results
Z6=$(python3 -c "import json; print([r for r in json.load(open('out/m3/merge_map.json')) if r['tag'] == 'm3_n06'][0]['zip'])")
CPUS=1 MEM=1500m bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_recon.py --stand m3_pf_s0 --pairs-spec \
  "1:base:$B/grid/m3_probe36.zip" "6:base:$Z6" "1:L10:$B/grid/m3_u_n01_L10.zip" "6:L10:$B/grid/m3_u_n06_L10.zip" \
  "1:P24e:$B/grid/m3_u_n01_P24e.zip" "6:P24e:$B/grid/m3_u_n06_P24e.zip"
