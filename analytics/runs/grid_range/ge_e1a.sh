#!/bin/bash
# Grid 1h, часть 7, e·1 (а) (ВПС2): S2 метки по сторонам на сетапах F1а-фин (car f1a, узел e_0a:0) и GW8-фин (car gw8, e_0a:1) — `ge_labels.py`.
# Копия на ВПС2 — runs/grid_1h4h_p7/e1a.sh; флаг e1a.done, лог e1a.log.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
log() { echo "[$(date -u +%F\ %T)] $*"; }
free_gb() { df -BG /root | awk 'NR==2{gsub("G","",$4); print $4}'; }
[ -f $D/STOP ] && { log "STOP"; exit 0; }
[ "$(free_gb)" -lt 5 ] && { log "диск $(free_gb) ГБ < 5 — стоп"; echo disk > $D/e1a.fail; exit 1; }
for spec in "0 f1a F1а-фин" "1 gw8 GW8-фин"; do
  set -- $spec
  log "e1a: метки $2"
  CPUS=3 MEM=3g bash $D/run_py.sh analytics/runs/grid_range/ge_labels.py --nodes analytics/runs/grid_range/nodes_e_0a.json --node $1 --car $2 --hz-name $3 --workers 3 > $D/e_lab_$2.log 2>&1
  log "e1a: метки $2 rc=$? (диск $(free_gb) ГБ)"
done
touch $D/e1a.done
