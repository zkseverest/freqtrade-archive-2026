#!/bin/bash
# Grid 1h, часть 7, e·3 (в) (ВПС2): второй набор блока F — P15 без новых групп (P15_nonew: пул частей 1–2; на полном пуле отбор выбрал общерыночные ix_*, hold-out 2025 ≈ пол).
# Ждёт e2g.done. Дамп e_f1a_P15n_s42 → стенд e_3n (узлы nodes_e_3g) → правила-контроли (ge_rules: топ-3 признака P15_nonew головы, копия дампа e_f1a_P15n_s42r)
# → стенд e_3nr (nodes_e_3nr) → отчёты и сводки. Копия на ВПС2 — runs/grid_1h4h_p7/e3n.sh; флаг e3n.done.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
PY=analytics/runs/grid_range
log() { echo "[$(date -u +%F\ %T)] $*"; }
until [ -f $D/e2g.done ]; do sleep 20; done
[ -f $D/STOP ] && { log "STOP"; exit 0; }
H="cont_p50 cont_p80 extw12"
if [ ! -f $PY/pred_h/e_f1a_P15n_s42/_meta.json ]; then
  log "e3n: дамп e_f1a_P15n_s42"
  CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py dump --id e_f1a_P15n_s42 --car f1a --heads $H --sets $PY/out/e_2/sets_f1a.json --set P15_nonew --threads 4 \
    > $D/e_f1a_P15n_s42.log 2>&1
  log "e3n: дамп rc=$?"
fi
bash $D/batch.sh e3n_s 1h:e_3n:e_3g:e_f1a_P15n_s42
bash $D/run_py.sh $PY/gs_report.py --runs e_3n=e_3g --ref e_3n:0 --out out/e_3/report_e_3n --title "e·3в: гейты по сторонам на F1а-фин (P15 без новых групп)" --sides both,long,short > $D/e_3nrep.log 2>&1
bash $D/run_py.sh $PY/ge_gsum.py --report out/e_3/report_e_3n.csv --ref e_3n:0 --out out/e_3/sum_e_3n.md --title "e·3в — гейты ML по сторонам на F1а-фин (P15 без новых групп, модель ботов)" > $D/e_3nsum.log 2>&1
log "e3n: гейты готово"
if [ ! -f $PY/pred_h/e_f1a_P15n_s42r/_rules.json ]; then
  bash $D/run_py.sh $PY/ge_rules.py --id e_f1a_P15n_s42 --car f1a --heads $H --set P15_nonew > $D/e_rules_n.log 2>&1
  log "e3n: правила rc=$?"
fi
bash $D/batch.sh e3n_r 1h:e_3nr::e_f1a_P15n_s42r
bash $D/run_py.sh $PY/gs_report.py --runs e_3nr --ref e_3nr:0 --out out/e_3/report_e_3nr --title "e·3в: правила-контроли (топ-3 признака P15 без новых групп)" --sides both,long,short > $D/e_3nrrep.log 2>&1
bash $D/run_py.sh $PY/ge_gsum.py --report out/e_3/report_e_3nr.csv --ref e_3nr:0 --out out/e_3/sum_e_3nr.md --title "e·3в — правила-контроли блока G" > $D/e_3nrsum.log 2>&1
log "e3n: готово"
touch $D/e3n.done
