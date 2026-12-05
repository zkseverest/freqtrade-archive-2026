#!/usr/bin/env bash
# Extrema_Swing цикл 4 — w2, часть 3 (лимит портфеля 5 / 10 на 8 лучших узлах, стенд) + w3 (контроли на 7 новых кандидатах: (а) случайные входы,
# (б) крест против случайного отсева той же доли, (в) ряды, перемешанные блоками 5 дней — по 200; джиттер старта 1 / 2 дня). Бриф v4 §2 / §3 w2–w3.
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/w3_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
W2=$Z/w2
W3=$Z/w3
IMG=freqtradeorg/freqtrade:stable_freqai
py() { docker run --rm --network none --memory 800m --cpus 1 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG "$@"; }
mkdir -p $W3 && chmod 777 $W3
# w2, часть 3 — лимит 5 / 10 (стенд)
py $S gen --set w2l --file $W2/nodes_w2l.txt > $W2/gen_w2l.log 2>&1
SCRIPT=$S bash $R w2l sweep --data $D --out $W2 --tag w2l --nodes @$W2/nodes_w2l.txt
py analytics/runs/extrema/w_tables.py --json $Z/z2/nodes_z1r.json,$Z/w0/nodes_w0s.json,$W2/nodes_w2.json,$W2/nodes_w2b.json,$W2/nodes_w2l.json \
    --nodes @$W2/nodes_w2l.txt --out $W2 --tag w2l --pairs_cls none > $W2/tables_w2l.log 2>&1
# w3 — контроли (один ТФ на запуск) и джиттер старта
py $S gen --set w3 --file $W3/nodes_w3.txt > $W3/gen_w3.log 2>&1
grep '|tf=2h|' $W3/nodes_w3.txt > $W3/nodes_w3_2h.txt
grep '|tf=4h|' $W3/nodes_w3.txt > $W3/nodes_w3_4h.txt
SCRIPT=$S bash $R w3c4h controls --data $D --out $W3 --tag w3c4h --nodes @$W3/nodes_w3_4h.txt --draws 200 --shuffle_draws 200 --workers 2
SCRIPT=$S bash $R w3c2h controls --data $D --out $W3 --tag w3c2h --nodes @$W3/nodes_w3_2h.txt --draws 200 --shuffle_draws 200 --workers 2
SCRIPT=$S bash $R w3j1 sweep --data $D --out $W3 --tag w3j1 --nodes @$W3/nodes_w3.txt --cut_days 1
SCRIPT=$S bash $R w3j2 sweep --data $D --out $W3 --tag w3j2 --nodes @$W3/nodes_w3.txt --cut_days 2
echo ok > runs/extrema/stand/w3c.done
