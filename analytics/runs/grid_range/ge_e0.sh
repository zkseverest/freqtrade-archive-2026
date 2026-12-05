#!/bin/bash
# Grid 1h, часть 7, e·0 (ВПС2): регрессия стенда части 5 на F1а-фин / GW8-фин (gc_stand = c_0a:0 / :2 побайтно) + осмотр кэша ML части 1.
# Копия на ВПС2 — runs/grid_1h4h_p7/e0.sh; флаг runs/grid_1h4h_p7/e0.done, лог e0.log. Рамка диска ≥ 6 ГБ, STOP — флаг runs/grid_1h4h_p7/STOP.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
log() { echo "[$(date -u +%F\ %T)] $*"; }
free_gb() { df -BG /root | awk 'NR==2{gsub("G","",$4); print $4}'; }
[ -f $D/STOP ] && { log "STOP"; exit 0; }
[ "$(free_gb)" -lt 6 ] && { log "диск $(free_gb) ГБ < 6 — стоп"; echo disk > $D/e0.fail; exit 1; }
log "e0: стенд e_0a (диск $(free_gb) ГБ)"
CPUS=4 MEM=3500m bash $D/run_stand.sh --tf 1h --tag e_0a --years 2022-2026 --workers 4 --nodes analytics/runs/grid_range/nodes_e_0a.json > $D/e_0a.log 2>&1
log "e0: стенд rc=$?"
mkdir -p analytics/runs/grid_range/out/e_0
bash $D/run_py.sh analytics/runs/grid_range/gc_reg.py --pairs "e_0a:0=c_0a:0:F1а-фин" "e_0a:1=c_0a:2:GW8-фин" --out analytics/runs/grid_range/out/e_0/regression_stand.txt > $D/e_0reg.log 2>&1
log "e0: регрессия rc=$?"
bash $D/run_py.sh analytics/runs/grid_range/ge_inspect.py --out analytics/runs/grid_range/out/e_0/cache_inspect.md > $D/e_0insp.log 2>&1
log "e0: осмотр rc=$?"
log "e0: готово (диск $(free_gb) ГБ)"
touch $D/e0.done
