#!/bin/bash
# Grid-Range M, итерации 8–9 (решение пользователя 14.10, после задания по экстремуму) — ВПС3, один контейнер за раз; ждёт runs/m1_it7b.done:
#   (8) переоценка «против носителя» без условия N ≥ 50 % по всем выжимкам m1_* (gl_N50_reeval.py);
#   (9) «невидимый график»: регрессия 2h после TF_HOURS / BARS_PER_DAY «3h» (s19, побайтно) → узлы без паттерн-баров gw / gn / gw8 (= gn8) / k6 / k6_8 / k6g
#       (+ ML-гейты k6 и gw8 на 2h, где есть дампы фазы 1) на 2h фаза 0 (диск) / фаза 0 из 1h (сверка) / фаза 1 и 3h фазы 0 / 1 / 2 (без ML) → таблица.
#   nohup bash runs/m1_it9.sh > runs/m1_it9.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
until [ -f runs/m1_it7b.done ] && [ -f runs/m1_it9.go ]; do sleep 20; done      # m1_it9.go — директор после синхронизации gl_digest / mr_core / gl_nodes
date -u
memwait
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_N50_reeval.py > runs/m1_N50.log 2>&1
grep -E "^## |Traceback|Error" runs/m1_N50.log
touch runs/m1_it8.done
date -u
L=s19
memwait
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rb --years 2024-2024 --pairs BTC ZEC --workers 1 --base '{}' > runs/${L}_rb.log 2>&1
memwait
GRID_SLIP=0 bash runs/run_stand.sh --tag ${L}_rf --years 2022-2025 --workers 1 --nodes $A/nodes_fin.json > runs/${L}_rf.log 2>&1
for p in "reg_base ${L}_rb" "fin_s0 ${L}_rf"; do
  set -- $p
  for f in summary.csv pairs.csv; do
    cmp -s out/$1/$f out/$2/$f && echo "OK $1/$f" || echo "FAIL $1/$f"
  done
done > out/${L}_reg.txt
cat out/${L}_reg.txt
if grep -q FAIL out/${L}_reg.txt; then
  echo REG_FAIL
  touch runs/m1_it9.done
  exit 1
fi
python3 $A/gl_nodes.py --out $A/nodes_m1_I9_base.json --carriers gw gn gw8 k6 k6_8 k6g --ml none
python3 $A/gl_nodes.py --out $A/nodes_m1_I9_all.json --tagged "gw|none" "gn|none" "gw8|none" "k6|none" "k6_8|none" "k6g|none" \
  "k6|veto:ref_volrank:0.3+veto:mae_13:0.3" "k6|veto:mae_13:0.3" "k6|abs:mae_13:2.0" "gw8|abs:mae_13:1.5"
run() {   # run <тег> <узлы> <GRID_PHASE> <tf> [pred-dir]
  memwait
  if [ -n "${5:-}" ]; then
    GRID_PHASE=$3 CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag $1 --tf $4 --years 2022-2026 --workers 1 --nodes $A/nodes_$2.json --pred-dir $5 > runs/$1.log 2>&1
  else
    GRID_PHASE=$3 CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag $1 --tf $4 --years 2022-2026 --workers 1 --nodes $A/nodes_$2.json > runs/$1.log 2>&1
  fi
  grep -E "Traceback|Error|готово" runs/$1.log | tail -2
  CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag $1 --tags $A/nodes_$2_tags.json > runs/$1_digest.log 2>&1
  grep -E "Traceback|Error" runs/$1_digest.log
}
run m1_I9_2h_f0 m1_I9_all "" 2h $P/m1_A_mae_s42
run m1_I9_2h_r0 m1_I9_base 0 2h
run m1_I9_2h_f1 m1_I9_all 1 2h $P/m1_G_p1_mae_s42
run m1_I9_3h_f0 m1_I9_base 0 3h
run m1_I9_3h_f1 m1_I9_base 1 3h
run m1_I9_3h_f2 m1_I9_base 2 3h
date -u
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_I9_table.py > runs/m1_I9_table.log 2>&1
grep -E "^## |Traceback|Error" runs/m1_I9_table.log
echo IT9_DONE
touch runs/m1_it9.done
