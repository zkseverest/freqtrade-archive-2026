#!/bin/bash
# Grid 1h, часть 7, e·3 (г) (ВПС2): ось «минимум строк окна 200» на обоих наборах (у F1а-фин в окне 365 д 288–763 строк; при 500 — 15 из 33 окон до 2024 без модели):
# дампы e_f1a_P15_m200 (полный пул) и e_f1a_P15n_m200 (без новых групп) → стенды e_3gm, e_3nm (узлы nodes_e_3g) → отчёты / сводки. Ждёт e3n.done.
# Копия на ВПС2 — runs/grid_1h4h_p7/e3m.sh; флаг e3m.done.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
PY=analytics/runs/grid_range
log() { echo "[$(date -u +%F\ %T)] $*"; }
until [ -f $D/e3n.done ]; do sleep 20; done
[ -f $D/STOP ] && { log "STOP"; exit 0; }
H="cont_p50 cont_p80 extw12"
for spec in "e_f1a_P15_m200 P15 e_3gm" "e_f1a_P15n_m200 P15_nonew e_3nm"; do
  set -- $spec
  if [ ! -f $PY/pred_h/$1/_meta.json ]; then
    CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py dump --id $1 --car f1a --heads $H --sets $PY/out/e_2/sets_f1a.json --set $2 --threads 4 --min-rows 200 \
      > $D/$1.log 2>&1
    log "e3m: дамп $1 rc=$?"
  fi
  bash $D/batch.sh e3m_$3 1h:$3:e_3g:$1
  bash $D/run_py.sh $PY/gs_report.py --runs $3=e_3g --ref $3:0 --out out/e_3/report_$3 --title "e·3г: гейты по сторонам, $2, мин. строк 200" --sides both,long,short > $D/$3rep.log 2>&1
  bash $D/run_py.sh $PY/ge_gsum.py --report out/e_3/report_$3.csv --ref $3:0 --out out/e_3/sum_$3.md --title "e·3г — гейты по сторонам, набор $2, мин. строк окна 200" > $D/$3sum.log 2>&1
  log "e3m: $3 готово"
done
touch $D/e3m.done
