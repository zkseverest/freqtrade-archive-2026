#!/usr/bin/env bash
# Extrema_Swing цикл 4 — w4 (бриф `agent/factory/briefs/Extrema_Swing_v4_2026-10.md` §3 w4): портфель и freqtrade, 5 полных прогонов 36 пар.
# Финалисты (правило v2 §6, журнал §6 w3): F4a — 2h · крест · (в) закрытие под M; F4b — W0 = F2 цикла 3 (freqtrade уже есть: zf2 / zf2l5 / zf2l10);
# F4c — 4h · без креста · (в). Прогоны: F4a лимит 0 / 5 / 10; F4c лимит 0; F4c лимит 5 плечо 5 (ликвидации). Сверка 36 пар по лимиту 0; FreqUI; диверсификация.
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/w4_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
D=runs/grid_m7/data/binance/futures
W=runs/extrema/z/w4
B=backtest_results/extrema
mkdir -p $W && chmod 777 $W
FA='z=Z1|v=M:e200_4h,rt:fake,tr:c|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
FA5='z=Z1|v=M:e200_4h,rt:fake,tr:c|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=5'
FA10='z=Z1|v=M:e200_4h,rt:fake,tr:c|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=10'
FC='z=Z1|v=M:e200_4h,rg:off,rt:fake,tr:c|tf=4h|sd=S|st=struct|tp=r2|bh=480|lim=0'
FC5='z=Z1|v=M:e200_4h,rg:off,rt:fake,tr:c|tf=4h|sd=S|st=struct|tp=r2|bh=480|lim=5'
# сделки стенда (36 пар) для сверки
SCRIPT=$S bash $R w4s sweep --data $D --out $W --tag w4s --nodes "$FA;$FC" --save all
bash analytics/runs/extrema/xs_ft_run.sh wf4a "$FA" < /dev/null
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R wf4apar --zip $B/wf4a.zip --trades $W/trades_w4s.parquet --node "$FA" --out runs/extrema/ft/parity_wf4a.md
bash analytics/runs/extrema/xs_ft_run.sh wf4c "$FC" < /dev/null
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R wf4cpar --zip $B/wf4c.zip --trades $W/trades_w4s.parquet --node "$FC" --out runs/extrema/ft/parity_wf4c.md
bash analytics/runs/extrema/xs_ft_run.sh wf4a5 "$FA5" < /dev/null
bash analytics/runs/extrema/xs_ft_run.sh wf4a10 "$FA10" < /dev/null
bash analytics/runs/extrema/xs_ft_run.sh wf4c5x5 "$FC5" "" 20200101-20260930 5 < /dev/null
python3 scripts/publish_to_frequi.py --root backtest_results --notes "Extrema_Swing v4 w4" \
    $B/wf4a.zip $B/wf4c.zip $B/wf4a5.zip $B/wf4a10.zip $B/wf4c5x5.zip > runs/extrema/ft/frequi_publish_w4.txt 2>&1
SCRIPT=analytics/runs/ici/ici_diversify_trades.py bash $R w4div \
    --ici F4a=$B/wf4a.zip,F4aL5=$B/wf4a5.zip,F4c=$B/wf4c.zip,F4cL5x5=$B/wf4c5x5.zip,W1bL5=$B/wf1b.zip \
    --m2h runs/ici/ref/m2h --mr runs/ici/ref/mr --ref "F2 цикла 3=$B/zf2.zip,F2 L5 цикла 3=$B/zf2l5.zip" \
    --out runs/extrema/ft/diversify_w4.md
echo ok > runs/extrema/stand/w4.done
