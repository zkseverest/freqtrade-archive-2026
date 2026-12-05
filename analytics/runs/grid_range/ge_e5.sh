#!/bin/bash
# Grid 1h, часть 7, e·5 (ВПС2): блок G — GW8-фин, повтор лучшей головы F1а-фин (extw12, вето раздельными порогами 30 / 30 % и общим 30 %; мин. строк 200):
# (а) перенос без переподбора — набор P15_nonew головы F1а-фин на сетапах и метках GW8-фин (дамп e_gw8_tr_m200); (б) с переподбором — ge_select --car gw8 (сетапы GW8-фин, тот же пул),
# набор P15_nonew GW8 (дамп e_gw8_P15n_m200) и P15 полного пула (e_gw8_P15_m200). Стенды e_5t / e_5n / e_5f (узлы nodes_e_5g), отчёты. Ждёт e4.done.
# Копия на ВПС2 — runs/grid_1h4h_p7/e5.sh; флаг e5.done.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
PY=analytics/runs/grid_range
log() { echo "[$(date -u +%F\ %T)] $*"; }
until [ -f $D/e4.done ]; do sleep 20; done
[ -f $D/STOP ] && { log "STOP"; exit 0; }
if [ ! -f $PY/pred_h/e_gw8_tr_m200/_meta.json ]; then
  CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py dump --id e_gw8_tr_m200 --car gw8 --heads extw12 --sets $PY/out/e_2/sets_f1a.json --set P15_nonew --threads 4 --min-rows 200 \
    > $D/e_gw8_tr_m200.log 2>&1
  log "e5: дамп переноса rc=$?"
fi
if [ ! -f $PY/out/e_2/sets_gw8.json ]; then
  CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_select.py --car gw8 --heads extw12 --threads 4 > $D/e_5sel.log 2>&1
  log "e5: отбор gw8 rc=$?"
fi
for spec in "e_gw8_P15n_m200 P15_nonew" "e_gw8_P15_m200 P15"; do
  set -- $spec
  if [ ! -f $PY/pred_h/$1/_meta.json ]; then
    CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py dump --id $1 --car gw8 --heads extw12 --sets $PY/out/e_2/sets_gw8.json --set $2 --threads 4 --min-rows 200 > $D/$1.log 2>&1
    log "e5: дамп $1 rc=$?"
  fi
done
bash $D/batch.sh e5_s 1h:e_5t:e_5g:e_gw8_tr_m200 1h:e_5n:e_5g:e_gw8_P15n_m200 1h:e_5f:e_5g:e_gw8_P15_m200
bash $D/run_py.sh $PY/gs_report.py --runs e_5t=e_5g e_5n=e_5g e_5f=e_5g --ref e_5t:0 --out out/e_5/report_e_5 --title "e·5: GW8-фин, голова extw12" --sides both,long,short > $D/e_5rep.log 2>&1
bash $D/run_py.sh $PY/ge_gsum.py --report out/e_5/report_e_5.csv --ref e_5t:0 --out out/e_5/sum_e_5.md --title "e·5 — GW8-фин: вето extw12 (перенос без переподбора / с переподбором)" > $D/e_5sum.log 2>&1
log "e5: готово"
touch $D/e5.done
