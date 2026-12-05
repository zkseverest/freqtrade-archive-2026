#!/usr/bin/env bash
# Extrema_Swing цикл 5 — Итерация 6 (e6), часть 2: freqtrade 36 пар × 4 финалиста (сверка BTC + ZEC ✅ — журнал §6 e6), сверка 36 пар, FreqUI,
# диверсификация с MACross / MR и опорными узлами циклов 3–4 (F2 = R1 zf2, R2 = wf1a, R3 = F4c wf4c).
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/e6b_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
Z=runs/extrema/z
E=$Z/e6
B=backtest_results/extrema
P=analytics/runs/extrema/xs_parity.py
F1='z=Z1|v=M:e200_4h,rt:fake|tf=2h|sd=S|st=struct|tp=e1t|bh=480|lim=0'
B2='z=Z1|v=M:e200_4h,rg:off,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
B3='z=Z1|v=M:e200_4h,rg:off,rt:fake,tr:c|tf=4h|sd=S|st=struct|tp=r2|bh=480|lim=0'
S2=$(cat $E/sizing_f2.json); S3=$(cat $E/sizing_f3.json); S4=$(cat $E/sizing_f4.json)
bash analytics/runs/extrema/xs_ft_run.sh ef1 "$F1" < /dev/null
SCRIPT=$P bash $R e6q1 --zip $B/ef1.zip --trades $Z/e2/trades_e2.parquet --node "$F1" --out runs/extrema/ft/parity_ef1.md
XS_SIZING="$S2" bash analytics/runs/extrema/xs_ft_run.sh ef2 "$B2|sz=s4" < /dev/null
SCRIPT=$P bash $R e6q2 --zip $B/ef2.zip --trades $E/trades_f2.parquet --node "$B2|sz=s4" --raw --out runs/extrema/ft/parity_ef2.md
XS_SIZING="$S3" bash analytics/runs/extrema/xs_ft_run.sh ef3 "$B3|sz=s3w" < /dev/null
SCRIPT=$P bash $R e6q3 --zip $B/ef3.zip --trades $E/trades_f3.parquet --node "$B3|sz=s3w" --raw --out runs/extrema/ft/parity_ef3.md
XS_SIZING="$S4" bash analytics/runs/extrema/xs_ft_run.sh ef4 "$F1|sz=s4" < /dev/null
SCRIPT=$P bash $R e6q4 --zip $B/ef4.zip --trades $E/trades_f4.parquet --node "$F1|sz=s4" --raw --out runs/extrema/ft/parity_ef4.md
python3 scripts/publish_to_frequi.py --root backtest_results --notes "Extrema_Swing v5 e6" \
    $B/ef1.zip $B/ef2.zip $B/ef3.zip $B/ef4.zip > runs/extrema/ft/frequi_publish_e6.txt 2>&1
SCRIPT=analytics/runs/ici/ici_diversify_trades.py bash $R e6div \
    --ici F1_R1e1t=$B/ef1.zip,F2_R2s4=$B/ef2.zip,F3_R3s3w=$B/ef3.zip,F4_R1e1ts4=$B/ef4.zip \
    --m2h runs/ici/ref/m2h --mr runs/ici/ref/mr --ref "R1 (F2 ц.3)=$B/zf2.zip,R2 (wf1a)=$B/wf1a.zip,R3 (F4c)=$B/wf4c.zip" \
    --out runs/extrema/ft/diversify_e6.md
echo ok > runs/extrema/stand/e6b.done
