#!/bin/bash
# Grid 1h, часть 7, e·0 (б) (ВПС2): новые признаки части 7 (ge_feat build, 36 пар) → проверки заглядывания / выравнивания / паритета со стендом (BTC, SOL, SUI) → S1 стопы по сторонам.
# Копия на ВПС2 — runs/grid_1h4h_p7/e0b.sh; флаг runs/grid_1h4h_p7/e0b.done, лог e0b.log.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
log() { echo "[$(date -u +%F\ %T)] $*"; }
free_gb() { df -BG /root | awk 'NR==2{gsub("G","",$4); print $4}'; }
[ -f $D/STOP ] && { log "STOP"; exit 0; }
[ "$(free_gb)" -lt 6 ] && { log "диск $(free_gb) ГБ < 6 — стоп"; echo disk > $D/e0b.fail; exit 1; }
log "e0b: S1 стопы"
bash $D/run_py.sh analytics/runs/grid_range/ge_stopstats.py --spec e_0a:0:F1а-фин e_0a:1:GW8-фин --out analytics/runs/grid_range/out/e_1/stopstats.md > $D/e_1ss.log 2>&1
log "e0b: S1 rc=$?"
log "e0b: признаки 36 пар"
CPUS=2 MEM=3g bash $D/run_py.sh analytics/runs/grid_range/ge_feat.py build > $D/e_feat.log 2>&1
log "e0b: признаки rc=$? (диск $(free_gb) ГБ)"
CPUS=1 MEM=2g bash $D/run_py.sh analytics/runs/grid_range/ge_feat.py check --pairs BTC SOL SUI --trades e_0a --out analytics/runs/grid_range/out/e_0/feat_check.md > $D/e_featchk.log 2>&1
log "e0b: проверки rc=$?"
touch $D/e0b.done
