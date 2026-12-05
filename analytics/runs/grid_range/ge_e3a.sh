#!/bin/bash
# Grid 1h, часть 7, e·3 (а) (ВПС2): база сравнения — узел части 2 «F1а (лонг) + вето contx_k6t» на XGBoost кодом ботов (метки и набор P части 2 из кэша, `ge_pool dump --car cache:k6t`);
# стенд ge_stand (q 0.2 / 0.3 / 0.4 общим атомом части 5 + vetoB 0.3), регрессии ge_stand: гейт выкл. = c_0a, veto = gc_stand; отчёт по сторонам; плацебо ML 200 (K2′).
# Ждёт e1b.done (не параллельно со скрином). Копия на ВПС2 — runs/grid_1h4h_p7/e3a.sh; флаг e3a.done, лог e3a.log.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
PY=analytics/runs/grid_range
log() { echo "[$(date -u +%F\ %T)] $*"; }
until [ -f $D/e1b.done ]; do sleep 20; done
[ -f $D/STOP ] && { log "STOP"; exit 0; }
SETS=/home/dev/trade/runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h/1h/sets_1h_p2.json
if [ ! -f $PY/pred_h/e_b2x_s42/_meta.json ]; then
  log "e3a: дамп e_b2x_s42"
  CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py dump --id e_b2x_s42 --car cache:k6t --heads contx_k6t --sets $SETS --set P --threads 4 > $D/e_b2x_s42.log 2>&1
  log "e3a: дамп rc=$?"
fi
log "e3a: стенд e_3a (база), e_3r (gc_stand veto), e_0r (ge_stand гейт выкл.)"
bash $D/batch.sh e3a_s 1h:e_3a::e_b2x_s42
STAND=gc_stand.py bash $D/batch.sh e3a_r 1h:e_3r::e_b2x_s42
bash $D/batch.sh e3a_0 1h:e_0r:e_0a
bash $D/run_py.sh $PY/gc_reg.py --pairs "e_0r:0=c_0a:0:F1а-фин ge_stand" "e_0r:1=c_0a:2:GW8-фин ge_stand" "e_3r:0=e_3a:2:veto contx 30 gc=ge" \
  --out $PY/out/e_3/regression_ge.txt > $D/e_3reg.log 2>&1
log "e3a: регрессии rc=$?"
bash $D/run_py.sh $PY/gs_report.py --runs e_3a --ref e_3a:0 --out $PY/out/e_3/report_e_3a --title "e·3а: база части 2 на XGBoost (F1а лонг + вето contx_k6t)" --sides both,long > $D/e_3rep.log 2>&1
log "e3a: отчёт rc=$?"
GRID_PLC_K2E=1 EXTRA="--placebo 200 --placebo-kind ml --placebo-dd" bash $D/batch.sh e3a_p 1h:e_3p:e_3r:e_b2x_s42
log "e3a: плацебо готово"
touch $D/e3a.done
