#!/bin/bash
# Grid 1h, часть 7, e·4 (б) (ВПС2): устойчивость второго кандидата — «F1а-фин + вето cont_p50 30 % только шорт» (P15 полного пула, мин. строк 200; плацебо K2′ — 100-й перцентиль):
# плато q 0.2 / 0.4 (e_4qa), правило-контроль на топ-3 его набора (ge_rules --set P15 → копия e_f1a_P15_m200r; e_4qr), оси модели — сиды 44 / 46, окно 730 / растущее
# (дампы головы cont_p50; e_4qs44 / e_4qs46 / e_4qw730 / e_4qw0). Ждёт e5.done. Копия на ВПС2 — runs/grid_1h4h_p7/e4b.sh; флаг e4b.done.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
PY=analytics/runs/grid_range
log() { echo "[$(date -u +%F\ %T)] $*"; }
until [ -f $D/e5.done ]; do sleep 20; done
[ -f $D/STOP ] && { log "STOP"; exit 0; }
SETS=$PY/out/e_2/sets_f1a.json
if [ ! -f $PY/pred_h/e_f1a_P15_m200r/_rules.json ]; then
  bash $D/run_py.sh $PY/ge_rules.py --id e_f1a_P15_m200 --car f1a --heads cont_p50 --set P15 > $D/e_rules_q.log 2>&1
  log "e4b: правила rc=$?"
fi
for spec in "s44 --seed 44" "s46 --seed 46" "w730 --train-days 730" "w0 --train-days 3650"; do
  set -- $spec
  id=e_f1a_P15_m200_c50$1; shift
  if [ ! -f $PY/pred_h/$id/_meta.json ]; then
    CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py dump --id $id --car f1a --heads cont_p50 --sets $SETS --set P15 --threads 4 --min-rows 200 "$@" > $D/$id.log 2>&1
    log "e4b: дамп $id rc=$?"
  fi
done
bash $D/batch.sh e4b_s 1h:e_4qa::e_f1a_P15_m200 1h:e_4qr::e_f1a_P15_m200r 1h:e_4qs44:e_4qs:e_f1a_P15_m200_c50s44 1h:e_4qs46:e_4qs:e_f1a_P15_m200_c50s46 \
  1h:e_4qw730:e_4qs:e_f1a_P15_m200_c50w730 1h:e_4qw0:e_4qs:e_f1a_P15_m200_c50w0
for r in e_4qa e_4qr; do
  bash $D/run_py.sh $PY/gs_report.py --runs $r --ref $r:0 --out out/e_4/report_$r --title "e·4б: $r" --sides both,long,short > $D/${r}rep.log 2>&1
  bash $D/run_py.sh $PY/ge_gsum.py --report out/e_4/report_$r.csv --ref $r:0 --out out/e_4/sum_$r.md --title "e·4б — $r" > $D/${r}sum.log 2>&1
done
bash $D/run_py.sh $PY/gs_report.py --runs e_4qs44=e_4qs e_4qs46=e_4qs e_4qw730=e_4qs e_4qw0=e_4qs --ref e_4qs44:0 --out out/e_4/report_e_4qs --title "e·4б: оси модели cont_p50" --sides both,long,short > $D/e_4qsrep.log 2>&1
bash $D/run_py.sh $PY/ge_gsum.py --report out/e_4/report_e_4qs.csv --ref e_4qs44:0 --out out/e_4/sum_e_4qs.md --title "e·4б — оси модели cont_p50 только шорт" > $D/e_4qssum.log 2>&1
log "e4b: готово"
touch $D/e4b.done
