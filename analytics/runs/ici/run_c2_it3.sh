#!/usr/bin/env bash
# ICI цикл 2, итерация 3 (бриф ICI_v2_2026-10.md §2, ступень 2): контроли на области S16 шорт «T-BOS» (D0 / D1 / D2) — как информация
# к решению пользователя о N-гейте: сделки узлов, плацебо режима / триггера, случайный вход (200), джиттер старта +1 / +2 дня, пара × год.
#   nohup bash analytics/runs/ici/run_c2_it3.sh > runs/ici/c2_it3.log 2>&1 < /dev/null &
set -u
cd /root/freqtrade-ai
DATA=runs/grid_m7/data/binance/futures
IMG=freqtradeorg/freqtrade:stable_freqai
NODES=@analytics/runs/ici/nodes_c2_it3.txt
run() { docker run --rm --name ici_c2 --network none --memory 2000m --cpus 2 --entrypoint python3 \
        -v /root/freqtrade-ai:/w -w /w "$IMG" "$@"; }
echo "== $(date -u +%H:%M:%S) сделки узлов c2it3"; free -m | sed -n 2p
run analytics/runs/ici/ici_stand.py sweep --data $DATA --out runs/ici/stand2 --tag c2it3 --nodes $NODES | tail -1
echo "== $(date -u +%H:%M:%S) контроли (200)"
run analytics/runs/ici/ici_stand.py controls --data $DATA --out runs/ici/stand2 --tag c2c3 --src c2it3 --nodes $NODES --draws 200 | tail -1
echo "== $(date -u +%H:%M:%S) джиттер +1 / +2 дня"
run analytics/runs/ici/ici_stand.py sweep --data $DATA --out runs/ici/stand2 --tag c2it3j1 --nodes $NODES --cut_days 1 | tail -1
run analytics/runs/ici/ici_stand.py sweep --data $DATA --out runs/ici/stand2 --tag c2it3j2 --nodes $NODES --cut_days 2 | tail -1
P="S16_bos_S|st=struct|ex=tE1|H=24|rg=ema50_200|vm=0;S16_bos_S|st=struct|ex=tE1|H=60|rg=ema50_200|vm=0;S16_k2_bos_S|st=atr2|ex=r2|H=60|rg=ema50_200|vm=0"
run analytics/runs/ici/ici_stand.py report --out runs/ici/stand2 --tag c2it3 --pairs_for "$P" > /dev/null
for t in c2it3j1 c2it3j2; do run analytics/runs/ici/ici_stand.py report --out runs/ici/stand2 --tag $t > /dev/null; done
echo "== $(date -u +%H:%M:%S) готово"; free -m | sed -n 2p
echo ok > runs/ici/c2_it3.done
