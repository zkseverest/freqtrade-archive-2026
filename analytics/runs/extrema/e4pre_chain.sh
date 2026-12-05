#!/usr/bin/env bash
# Extrema_Swing цикл 5 — проверка кода после рефактора z_stand.node_candidates (node_entries / node_exec) и новых слоёв:
#   (1) e_check exec — 28 узлов новых выходов BTC + ZEC бит-в-бит (как e0); (2) регрессия 86 узлов BTC + ZEC (пара × год) против JSON циклов 3–4;
#   (3) пробные прогоны BTC + ZEC: интра (ix=1h / 15m / cor / ib1h) и сайзинг (S1–S4) — проверка кода, не результаты.
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/e4pre_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
X=analytics/runs/extrema/e_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
E=$Z/e0
IMG=freqtradeorg/freqtrade:stable_freqai
py() { docker run --rm --network none --memory 1500m --cpus 1 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG "$@"; }
mkdir -p $E/chk3 $E/reg3 $E/smoke && chmod -R 777 $E
SCRIPT=analytics/runs/extrema/e_check.py bash $R e4chk --data $D --out $E/chk3 --parts exec
SCRIPT=$S bash $R e4reg sweep --data $D --out $E/reg3 --tag reg3 --nodes @$E/reg/nodes_reg.txt --pairs BTC,ZEC
py -c "
import json
a=json.load(open('$E/reg/nodes_reg2p.json')); b=json.load(open('$E/reg3/nodes_reg3.json'))
bad=[k for k in a if json.dumps(a[k],sort_keys=True)!=json.dumps(b.get(k),sort_keys=True)]
print('узлов',len(a),len(b),'расхождений с регрессией e0 (BTC+ZEC)',len(bad),bad[:3])" > $E/reg3/regress.txt 2>&1
R1='z=Z1|v=M:e200_4h,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
R1B='z=Z1|v=M:e200_4h,rt:fake,tr:b|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
R3='z=Z1|v=M:e200_4h,rg:off,rt:fake,tr:c|tf=4h|sd=S|st=struct|tp=r2|bh=480|lim=0'
SCRIPT=$X bash $R e4smi intra --data $D --out $E/smoke --tag smi --pairs BTC,ZEC --nodes "$R1;$R1|ix=1h;$R1|ix=15m;$R1|ix=cor050_10;${R1/tp=r2/tp=e1}|ix=1h;${R1/tp=r2/tp=st10_3}|ix=1h;$R1B|ix=1h;$R1B|ix=ib1h;$R3|ix=1h"
SCRIPT=$X bash $R e4sms size --data $D --out $E/smoke --tag sms --pairs BTC,ZEC --nodes "$R1;$R3"
echo ok > runs/extrema/stand/e4pre.done
