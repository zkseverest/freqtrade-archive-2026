#!/usr/bin/env bash
# Extrema_Swing цикл 4 — Итерация 0 (w0, бриф `agent/factory/briefs/Extrema_Swing_v4_2026-10.md` §3): приёмка механики.
#   (1) регрессия кода: 84 узла z1 2h бит-в-бит с runs/extrema/z/z2/nodes_z1r.json цикла 3 (после правок extrema_core: EMA100 4h, ось fw);
#   (2) бары 4h-файла против ресэмпла 2h (OHLC, объём, EMA 4h, дневной ATR) — w0_htf_check.py;
#       приёмка 4h и EMA100 4h — z_check.py --vset v4 (причинность, побарная реализация, пошаговое исполнение; BTC + ZEC);
#   (3) стенд W0 4h и W0 без креста 2h (36 пар, сделки) → freqtrade BTC + ZEC (ExtremaSwingZ4h / ExtremaSwingZ, detail 1h) → сверка.
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/w0_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
W=$Z/w0
IMG=freqtradeorg/freqtrade:stable_freqai
py() { docker run --rm --network none --memory 1500m --cpus 1 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG "$@"; }
mkdir -p $W/reg $W/chk && chmod -R 777 $W
W0_4H='z=Z1|v=M:e200_4h,rt:fake|tf=4h|sd=S|st=struct|tp=r2|bh=480|lim=0'
W0_OFF='z=Z1|v=M:e200_4h,rg:off,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
# (1) регрессия
SCRIPT=$S bash $R w0reg sweep --data $D --out $W/reg --tag z1reg --nodes @$Z/z2/nodes_z1all.txt
py -c "
import json
a=json.load(open('$Z/z2/nodes_z1r.json')); b=json.load(open('$W/reg/nodes_z1reg.json'))
bad=[k for k in a if json.dumps(a[k],sort_keys=True)!=json.dumps(b.get(k),sort_keys=True)]
print('z1 узлов', len(a), len(b), 'расхождений', len(bad), bad[:3])" > $W/reg/regress.txt 2>&1
# (2) данные 4h и приёмка 4h / EMA100 4h
py analytics/runs/extrema/w0_htf_check.py --data $D --out $W > $W/htf_check.log 2>&1
SCRIPT=analytics/runs/extrema/z_check.py bash $R w0chk --data $D --out $W/chk --parts causal,z1loop,exec --vset v4
# (3) стенд (сделки 36 пар — для сверки BTC + ZEC сейчас и 36 пар в w1) → freqtrade BTC + ZEC → сверка
SCRIPT=$S bash $R w0s sweep --data $D --out $W --tag w0s --nodes "$W0_4H;$W0_OFF" --save all
py $S report --out $W --tag w0s > /dev/null 2>&1
bash analytics/runs/extrema/xs_ft_run.sh wp4 "$W0_4H" BTC,ZEC < /dev/null
bash analytics/runs/extrema/xs_ft_run.sh wp2o "$W0_OFF" BTC,ZEC < /dev/null
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R wpar4 --zip backtest_results/extrema/wp4.zip --trades $W/trades_w0s.parquet --node "$W0_4H" --pairs BTC,ZEC --out runs/extrema/ft/parity_wp4.md
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R wpar2o --zip backtest_results/extrema/wp2o.zip --trades $W/trades_w0s.parquet --node "$W0_OFF" --pairs BTC,ZEC --out runs/extrema/ft/parity_wp2o.md
echo ok > runs/extrema/stand/w0.done
