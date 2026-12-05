#!/bin/bash
# Grid-Range m3 (бриф §10.3): плечо 5 и 10 для узлов из аргументов — 36 пар частями по 12 (isolated, стейк 100 на ногу, диагностика ликвидаций liq_log), пауза 30 с.
#   bash runs/m3_lev.sh 1 2 4
set -u
cd /home/dev/research/grid_range
export R=$PWD
for n in "$@"; do
  for L in 5 10; do
    T=m3_l$(printf %02d $L)_n$(printf %02d $n)
    GX="{\"leverage\": $L, \"liq_log\": true}" bash runs/run_chunks_m3.sh $T $n ALL
    sleep 30
  done
done
