#!/bin/bash
# Grid-Range, фабрика f1: цепочка на ВПС3 — регрессия (reg_check.sh) → прогоны стенда по тегам (узлы analytics/runs/grid_range/nodes_<тег>.json).
# Тег с суффиксом @4h → --tf 4h. Прогоны только при OK регрессии; флаг готовности runs/<метка>.done. Один стенд за раз (бриф §4).
#   bash analytics/runs/grid_range/f1_chain.sh <метка регрессии | -> <тег> [<тег> ...]
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
L=$1; shift
NOREG=0
case $L in nr:*) NOREG=1; L=${L#nr:};; esac     # метка «nr:<имя>» — без регрессии (код не менялся)
if [ "$L" != "-" ] && [ $NOREG -eq 0 ]; then
  bash analytics/runs/grid_range/reg_check.sh $L > runs/${L}.log 2>&1
  if grep -q FAIL out/${L}_reg.txt; then echo "REGFAIL" > runs/${L}.done; exit 1; fi
fi
for T in "$@"; do
  TF=2h; TAG=$T
  case $T in *@4h) TF=4h; TAG=${T%@4h};; esac
  NODES=analytics/runs/grid_range/nodes_${TAG}.json
  [ "$TF" = "4h" ] && TAG=${TAG}_4h
  [ -f "$NODES" ] || NODES=analytics/runs/grid_range/nodes_${T%@4h}.json
  while [ "$(free -m | awk '/^Mem:/ {print $7}')" -lt ${MINMEM:-1500} ]; do sleep 30; done
  CPUS=2 MEM=1800m bash runs/run_stand.sh --tag $TAG --tf $TF --years 2022-2025 --workers 2 --nodes $NODES ${EXTRA:-} > runs/${TAG}.log 2>&1
  echo "$TAG $(date -u +%T)" >> runs/${L/-/chain}.progress
done
echo DONE > runs/${L/-/chain}.done
