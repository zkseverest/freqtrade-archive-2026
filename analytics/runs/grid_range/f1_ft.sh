#!/bin/bash
# Grid-Range, фабрика f1: этап финалистов на ВПС3 — после цепочки плацебо (runs/f1_d3.done): стенд slip 0 для сверки (f1_s0, узлы nodes_f1_10.json),
# затем freqtrade финалистов частями по 12 пар (run_chunks.sh; секции grid — grid_<K>.json), строго по очереди (бриф §4: один стенд и один freqtrade).
#   bash analytics/runs/grid_range/f1_ft.sh K2 K3
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
while [ ! -f runs/f1_d3.done ]; do sleep 30; done
GRID_SLIP=0 CPUS=2 MEM=1800m bash runs/run_stand.sh --tag f1_s0 --years 2022-2025 --workers 2 --nodes analytics/runs/grid_range/nodes_f1_10.json > runs/f1_s0.log 2>&1
echo "f1_s0 $(date -u +%T)" >> runs/f1_ft.progress
for K in "$@"; do
  G=$(cat analytics/runs/grid_range/grid_${K}.json)
  bash runs/run_chunks.sh f1_${K} "$G" ALL 20220101-20260101 > runs/f1_${K}_ft.log 2>&1
  echo "f1_${K} $(date -u +%T)" >> runs/f1_ft.progress
done
echo DONE > runs/f1_ft.done
