#!/usr/bin/env bash
# x4 часть 2: freqtrade 36 пар (входы 2022-01-01 … 2026-09-29: IS + 2026 один взгляд) по финалистам F1–F4 + F4 с лимитом 5 позиций,
# сверка стенд ↔ freqtrade на 36 парах, публикация во FreqUI, диверсификация с MACross (bot34 / bot35) и MR (K2·388, bot43 c1).
set -uo pipefail
cd /root/freqtrade-ai
D=runs/extrema/stand
N=analytics/runs/extrema/nodes_x4.txt
F4L5='det=zz20hl|tf=2h|sd=L|ex=take|st=2|tp=4|bh=120|f=vr90+ll|lim=5'
# стенд F4 с лимитом 5 — сделки для сверки
bash analytics/runs/extrema/stand_run.sh x4s5 sweep --data runs/grid_m7/data/binance/futures --out $D/x4 --tag x4s5 --nodes "$F4L5" --save all
i=0
while read -r NODE; do
  [[ -z "$NODE" || "$NODE" == \#* ]] && continue
  i=$((i + 1))
  bash analytics/runs/extrema/xs_ft_run.sh f$i "$NODE" < /dev/null
  SCRIPT=analytics/runs/extrema/xs_parity.py bash analytics/runs/extrema/stand_run.sh x4fpar$i \
      --zip backtest_results/extrema/f$i.zip --trades $D/x4/trades_x4s.parquet --node "$NODE" \
      --out runs/extrema/ft/parity_f$i.md < /dev/null
done < $N
bash analytics/runs/extrema/xs_ft_run.sh f4l5 "$F4L5" < /dev/null
SCRIPT=analytics/runs/extrema/xs_parity.py bash analytics/runs/extrema/stand_run.sh x4fpar4l5 \
    --zip backtest_results/extrema/f4l5.zip --trades $D/x4/trades_x4s5.parquet --node "$F4L5" \
    --out runs/extrema/ft/parity_f4l5.md < /dev/null
python3 scripts/publish_to_frequi.py --root backtest_results --notes "Extrema_Swing v2 x4" \
    backtest_results/extrema/f1.zip backtest_results/extrema/f2.zip backtest_results/extrema/f3.zip \
    backtest_results/extrema/f4.zip backtest_results/extrema/f4l5.zip > runs/extrema/ft/frequi_publish.txt 2>&1
SCRIPT=analytics/runs/ici/ici_diversify_trades.py bash analytics/runs/extrema/stand_run.sh x4div \
    --ici F1=backtest_results/extrema/f1.zip,F2=backtest_results/extrema/f2.zip,F3=backtest_results/extrema/f3.zip,F4=backtest_results/extrema/f4.zip,F4L5=backtest_results/extrema/f4l5.zip \
    --m2h runs/ici/ref/m2h --mr runs/ici/ref/mr --out runs/extrema/ft/diversify.md < /dev/null
echo ok > runs/extrema/ft/x4f.done
