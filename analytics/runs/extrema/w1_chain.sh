#!/usr/bin/env bash
# Extrema_Swing цикл 4 — Итерация 1 (w1, бриф `agent/factory/briefs/Extrema_Swing_v4_2026-10.md` §3, решение пользователя 16а): вариант
# БЕЗ Death Cross во freqtrade, 36 пар, входы 2022-01-01 … 2026-09-29 (IS + 2026 один взгляд). 3 полных прогона:
#   W0 без креста (EMA200 4h, 2h, 2R, 480 ч) — лимит 0 и лимит 5; EMA50 4h без креста — лимит 5.
# Сверка стенд ↔ freqtrade на 36 парах по узлу с лимитом 0 (сделки стенда — runs/extrema/z/w0/trades_w0s.parquet); FreqUI.
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/w1_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
W=runs/extrema/z/w0
A='z=Z1|v=M:e200_4h,rg:off,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
B='z=Z1|v=M:e200_4h,rg:off,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=5'
C='z=Z1|v=M:e50_4h,rg:off,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=5'
bash analytics/runs/extrema/xs_ft_run.sh wf1a "$A" < /dev/null
SCRIPT=analytics/runs/extrema/xs_parity.py bash $R wf1par --zip backtest_results/extrema/wf1a.zip --trades $W/trades_w0s.parquet --node "$A" --out runs/extrema/ft/parity_wf1a.md
bash analytics/runs/extrema/xs_ft_run.sh wf1b "$B" < /dev/null
bash analytics/runs/extrema/xs_ft_run.sh wf1c "$C" < /dev/null
python3 scripts/publish_to_frequi.py --root backtest_results --notes "Extrema_Swing v4 w1" \
    backtest_results/extrema/wf1a.zip backtest_results/extrema/wf1b.zip backtest_results/extrema/wf1c.zip > runs/extrema/ft/frequi_publish_w1.txt 2>&1
echo ok > runs/extrema/stand/w1.done
