#!/usr/bin/env bash
# Extrema_Swing цикл 3 — Итерация 7 (часть 2): freqtrade 36 пар по F1–F3 (входы 2022-01-01 … 2026-09-29: IS + 2026 один взгляд), сверка стенд ↔ freqtrade
# на 36 парах, портфель с лимитом 10 / 5 позиций на F2 (max_open_trades), публикация во FreqUI, диверсификация с MACross (bot34 / bot35), MR
# (K2·388, bot43 c1) и F3 цикла 2. Бюджет брифа: ≤ 6 полных прогонов freqtrade (здесь 5).
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/z3f_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
O=runs/extrema/z/z3
F1='z=Z1|v=M:e200_4h,rt:fake|tf=1h|sd=S|st=struct|tp=r2|bh=240|lim=0'
F2='z=Z1|v=M:e200_4h,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
F3='z=Z1|v=M:e200_4h,rt:fake,tr:c|tf=2h|sd=S|st=struct|tp=r2|bh=240|lim=0'
F2L10='z=Z1|v=M:e200_4h,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=10'
F2L5='z=Z1|v=M:e200_4h,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=5'
DETAIL= bash analytics/runs/extrema/xs_ft_run.sh zf1 "$F1" < /dev/null
bash analytics/runs/extrema/xs_ft_run.sh zf2 "$F2" < /dev/null
bash analytics/runs/extrema/xs_ft_run.sh zf3 "$F3" < /dev/null
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R zfpar1 --zip backtest_results/extrema/zf1.zip --trades $O/trades_z3s1h.parquet --node "$F1" --out runs/extrema/ft/parity_zf1.md
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R zfpar2 --zip backtest_results/extrema/zf2.zip --trades $O/trades_z3s2h.parquet --node "$F2" --out runs/extrema/ft/parity_zf2.md
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R zfpar3 --zip backtest_results/extrema/zf3.zip --trades $O/trades_z3s2h.parquet --node "$F3" --out runs/extrema/ft/parity_zf3.md
bash analytics/runs/extrema/xs_ft_run.sh zf2l10 "$F2L10" < /dev/null
bash analytics/runs/extrema/xs_ft_run.sh zf2l5 "$F2L5" < /dev/null
python3 scripts/publish_to_frequi.py --root backtest_results --notes "Extrema_Swing v3 z3" \
    backtest_results/extrema/zf1.zip backtest_results/extrema/zf2.zip backtest_results/extrema/zf3.zip \
    backtest_results/extrema/zf2l10.zip backtest_results/extrema/zf2l5.zip > runs/extrema/ft/frequi_publish_z3.txt 2>&1
SCRIPT=analytics/runs/ici/ici_diversify_trades.py bash $R zdiv \
    --ici Z1F1=backtest_results/extrema/zf1.zip,Z1F2=backtest_results/extrema/zf2.zip,Z1F3=backtest_results/extrema/zf3.zip,Z1F2L5=backtest_results/extrema/zf2l5.zip \
    --m2h runs/ici/ref/m2h --mr runs/ici/ref/mr --ref "F3 цикла 2 (2h шорт растянутость)=backtest_results/extrema/f3.zip" \
    --out runs/extrema/ft/diversify_z3.md
echo ok > runs/extrema/stand/z3f.done
