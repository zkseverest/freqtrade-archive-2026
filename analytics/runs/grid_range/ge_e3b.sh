#!/bin/bash
# Grid 1h, часть 7, e·3 (б) (ВПС2): база части 2 на XGBoost — ось «минимум строк окна 200» (как --min-rows частей 1–2; у ботов mr_pool.MIN_TRAIN_ROWS 500):
# дамп e_b2x_m200 → стенд e_3b (узлы nodes_e_3a) → отчёт. Ждёт e3a.done (≈ 3 мин параллельно со стартом скрина e1c). Копия на ВПС2 — runs/grid_1h4h_p7/e3b.sh; флаг e3b.done.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
PY=analytics/runs/grid_range
log() { echo "[$(date -u +%F\ %T)] $*"; }
until [ -f $D/e3a.done ]; do sleep 20; done
[ -f $D/STOP ] && { log "STOP"; exit 0; }
SETS=/home/dev/trade/runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h/1h/sets_1h_p2.json
if [ ! -f $PY/pred_h/e_b2x_m200/_meta.json ]; then
  CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py dump --id e_b2x_m200 --car cache:k6t --heads contx_k6t --sets $SETS --set P --threads 4 --min-rows 200 > $D/e_b2x_m200.log 2>&1
  log "e3b: дамп rc=$?"
fi
bash $D/batch.sh e3b_s 1h:e_3b:e_3a:e_b2x_m200
bash $D/run_py.sh $PY/gs_report.py --runs e_3b=e_3a --ref e_3b:0 --out out/e_3/report_e_3b --title "e·3б: база части 2 на XGBoost, минимум строк 200" --sides both > $D/e_3brep.log 2>&1
bash $D/run_py.sh $PY/ge_gsum.py --report out/e_3/report_e_3b.csv --ref e_3b:0 --out out/e_3/sum_e_3b.md --title "e·3б — база части 2 на XGBoost, минимум строк окна 200" > $D/e_3bsum.log 2>&1
log "e3b: готово"
touch $D/e3b.done
