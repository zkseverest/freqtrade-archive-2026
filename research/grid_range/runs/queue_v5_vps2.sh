#!/bin/bash
# Grid-Range V5 / V5b (ВПС2): очередь пре-зарегистрированных узлов (журнал §3 и §6 запись 09:20 12.10) на 36 парах, IS 2022–2025,
# по PAR узлов параллельно (память ВПС2 ≈ 7.9 ГБ свободно → 2 × 3 ГБ).
#   nohup bash runs/queue_v5_vps2.sh > runs/queue_v5_vps2.log 2>&1 &
set -u
export R=${R:-/root/freqtrade-ai/research/grid_range}
cd $R
NODES=${NODES:-runs/nodes_v5.txt}          # NODES=<файл с парами «тег<TAB>JSON»> — своя очередь (например, остаток после перезапуска)
[ "$NODES" = "runs/nodes_v5.txt" ] && cat > runs/nodes_v5.txt <<'EOF'
v5_base	{}
v5_noadd	{"max_adds": 0}
v5_adx25	{"adx_max": 25}
v5_er05	{"er_max": 0.5}
v5_vol05	{"vol_min": 0.5}
v5b_sl25	{"sl_mode": "atr", "sl": 2.5}
v5b_add1	{"max_adds": 1}
v5b_d02	{"d0": 2.0}
v5b_aux2	{"aux_exit": "atr", "aux_tp": 2.0}
v5b_noadd_sl25	{"max_adds": 0, "sl_mode": "atr", "sl": 2.5}
v5_hold	{"aux_exit": "hold"}
v5_edge	{"add_mode": "edge", "max_adds": 1}
v5_nostate	{"age_min": 0, "w_min": 0, "w_max": 0}
v5_wmax9	{"w_max": 9}
v5_vexp12	{"vexp_max": 1.2}
v5_slope10	{"slope_max": 1.0}
EOF
echo "##### очередь $NODES ВПС2 старт $(date -u +%FT%TZ), параллельно ${PAR:-2}"
xargs -P ${PAR:-2} -L1 -d '\n' bash -c 'IFS=$'"'"'\t'"'"' read -r TAG G <<< "$0"; bash runs/node_vps2.sh "$TAG" "$G"' < $NODES
echo "##### очередь $NODES ВПС2 завершена $(date -u +%FT%TZ)"
