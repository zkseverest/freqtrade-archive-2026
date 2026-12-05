#!/usr/bin/env bash
# ICI итерация 2 (ВПС2): плато соседей B1 / B2 → контроли B1 / B2 → джиттер старта +1 / +2 дня. Последовательно, один контейнер.
set -u
cd /root/freqtrade-ai
IMG=freqtradeorg/freqtrade:stable_freqai
RUN="docker run --rm --name ici_stand --network none --memory 2000m --cpus 2 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG analytics/runs/ici/ici_stand.py"
DATA=runs/grid_m7/data/binance/futures
OUT=runs/ici/stand
$RUN sweep --data $DATA --out $OUT --tag it2p --nodes @analytics/runs/ici/nodes/it2_plateau.txt > $OUT/it2p.log 2>&1
$RUN controls --data $DATA --out $OUT --tag c2 --src it1 --nodes @analytics/runs/ici/nodes/it2_cand.txt --draws 200 --seed 42 > $OUT/c2.log 2>&1
$RUN sweep --data $DATA --out $OUT --tag it2j1 --nodes @analytics/runs/ici/nodes/it2_cand.txt --cut_days 1 > $OUT/it2j1.log 2>&1
$RUN sweep --data $DATA --out $OUT --tag it2j2 --nodes @analytics/runs/ici/nodes/it2_cand.txt --cut_days 2 > $OUT/it2j2.log 2>&1
echo ok > $OUT/it2.done
