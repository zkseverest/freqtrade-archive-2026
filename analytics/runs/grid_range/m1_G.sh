#!/bin/bash
# Grid-Range M, блок Г (бриф §5 Г) — ВПС3, после блока Б; один контейнер за раз (MemAvailable ≥ 1500 МБ):
#   (1) плато по абсолютному порогу h (mae_8 / 13 / 24) на gw / gn / gw8 / k6 / k6_8 (дампы блока А);
#   (2) плацебо ml 1000 для сочетания k6 «ранг 0.3 + mae_13 0.3» и k6_8 abs mae_13 2.0;
#   (3) сиды 44 / 46: дампы mae_13 / mae_24 / maes_13 / maes_24 (как m1_A_mae_s42) → стенд финалистов;
#   (4) две фазы свечей: кэш на свечах 2h из 1h со сдвигом 1 ч (cache_2h_p1, признаки MR пересчитаны) → m_dp → дамп тех же голов (сид 42) →
#       стенд GRID_PHASE=1 (финалисты + базы носителей + строгие g / k1 для сравнения).
#   nohup bash runs/m1_G.sh > runs/m1_G.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
PD=$P/m1_A_mae_s42,$P/m1_A_hold_s42,$P/m1_A_eo_s42
H="mae_13 mae_24 maes_13 maes_24"
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
until [ -f runs/m1_B.done ]; do sleep 30; done
date -u
# (1) плато по h
python3 $A/gl_nodes.py --out $A/nodes_m1_G_h.json --carriers gw gn gw8 k6 k6_8 --ml none abs:mae_8:0.75 abs:mae_8:1.0 abs:mae_8:1.25 abs:mae_13:1.25 abs:mae_13:1.5 abs:mae_13:1.75 abs:mae_13:2.0 abs:mae_24:1.25 abs:mae_24:1.5 abs:mae_24:1.75 abs:mae_24:2.0
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_G_h --years 2022-2026 --workers 1 --nodes $A/nodes_m1_G_h.json --pred-dir $PD > runs/m1_G_h.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_G_h.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_G_h --tags $A/nodes_m1_G_h_tags.json > runs/m1_G_h_digest.log 2>&1
grep -E "^### |Traceback|Error" runs/m1_G_h_digest.log
# (2) плацебо сочетания и k6_8
python3 $A/gl_nodes.py --out $A/nodes_m1_P2.json --carriers k6 --ml "veto:ref_volrank:0.3+veto:mae_13:0.3" "veto:ref_rg_k6:0.3+veto:mae_13:0.3"
python3 $A/gl_nodes.py --out $A/nodes_m1_P3.json --carriers k6_8 gw8 --ml abs:mae_13:2.0 abs:mae_13:1.5
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_P2 --years 2022-2025 --workers 1 --nodes $A/nodes_m1_P2.json --pred-dir $PD --placebo 1000 --placebo-kind ml > runs/m1_P2.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_P2.log | tail -2
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_P3 --years 2022-2025 --workers 1 --nodes $A/nodes_m1_P3.json --pred-dir $PD --placebo 1000 --placebo-kind ml > runs/m1_P3.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_P3.log | tail -2
date -u
# (3) сиды 44 / 46
python3 $A/gl_nodes.py --out $A/nodes_m1_G_s.json --carriers gw gn gw8 k6 k6_8 --ml none abs:mae_13:1.5 abs:mae_13:2.0 veto:mae_13:0.3 veto:mae_24:0.3 abs:mae_24:1.5 "veto:ref_volrank:0.3+veto:mae_13:0.3"
for s in 44 46; do
  memwait
  FL_N_JOBS=2 CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_pooled.py --id m1_G_mae_s$s --heads $H --seed $s > runs/m1_G_mae_s$s.log 2>&1
  tail -1 runs/m1_G_mae_s$s.log
done
for s in 42 44 46; do
  if [ $s = 42 ]; then D=$P/m1_A_mae_s42; else D=$P/m1_G_mae_s$s; fi
  memwait
  CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_G_s$s --years 2022-2026 --workers 1 --nodes $A/nodes_m1_G_s.json --pred-dir $D > runs/m1_G_s$s.log 2>&1
  grep -E "Traceback|Error|готово" runs/m1_G_s$s.log | tail -2
  CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_G_s$s --tags $A/nodes_m1_G_s_tags.json > runs/m1_G_s${s}_digest.log 2>&1
  grep -E "^### |Traceback|Error" runs/m1_G_s${s}_digest.log
done
touch runs/m1_G_seeds.done
date -u
# (4) две фазы: кэш, популяция, дамп, стенд GRID_PHASE=1
memwait
CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_fl_select.py cache --phase 1 --workers 1 > runs/m1_G_p1_cache.log 2>&1
grep -E "кэш MR|Traceback|Error" runs/m1_G_p1_cache.log | tail -3
memwait
CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_fl_select.py dp --phase 1 --workers 2 > runs/m1_G_p1_dp.log 2>&1
grep -E "m_dp|Traceback|Error" runs/m1_G_p1_dp.log | head -3
memwait
FL_N_JOBS=2 CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_pooled.py --id m1_G_p1_mae_s42 --heads $H --cache cache_2h_p1 > runs/m1_G_p1_mae.log 2>&1
tail -1 runs/m1_G_p1_mae.log
python3 $A/gl_nodes.py --out $A/nodes_m1_G_p1.json --carriers gw gn gw8 k6 k6_8 g k1 --ml none abs:mae_13:1.5 abs:mae_13:2.0 veto:mae_13:0.3 abs:mae_24:1.5 "veto:ref_volrank:0.3+veto:mae_13:0.3" veto:ref_mae:0.3
memwait
GRID_PHASE=1 CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_G_p1 --years 2022-2026 --workers 1 --nodes $A/nodes_m1_G_p1.json --pred-dir $P/m1_G_p1_mae_s42 > runs/m1_G_p1.log 2>&1
grep -E "Traceback|Error|готово" runs/m1_G_p1.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_G_p1 --tags $A/nodes_m1_G_p1_tags.json > runs/m1_G_p1_digest.log 2>&1
grep -E "^### |Traceback|Error" runs/m1_G_p1_digest.log
date -u
echo G_DONE
touch runs/m1_G.done
