#!/bin/bash
# Grid 1h, часть 7, e·0 (б) + e·1 (б) (ВПС2): ждёт меток e1a.done → новые признаки на строках сетапов (ge_feat build) → проверки заглядывания / выравнивания / паритета
# со стендом (BTC, SOL, SUI) → S3 скрин голов F1а-фин (ge_pool screen, walk-forward XGBoost mr_pool, окна 2023-01 → 2026-01, 3 перемешивания).
# Копия на ВПС2 — runs/grid_1h4h_p7/e1b.sh; флаг e1b.done, лог e1b.log.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
log() { echo "[$(date -u +%F\ %T)] $*"; }
free_gb() { df -BG /root | awk 'NR==2{gsub("G","",$4); print $4}'; }
until [ -f $D/e1a.done ]; do sleep 20; done
[ -f $D/STOP ] && { log "STOP"; exit 0; }
[ "$(free_gb)" -lt 5 ] && { log "диск $(free_gb) ГБ < 5 — стоп"; echo disk > $D/e1b.fail; exit 1; }
log "e1b: признаки (строки сетапов f1a ∪ gw8)"
CPUS=2 MEM=3g bash $D/run_py.sh analytics/runs/grid_range/ge_feat.py build > $D/e_feat.log 2>&1
log "e1b: признаки rc=$? (диск $(free_gb) ГБ)"
CPUS=1 MEM=2g bash $D/run_py.sh analytics/runs/grid_range/ge_feat.py check --pairs BTC SOL SUI --trades e_0a --out analytics/runs/grid_range/out/e_0/feat_check.md > $D/e_featchk.log 2>&1
log "e1b: проверки rc=$?"
[ -f $D/STOP ] && { log "STOP"; exit 0; }
H="st_p50 st_p80 st_hb tts mae150_p50 mae150_p80 mae150_x mae200_p50 mae200_p80 mae200_x mae250_p50 mae250_p80 mae250_x ax350 contx cont_p50 cont_p80 extw12 rg"
log "e1b: скрин f1a"
CPUS=4 MEM=2500m FL_N_JOBS=4 bash $D/run_py.sh analytics/runs/grid_range/ge_pool.py screen --car f1a --heads $H --set pool --start 2023-01-01 --end 2026-01-01 \
  --shuffles 3 --threads 4 --out analytics/runs/grid_range/out/e_1/screen_f1a.csv > $D/e_1scr_f1a.log 2>&1
log "e1b: скрин f1a rc=$?"
touch $D/e1b.done
