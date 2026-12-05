#!/usr/bin/env bash
# ICI цикл 2, итерация 0 (бриф ICI_v2_2026-10.md §2, ступень 0): регрессия S1–S8 (набор v1 бит-в-бит к runs/ici/out),
# затем события без денег S9–S16 (режимы ema50_200 / off) и S15 с режимом ema20_50. Запуск на ВПС2 из /root/freqtrade-ai:
#   nohup bash analytics/runs/ici/run_c2_it0.sh > runs/ici/c2_it0.log 2>&1 &
set -u
cd /root/freqtrade-ai
DATA=runs/grid_m7/data/binance/futures
IMG=freqtradeorg/freqtrade:stable_freqai
run() { docker run --rm --name ici_c2 --network none --memory 2000m --cpus 2 --entrypoint python3 \
        -v /root/freqtrade-ai:/w -w /w "$IMG" "$@"; }
mkdir -p runs/ici/out_regr2 runs/ici/out2 runs/ici/out2_e2050 && chmod 777 runs/ici/out_regr2 runs/ici/out2 runs/ici/out2_e2050
echo "== $(date -u +%H:%M:%S) регрессия v1"; free -m | sed -n 2p
run analytics/runs/ici/ici_events.py run --data $DATA --out runs/ici/out_regr2 --set v1
md5sum runs/ici/out/events.csv runs/ici/out_regr2/events.csv runs/ici/out/placebo.csv runs/ici/out_regr2/placebo.csv
echo "== $(date -u +%H:%M:%S) ступень 0 v2 (ema50_200, off)"; free -m | sed -n 2p
run analytics/runs/ici/ici_events.py run --data $DATA --out runs/ici/out2 --set v2
run analytics/runs/ici/ici_events.py summary --out runs/ici/out2
echo "== $(date -u +%H:%M:%S) ступень 0 v2 S15 (ema20_50)"; free -m | sed -n 2p
run analytics/runs/ici/ici_events.py run --data $DATA --out runs/ici/out2_e2050 --set v2 --only S15 --regimes ema20_50
run analytics/runs/ici/ici_events.py summary --out runs/ici/out2_e2050
echo "== $(date -u +%H:%M:%S) готово"
echo ok > runs/ici/c2_it0.done
