#!/bin/bash
# m5 it30: дымовой прогон стенда m5 (BTC + ZEC, № 6): опора, S-stop ema6 x1, S-exit hyst0.5 x0.5, перезаход 24 ч, N1 плечо 5 с ликвидацией; плацебо exit и reentry по 5 розыгрышей
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
python3 - <<'EOF'
import json, sys
sys.path.insert(0, "analytics/runs/grid_range")
from gl_nodes import CARRIER_NODES
b = {**CARRIER_NODES["k6"], "ml": "veto:ref_rg_k6:0.3+veto:mae_13:0.3"}
nodes = [dict(b), {**b, "sl_mode": "va", "sl": 1.0, "va_smooth": "ema6"}, {**b, "va_exit": 0.5, "va_smooth": "hyst0.5"},
         {**b, "reentry": 24, "va_smooth": "med12"}, {**b, "sl_mode": "off", "lev": 5, "liq": 1}, {**b, "va_exit": 0.0, "va_vp_n": 70}]
json.dump(nodes, open("out/m5/smoke_nodes.json", "w"))
json.dump(["n06|base", "n06|sstop_ema6_x1", "n06|sexit_hyst0.5_x0.5", "n06|re_med12_w24_m1", "n06|N1_L5", "n06|sexit_vp70_x0"], open("out/m5/smoke_nodes_tags.json", "w"))
EOF
for K in exit reentry; do
  CPUS=1 MEM=1300m bash runs/run_stand_m5.sh --tag m5_smoke_$K --years 2022-2026 --pairs BTC ZEC --nodes $A/out/m5/smoke_nodes.json --pred-dir $A/pred/m2_top15 \
    --placebo 5 --placebo-kind $K > runs/m5_smoke_$K.log 2>&1
  grep -E "Traceback|Error|готово" runs/m5_smoke_$K.log | tail -3
  grep -A8 "Плацебо" runs/m5_smoke_$K.log | head -10
done
CPUS=1 MEM=1500m bash runs/run_py_m3.sh $A/gl_m5_stand_table.py --tag m5_smoke_exit --tags-file $A/out/m5/smoke_nodes_tags.json --out m5_smoke_table | tail -12
grep -q M5_STAND_TABLE_OK runs/m4_q/952_m5_smoke.log 2>/dev/null; true
