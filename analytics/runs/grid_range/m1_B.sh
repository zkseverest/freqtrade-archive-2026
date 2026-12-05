#!/bin/bash
# Grid-Range M, блок Б (бриф §5 Б) — ВПС3, после итерации 3; один контейнер за раз (MemAvailable ≥ 1500 МБ):
#   головы блока А с проходами (mae_13, mae_24 + шорт-зеркала maes_13, maes_24); опорная точка = дамп m1_A_mae_s42 (вес 1, маска any, sub 1.0);
#   по одному фактору: вес 3 / 10 / 30; прореживание прочих 0.25; маска отбора признаков (c) широкий сетап gw, (d) рынок all, (a) строгий g —
#   отбор признаков заново под маску → 7 дампов → стенд k6 / gw / gn / g × гейты mae → выжимки + таблица «вес × маска».
#   nohup bash runs/m1_B.sh > runs/m1_B.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
H="mae_13 mae_24 maes_13 maes_24"
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
until [ -f runs/m1_it3.done ]; do sleep 30; done
date -u
for m in gw all g; do
  memwait
  CPUS=2 MEM=1500m FL_N_JOBS=2 bash runs/run_py_ml.sh $A/gl_fl_select.py select --heads $H --mask $m > runs/m1_B_sel_$m.log 2>&1
  grep -E "Traceback|Error" runs/m1_B_sel_$m.log
  CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_fl_select.py unionm --heads $H --mask $m > runs/m1_B_un_$m.log 2>&1
  cat runs/m1_B_un_$m.log | grep -v Warn
done
date -u
run_dump() {   # $1 id, остальное — опции gl_pooled
  local id=$1; shift
  memwait
  FL_N_JOBS=2 CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_pooled.py --id $id --heads $H "$@" > runs/$id.log 2>&1
  tail -1 runs/$id.log
}
run_dump m1_B_w3_s42 --wmult 3
run_dump m1_B_w10_s42 --wmult 10
run_dump m1_B_w30_s42 --wmult 30
run_dump m1_B_sub25_s42 --sub 0.25
run_dump m1_B_mgw_s42 --mask-base gw --set-for mae_13=P@gw+o10 mae_24=P@gw+o10 maes_13=P@gw+o10 maes_24=P@gw+o10
run_dump m1_B_mall_s42 --mask-base all --set-for mae_13=P@all mae_24=P@all maes_13=P@all maes_24=P@all
run_dump m1_B_mg_s42 --mask-base g --set-for mae_13=P@g+o10 mae_24=P@g+o10 maes_13=P@g+o10 maes_24=P@g+o10
touch runs/m1_B_dumps.done
date -u
python3 $A/gl_nodes.py --out $A/nodes_m1_B.json --carriers k6 gw gn g --ml none base_dp veto:mae_13:0.3 veto:mae_13:0.4 abs:mae_13:1.5 abs:mae_13:2.0 veto:mae_24:0.3 abs:mae_24:1.5
for v in w3 w10 w30 sub25 mgw mall mg; do
  memwait
  CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m1_B_$v --years 2022-2026 --workers 1 --nodes $A/nodes_m1_B.json --pred-dir $P/m1_B_${v}_s42 > runs/m1_B_st_$v.log 2>&1
  grep -E "Traceback|Error|готово" runs/m1_B_st_$v.log | tail -2
  CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m1_B_$v --tags $A/nodes_m1_B_tags.json > runs/m1_B_dg_$v.log 2>&1
  grep -E "^### |Traceback|Error" runs/m1_B_dg_$v.log
done
date -u
echo B_DONE
touch runs/m1_B.done
