#!/usr/bin/env bash
# ICI цикл 2, итерация 0 (б): механика стенда для S9–S16 — аудит причинности после правки уровней, регрессия стенда v1 (цикл 1)
# и v2 (узел «барьер 24 бара без стопа / тейка» = ход ступени 0 out2), дым-тест выходов S15 / S16 на BTC + ZEC.
#   nohup bash analytics/runs/ici/run_c2_it0b.sh > runs/ici/c2_it0b.log 2>&1 < /dev/null &
set -u
cd /root/freqtrade-ai
DATA=runs/grid_m7/data/binance/futures
IMG=freqtradeorg/freqtrade:stable_freqai
run() { docker run --rm --name ici_c2 --network none --memory 2000m --cpus 2 --entrypoint python3 \
        -v /root/freqtrade-ai:/w -w /w "$IMG" "$@"; }
mkdir -p runs/ici/stand2/regress_v1 runs/ici/stand2/regress_v2 && chmod -R 777 runs/ici/stand2
echo "== $(date -u +%H:%M:%S) аудит причинности v2"; free -m | sed -n 2p
run analytics/runs/ici/ici_causal_audit.py --data $DATA --pairs BTC,ZEC,OP --set v2 | head -3
echo "== $(date -u +%H:%M:%S) регрессия стенда v1"
run analytics/runs/ici/ici_stand.py regress --data $DATA --events runs/ici/out/events.csv --out runs/ici/stand2/regress_v1 | tail -1
echo "== $(date -u +%H:%M:%S) регрессия стенда v2"
run analytics/runs/ici/ici_stand.py regress --data $DATA --events runs/ici/out2/events.csv --out runs/ici/stand2/regress_v2 --set v2 | tail -1
echo "== $(date -u +%H:%M:%S) дым-тест выходов S15 / S16 (BTC, ZEC)"
run analytics/runs/ici/ici_stand.py sweep --data $DATA --out runs/ici/stand2 --tag c2smoke --nodes @analytics/runs/ici/nodes_c2_smoke.txt --pairs BTC,ZEC | tail -1
run analytics/runs/ici/ici_stand.py report --out runs/ici/stand2 --tag c2smoke > /dev/null
echo "== $(date -u +%H:%M:%S) готово"
echo ok > runs/ici/c2_it0b.done
