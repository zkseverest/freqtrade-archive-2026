#!/bin/bash
# ВПС2: снять очередь (bash queue + xargs), не трогая запущенные узлы; запустить остаток с PAR=3 в тот же лог
cd /root/freqtrade-ai/research/grid_range
for pat in "bash runs/queue_v5_vps2.sh" "xargs -P"; do
  for pid in $(ps -eo pid,args | grep -F "$pat" | grep -v grep | grep -v requeue | awk '{print $1}'); do kill $pid 2>/dev/null && echo "kill $pid $pat"; done
done
sleep 1
echo "работают узлы: $(ps -eo args | grep 'node_vps2.sh' | grep -v grep | awk '{print $3}' | tr '\n' ' ')"
printf '%s\n' \
 $'v5_er05\t{"er_max": 0.5}' \
 $'v5_vol05\t{"vol_min": 0.5}' \
 $'v5b_sl25\t{"sl_mode": "atr", "sl": 2.5}' \
 $'v5b_add1\t{"max_adds": 1}' \
 $'v5b_d02\t{"d0": 2.0}' \
 $'v5b_aux2\t{"aux_exit": "atr", "aux_tp": 2.0}' \
 $'v5b_noadd_sl25\t{"max_adds": 0, "sl_mode": "atr", "sl": 2.5}' \
 $'v5_hold\t{"aux_exit": "hold"}' \
 $'v5_edge\t{"add_mode": "edge", "max_adds": 1}' \
 $'v5_nostate\t{"age_min": 0, "w_min": 0, "w_max": 0}' \
 $'v5_wmax9\t{"w_max": 9}' \
 $'v5_vexp12\t{"vexp_max": 1.2}' \
 $'v5_slope10\t{"slope_max": 1.0}' > runs/nodes_v5_rest.txt
echo "##### перезапуск остатка (13 узлов) с PAR=3 $(date -u +%FT%TZ)" >> runs/queue_v5_vps2.log
NODES=runs/nodes_v5_rest.txt PAR=3 nohup bash runs/queue_v5_vps2.sh >> runs/queue_v5_vps2.log 2>&1 &
sleep 3
tail -4 runs/queue_v5_vps2.log
free -m | awk '/^Mem:/ {print "MemAvailable", $7}'
