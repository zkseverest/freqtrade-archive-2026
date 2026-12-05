#!/usr/bin/env bash
# Extrema_Swing цикл 3 — Итерация 6–7 (часть 1): контроли z2 на финалистах без контролей (F1 1h, F3 2h) → сделки стенда F1–F3 (36 пар) →
# freqtrade BTC + ZEC по F1–F3 движком ExtremaSwingZ → сверка стенд ↔ freqtrade (ΔN ≤ 3 %, Σ ±5 %).
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/z3p_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
D=runs/grid_m7/data/binance/futures
O=runs/extrema/z/z3
mkdir -p $O runs/extrema/z/z2b && chmod 777 $O runs/extrema/z/z2b
F1='z=Z1|v=M:e200_4h,rt:fake|tf=1h|sd=S|st=struct|tp=r2|bh=240|lim=0'
F2='z=Z1|v=M:e200_4h,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
F3='z=Z1|v=M:e200_4h,rt:fake,tr:c|tf=2h|sd=S|st=struct|tp=r2|bh=240|lim=0'
SCRIPT=$S bash $R z2b1h controls --data $D --out runs/extrema/z/z2b --tag z2b1h --nodes "$F1" --draws 200 --shuffle_draws 200 --workers 2
SCRIPT=$S bash $R z2b2h controls --data $D --out runs/extrema/z/z2b --tag z2b2h --nodes "$F3" --draws 200 --shuffle_draws 200 --workers 2
SCRIPT=$S bash $R z3s1h sweep --data $D --out $O --tag z3s1h --nodes "$F1" --save all
SCRIPT=$S bash $R z3s2h sweep --data $D --out $O --tag z3s2h --nodes "$F2;$F3" --save all
DETAIL= bash analytics/runs/extrema/xs_ft_run.sh zp1 "$F1" BTC,ZEC < /dev/null
bash analytics/runs/extrema/xs_ft_run.sh zp2 "$F2" BTC,ZEC < /dev/null
bash analytics/runs/extrema/xs_ft_run.sh zp3 "$F3" BTC,ZEC < /dev/null
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R zpar1 --zip backtest_results/extrema/zp1.zip --trades $O/trades_z3s1h.parquet --node "$F1" --pairs BTC,ZEC --out runs/extrema/ft/parity_zp1.md
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R zpar2 --zip backtest_results/extrema/zp2.zip --trades $O/trades_z3s2h.parquet --node "$F2" --pairs BTC,ZEC --out runs/extrema/ft/parity_zp2.md
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R zpar3 --zip backtest_results/extrema/zp3.zip --trades $O/trades_z3s2h.parquet --node "$F3" --pairs BTC,ZEC --out runs/extrema/ft/parity_zp3.md
echo ok > runs/extrema/stand/z3p.done
