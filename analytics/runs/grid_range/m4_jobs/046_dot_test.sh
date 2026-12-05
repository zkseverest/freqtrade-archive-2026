#!/bin/bash
# m4 it24: проверка правки на DOT (№ 6 A1, одна пара): сделка 13.04.2024 — нарушений вне floor 0, иначе остановка
set -u
cd /home/dev/research/grid_range
export R=$PWD
GX='{"lev_mode": "atr", "lev_cap": 10, "lev_min": 3, "lev_reserve": 1.0, "liq_log": true}' bash runs/run_chunks_m3.sh m4_t_dot 6 "DOT"
L=runs/bt/m4_t_dot_p1.txt
grep -o 'LEV|.*' $L > runs/bt/m4_t_dot.lev; grep -o 'LIQX|.*' $L > runs/bt/m4_t_dot.liqx
grep -F '2024-04-13T04' runs/bt/m4_t_dot.lev runs/bt/m4_t_dot.liqx
N=$(awk -F'|' 'FNR == NR { if ($11 == "floor") fl[$2 "|" $3] = 1; next } $11 + 0 < $12 + 0.01 - 0.000002 && !(($2 "|" $3) in fl) {n++} END {print n + 0}' runs/bt/m4_t_dot.lev runs/bt/m4_t_dot.liqx)
echo "DOT: исполнений $(wc -l < runs/bt/m4_t_dot.liqx), нарушений вне floor $N"
[ "$N" -eq 0 ] && echo DOT_OK || { echo DOT_FAIL; touch runs/m4_chain.stop; exit 2; }
