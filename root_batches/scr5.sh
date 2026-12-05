#!/bin/bash
# V1-кресты POL на синтетической MATIC-истории (--datadir data/synth/binance)
set -u
B=/root/freqtrade-ai
RUN=$B/runs/scr5; mkdir -p $RUN; chmod 777 $RUN
for cross in 520 1050 20100; do
  for yr in 2021 2022 2023 2024 2025 2026; do
    tr="${yr}0101-$((yr+1))0101"; [ $yr = 2026 ] && tr="20260101-20260830"
    rdir=$RUN/_tmp_${cross}_${yr}; rm -rf $rdir; mkdir -p $rdir; chmod 777 $rdir
    timeout 900 docker run --rm --cpus=2 --memory=2g \
      -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
      -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
      -v $rdir:/freqtrade/user_data/backtest_results \
      freqtrade-ai-freqtrade-freqai:latest backtesting --strategy MACrossBaseline_4h \
      --strategy-path /freqtrade/user_data/strategies_macross \
      --config /freqtrade/user_data/configs/pairs/scr5_xau${cross}.json \
      --datadir /freqtrade/user_data/data/synth/binance \
      --timerange $tr --cache none > $RUN/xau${cross}_${yr}.txt 2>&1
    z=$(ls $rdir/*.zip 2>/dev/null | head -1)
    [ -n "$z" ] && mv "$z" $RUN/scr5_xau${cross}_${yr}.zip
    rm -rf $rdir
    echo "[$(date -u +%T)] xau$cross $yr" >> $RUN/_progress.log
  done &
done
wait
touch $RUN/done.flag
