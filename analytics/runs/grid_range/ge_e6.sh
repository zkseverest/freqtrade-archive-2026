#!/bin/bash
# Grid 1h, часть 7, блок X (ВПС2; бриф §2.5, ≤ 2 итерации, факт): после регрессии новой версии ge_stand (ключи add_ml, двухступенчатый q @x…; выкл. = прежние сделки):
#   X1 — ML-вето докупки (ноги 2–3): рыночные головы mae_17 / maes_17 (метки и наборы P части 1, модель ботов маской any, как bot51; дамп e_mkt_mae17) → стенд e_6a
#        (h 1.5 / 2.0 / 2.5) → контроль «случайный запрет докупки той же доли» (amr 200, e_6ap);
#   X2 — порог гейта по режиму: q 20 / 40 % по флагу «мажоры во флэте» (MAJ|50 ранг ≤ 0.3) против плоского 30 % на двух кандидатах G (e_6b — extw12 раздельные; e_6c — cont_p50 шорт).
# Ждёт e4b.done. Копия на ВПС2 — runs/grid_1h4h_p7/e6.sh; флаг e6.done.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
PY=analytics/runs/grid_range
log() { echo "[$(date -u +%F\ %T)] $*"; }
until [ -f $D/e4b.done ]; do sleep 20; done
[ -f $D/STOP ] && { log "STOP"; exit 0; }
for f in ge_stand ge_pool; do                                  # новая версия (add_ml, двухступенчатый q, mdump) — после окончания очереди e4b
  [ -f $PY/${f}_v2.py ] && cp $PY/${f}_v2.py $PY/$f.py && rm $PY/${f}_v2.py && log "e6: $f обновлён"
done
bash $D/batch.sh e6_r 1h:e_0r2:e_0a
bash $D/run_py.sh $PY/gc_reg.py --pairs "e_0r2:0=c_0a:0:F1а-фин ge_stand v2" "e_0r2:1=c_0a:2:GW8-фин ge_stand v2" --out out/e_6/regression_v2.txt > $D/e_6reg.log 2>&1
log "e6: регрессия v2 rc=$? $(grep -c REG_OK $D/e_6reg.log) / 2 REG_OK"
grep -q "ИТОГ побайтных: OK" $D/e_6reg.log || { echo reg > $D/e6.fail; log "e6: регрессия ✗ — стоп"; exit 1; }
bash $D/batch.sh e6_x2 1h:e_6b::e_f1a_P15n_m200 1h:e_6c::e_f1a_P15_m200
for r in e_6b e_6c; do
  bash $D/run_py.sh $PY/gs_report.py --runs $r --ref $r:0 --out out/e_6/report_$r --title "X2: $r" --sides both,long,short > $D/${r}rep.log 2>&1
  bash $D/run_py.sh $PY/ge_gsum.py --report out/e_6/report_$r.csv --ref $r:0 --out out/e_6/sum_$r.md --title "X2 — порог по режиму рынка ($r)" > $D/${r}sum.log 2>&1
done
log "e6: X2 готово"
SETS1=/home/dev/trade/runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h/1h/sets_1h.json
if [ ! -f $PY/pred_h/e_mkt_mae17/_meta.json ]; then
  CPUS=4 MEM=4g FL_N_JOBS=4 bash $D/run_py.sh $PY/ge_pool.py mdump --id e_mkt_mae17 --heads mae_17 maes_17 --sets $SETS1 --set P --threads 4 > $D/e_mkt_mae17.log 2>&1
  log "e6: дамп e_mkt_mae17 rc=$?"
fi
bash $D/batch.sh e6_x1 1h:e_6a::e_mkt_mae17
bash $D/run_py.sh $PY/gs_report.py --runs e_6a --ref e_6a:0 --out out/e_6/report_e_6a --title "X1: ML-вето докупки" --sides both,long,short > $D/e_6arep.log 2>&1
bash $D/run_py.sh $PY/ge_gsum.py --report out/e_6/report_e_6a.csv --ref e_6a:0 --out out/e_6/sum_e_6a.md --title "X1 — ML-вето докупки (ноги 2–3) по прогнозу MAE 17 ч" > $D/e_6asum.log 2>&1
log "e6: X1 готово"
EXTRA="--placebo 200 --placebo-kind amr" bash $D/batch.sh e6_x1p 1h:e_6ap::e_mkt_mae17
log "e6: X1 контроль готово"
touch $D/e6.done
