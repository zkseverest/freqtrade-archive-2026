#!/usr/bin/env bash
# Extrema_Swing цикл 5 — Итерация 6 (e6, бриф `agent/factory/briefs/Extrema_Swing_v5_2026-10.md` §3), часть 1: стенд финалистов с сайзингом (κ, терцили,
# сделки) → freqtrade BTC + ZEC × 4 финалиста (движок ExtremaSwingZ / Z4h: правила-закрытия custom_exit, сайзинг custom_stake_amount) → сверка стенд ↔ freqtrade.
#   F1 R1 · e1t;  F2 R2 · S4;  F3 R3 · S3 недельный;  F4 R1 · e1t · S4   (журнал §6 e5)
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/e6a_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
X=analytics/runs/extrema/e_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
E=$Z/e6
mkdir -p $E && chmod -R 777 $E
F1='z=Z1|v=M:e200_4h,rt:fake|tf=2h|sd=S|st=struct|tp=e1t|bh=480|lim=0'
B2='z=Z1|v=M:e200_4h,rg:off,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
B3='z=Z1|v=M:e200_4h,rg:off,rt:fake,tr:c|tf=4h|sd=S|st=struct|tp=r2|bh=480|lim=0'
# (1) стенд: сделки и κ для сайзинга
printf '%s\n' "$B2" > $E/n_f2.txt; printf '%s\n' "$B3" > $E/n_f3.txt; printf '%s\n' "$F1" > $E/n_f4.txt
SCRIPT=$X bash $R e6s2 size --data $D --out $E --tag f2 --nodes @$E/n_f2.txt --kinds s4 --save
SCRIPT=$X bash $R e6s3 size --data $D --out $E --tag f3 --nodes @$E/n_f3.txt --kinds s3w --save
SCRIPT=$X bash $R e6s4 size --data $D --out $E --tag f4 --nodes @$E/n_f4.txt --kinds s4 --save
sz() {  # JSON блока xs.sizing: <тег> <базовый узел> <вид>
  python3 -c "
import json,sys
d=json.load(open('$E/size_$1.json'))['$2']; r=d['rows']['$3']
print(json.dumps({'kind':'$3','kappa':r['kappa'],'lo':r['lo'],'hi':r['hi'],'q1':d['cuts_depth'][0],'q2':d['cuts_depth'][1]}))"
}
S2=$(sz f2 "$B2" s4); S3=$(sz f3 "$B3" s3w); S4=$(sz f4 "$F1" s4)
echo "$S2" > $E/sizing_f2.json; echo "$S3" > $E/sizing_f3.json; echo "$S4" > $E/sizing_f4.json
# (2) freqtrade BTC + ZEC → (3) сверка
bash analytics/runs/extrema/xs_ft_run.sh ep1 "$F1" BTC,ZEC < /dev/null
XS_SIZING="$S2" bash analytics/runs/extrema/xs_ft_run.sh ep2 "$B2|sz=s4" BTC,ZEC < /dev/null
XS_SIZING="$S3" bash analytics/runs/extrema/xs_ft_run.sh ep3 "$B3|sz=s3w" BTC,ZEC < /dev/null
XS_SIZING="$S4" bash analytics/runs/extrema/xs_ft_run.sh ep4 "$F1|sz=s4" BTC,ZEC < /dev/null
P=analytics/runs/extrema/xs_parity.py
SCRIPT=$P bash $R e6p1 --zip backtest_results/extrema/ep1.zip --trades $Z/e2/trades_e2.parquet --node "$F1" --pairs BTC,ZEC --out runs/extrema/ft/parity_ep1.md
SCRIPT=$P bash $R e6p2 --zip backtest_results/extrema/ep2.zip --trades $E/trades_f2.parquet --node "$B2|sz=s4" --pairs BTC,ZEC --raw --out runs/extrema/ft/parity_ep2.md
SCRIPT=$P bash $R e6p3 --zip backtest_results/extrema/ep3.zip --trades $E/trades_f3.parquet --node "$B3|sz=s3w" --pairs BTC,ZEC --raw --out runs/extrema/ft/parity_ep3.md
SCRIPT=$P bash $R e6p4 --zip backtest_results/extrema/ep4.zip --trades $E/trades_f4.parquet --node "$F1|sz=s4" --pairs BTC,ZEC --raw --out runs/extrema/ft/parity_ep4.md
echo ok > runs/extrema/stand/e6a.done
