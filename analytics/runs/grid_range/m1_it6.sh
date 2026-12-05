#!/bin/bash
# Grid-Range M, итерация 6 (бриф §6 плато) — ВПС3, один контейнер за раз: лучшая конструкция k6 «ранг по портфелю + MAE-вето» —
#   плато по q правила и q головы (0.2 / 0.3 / 0.4 × 0.2 / 0.3 / 0.4), по H (8 / 13 / 24) и виду порога (abs 2.0), контроли «правило + правило»
#   на k6 / k6_8 (дампы блока А) → то же сочетание на 7 дампах блока Б (вес / маска / прореживание) → выжимки.
#   nohup bash runs/m1_it6.sh > runs/m1_it6.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
PD=$P/m1_A_mae_s42,$P/m1_A_hold_s42,$P/m1_A_eo_s42
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
date -u
python3 $A/gl_nodes.py --out $A/nodes_m1_C6.json --carriers k6 k6_8 --ml none \
  "veto:ref_volrank:0.2+veto:mae_13:0.2" "veto:ref_volrank:0.2+veto:mae_13:0.3" "veto:ref_volrank:0.2+veto:mae_13:0.4" \
  "veto:ref_volrank:0.3+veto:mae_13:0.2" "veto:ref_volrank:0.3+veto:mae_13:0.3" "veto:ref_volrank:0.3+veto:mae_13:0.4" \
  "veto:ref_volrank:0.4+veto:mae_13:0.2" "veto:ref_volrank:0.4+veto:mae_13:0.3" "veto:ref_volrank:0.4+veto:mae_13:0.4" \
  "veto:ref_volrank:0.3+veto:mae_8:0.3" "veto:ref_volrank:0.3+veto:mae_24:0.3" "veto:ref_volrank:0.3+abs:mae_13:2.0" \
  veto:ref_volrank:0.5 veto:ref_volrank:0.45 "veto:ref_volrank:0.3+veto:ref_mae:0.3" "veto:ref_volrank:0.3+veto:ref_hold:0.3"
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_C6 --years 2022-2026 --workers 1 --nodes $A/nodes_m1_C6.json --pred-dir $PD > runs/m1_C6.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_C6.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_C6 --tags $A/nodes_m1_C6_tags.json > runs/m1_C6_digest.log 2>&1
grep -E "^### |Traceback|Error" runs/m1_C6_digest.log
python3 $A/gl_nodes.py --out $A/nodes_m1_C6B.json --carriers k6 --ml none "veto:ref_volrank:0.3+veto:mae_13:0.3"
for v in w3 w10 w30 sub25 mgw mall mg; do
  memwait
  CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_C6B_$v --years 2022-2026 --workers 1 --nodes $A/nodes_m1_C6B.json --pred-dir $P/m1_B_${v}_s42 > runs/m1_C6B_$v.log 2>&1
  grep -E "Traceback|Error" runs/m1_C6B_$v.log | tail -2
  CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_C6B_$v --tags $A/nodes_m1_C6B_tags.json > runs/m1_C6B_${v}_digest.log 2>&1
  grep -E "^### |Traceback|Error" runs/m1_C6B_${v}_digest.log
done
date -u
echo IT6_DONE
touch runs/m1_it6.done
