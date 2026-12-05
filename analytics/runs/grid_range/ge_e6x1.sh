#!/bin/bash
# Grid 1h, часть 7, X1 повтор (ВПС2): дамп рыночных голов mae_17 / maes_17 (модель ботов маской any, наборы P части 1) → стенд e_6a (ML-вето докупки h 1.5 / 2.0 / 2.5) → сводка
# → контроль «случайный запрет докупки той же доли» (amr 200, e_6ap). Первый запуск в e6.sh упал на дампе (pandas 3 — массив только для чтения; исправлено).
# Копия на ВПС2 — runs/grid_1h4h_p7/e6x1.sh; флаг e6x1.done.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
PY=analytics/runs/grid_range
log() { echo "[$(date -u +%F\ %T)] $*"; }
until [ -f $D/e6.done ]; do sleep 20; done
[ -f $D/STOP ] && { log "STOP"; exit 0; }
rm -rf $PY/out/e_6a $PY/out/e_6ap
SETS1=/home/dev/trade/runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h/1h/sets_1h.json
if [ ! -f $PY/pred_h/e_mkt_mae17/_meta.json ]; then
  CPUS=4 MEM=4g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py mdump --id e_mkt_mae17 --heads mae_17 maes_17 --sets $SETS1 --set P --threads 4 > $D/e_mkt_mae17.log 2>&1
  log "x1: дамп e_mkt_mae17 rc=$?"
fi
grep -q DUMP_OK $D/e_mkt_mae17.log || { echo dump > $D/e6x1.fail; exit 1; }
bash $D/batch.sh e6x1_s 1h:e_6a::e_mkt_mae17
bash $D/run_py.sh $PY/gs_report.py --runs e_6a --ref e_6a:0 --out out/e_6/report_e_6a --title "X1: ML-вето докупки" --sides both,long,short > $D/e_6arep.log 2>&1
bash $D/run_py.sh $PY/ge_gsum.py --report out/e_6/report_e_6a.csv --ref e_6a:0 --out out/e_6/sum_e_6a.md --title "X1 — ML-вето докупки (ноги 2–3) по прогнозу MAE 17 ч" > $D/e_6asum.log 2>&1
log "x1: стенд готово"
EXTRA="--placebo 200 --placebo-kind amr" bash $D/batch.sh e6x1_p 1h:e_6ap::e_mkt_mae17
log "x1: контроль готово"
touch $D/e6x1.done
