#!/bin/bash
# Grid 1h, часть 7, e·2 + e·3 (б) (ВПС2): отбор признаков под головы-кандидаты S3 (cont_p50, cont_p80, extw12) → дамп модели ботов на наборах P15 (с VIF-отсевом)
# → стенд гейтов по сторонам (nodes_e_3g: опора F1а-фин + vetoB q 0.2 / 0.3 / 0.4, раздельные пороги, только лонг, только шорт) → отчёт по сторонам и сводка.
# Копия на ВПС2 — runs/grid_1h4h_p7/e2g.sh; флаги e2.done (отбор), e2g.done; логи e_2sel.log, e_f1a_P15_s42.log, e_3g.log.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
PY=analytics/runs/grid_range
log() { echo "[$(date -u +%F\ %T)] $*"; }
[ -f $D/STOP ] && { log "STOP"; exit 0; }
H="cont_p50 cont_p80 extw12"
if [ ! -f $D/e2.done ]; then
  log "e2: отбор $H"
  CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_select.py --car f1a --heads $H --threads 4 > $D/e_2sel.log 2>&1
  log "e2: отбор rc=$?"
  grep -q SELECT_OK $D/e_2sel.log && touch $D/e2.done || { echo sel > $D/e2.fail; exit 1; }
fi
[ -f $D/STOP ] && { log "STOP"; exit 0; }
if [ ! -f $PY/pred_h/e_f1a_P15_s42/_meta.json ]; then
  log "e2g: дамп e_f1a_P15_s42"
  CPUS=4 MEM=3g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py dump --id e_f1a_P15_s42 --car f1a --heads $H --sets $PY/out/e_2/sets_f1a.json --set P15 --threads 4 \
    > $D/e_f1a_P15_s42.log 2>&1
  log "e2g: дамп rc=$?"
fi
bash $D/batch.sh e2g_s 1h:e_3g::e_f1a_P15_s42
bash $D/run_py.sh $PY/gs_report.py --runs e_3g --ref e_3g:0 --out out/e_3/report_e_3g --title "e·3б: гейты по сторонам на F1а-фин (P15)" --sides both,long,short > $D/e_3grep.log 2>&1
bash $D/run_py.sh $PY/ge_gsum.py --report out/e_3/report_e_3g.csv --ref e_3g:0 --out out/e_3/sum_e_3g.md --title "e·3б — гейты ML по сторонам на F1а-фин (головы S3, наборы P15, модель ботов)" > $D/e_3gsum.log 2>&1
log "e2g: готово"
touch $D/e2g.done
