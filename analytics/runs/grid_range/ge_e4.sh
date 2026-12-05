#!/bin/bash
# Grid 1h, часть 7, e·4 (ВПС2): блок G, шаг 2 — устойчивость и контроли узла «F1а-фин + вето extw12 раздельные пороги 30 / 30 %» (набор P15 без новых групп, мин. строк 200):
# плато q (e_4a, 6 соседей), правило-контроль при тех же порогах (e_4r, дамп правил e_f1a_P15n_s42r), плацебо ML 200 с K2′ (e_4p; для сравнения — e_4q: cont_p50 только шорт,
# дамп e_f1a_P15_m200), оси модели — сиды 44 / 46, окно 730 д и растущее (дампы головы extw12, мин. 200; стенды e_4s44 / e_4s46 / e_4w730 / e_4w0).
# Копия на ВПС2 — runs/grid_1h4h_p7/e4.sh; флаг e4.done.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
PY=analytics/runs/grid_range
log() { echo "[$(date -u +%F\ %T)] $*"; }
[ -f $D/STOP ] && { log "STOP"; exit 0; }
SETS=$PY/out/e_2/sets_f1a.json
bash $D/batch.sh e4_a 1h:e_4a::e_f1a_P15n_m200 1h:e_4r::e_f1a_P15n_s42r
for r in e_4a e_4r; do
  bash $D/run_py.sh $PY/gs_report.py --runs $r --ref $r:0 --out out/e_4/report_$r --title "e·4: $r" --sides both,long,short > $D/${r}rep.log 2>&1
  bash $D/run_py.sh $PY/ge_gsum.py --report out/e_4/report_$r.csv --ref $r:0 --out out/e_4/sum_$r.md --title "e·4 — $r" > $D/${r}sum.log 2>&1
done
log "e4: плато и правила готово"
for spec in "s44 --seed 44" "s46 --seed 46" "w730 --train-days 730" "w0 --train-days 3650"; do
  set -- $spec
  id=e_f1a_P15n_m200_$1; shift
  if [ ! -f $PY/pred_h/$id/_meta.json ]; then
    CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py dump --id $id --car f1a --heads extw12 --sets $SETS --set P15_nonew --threads 4 --min-rows 200 "$@" > $D/$id.log 2>&1
    log "e4: дамп $id rc=$?"
  fi
done
bash $D/batch.sh e4_s 1h:e_4s44:e_4s:e_f1a_P15n_m200_s44 1h:e_4s46:e_4s:e_f1a_P15n_m200_s46 1h:e_4w730:e_4s:e_f1a_P15n_m200_w730 1h:e_4w0:e_4s:e_f1a_P15n_m200_w0
bash $D/run_py.sh $PY/gs_report.py --runs e_4s44=e_4s e_4s46=e_4s e_4w730=e_4s e_4w0=e_4s --ref e_4s44:0 --out out/e_4/report_e_4s --title "e·4: оси модели extw12" --sides both,long,short > $D/e_4srep.log 2>&1
bash $D/run_py.sh $PY/ge_gsum.py --report out/e_4/report_e_4s.csv --ref e_4s44:0 --out out/e_4/sum_e_4s.md --title "e·4 — оси модели (сиды 44 / 46, окно 730 / растущее)" > $D/e_4ssum.log 2>&1
log "e4: оси модели готово"
GRID_PLC_K2E=1 EXTRA="--placebo 200 --placebo-kind ml --placebo-dd" bash $D/batch.sh e4_p 1h:e_4p::e_f1a_P15n_m200 1h:e_4q::e_f1a_P15_m200
log "e4: плацебо готово"
touch $D/e4.done
