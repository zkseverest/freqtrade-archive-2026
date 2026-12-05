#!/bin/bash
# XAU V2: свип меток на синтетике (--datadir synth), 3 потока
set -u
B=/root/freqtrade-ai
RUN=$B/runs/scr7; mkdir -p $RUN; chmod 777 $RUN
run_one () {
  local cfg=$1 yr=$2
  local tr="${yr}0101-$((yr+1))0101"; [ $yr = 2026 ] && tr="20260101-20260830"
  local rdir=$RUN/_tmp_${cfg}_${yr}; rm -rf $rdir; mkdir -p $rdir; chmod 777 $rdir
  timeout 900 docker run --rm --cpus=2 --memory=2g \
    -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
    -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
    -v $rdir:/freqtrade/user_data/backtest_results \
    freqtrade-ai-freqtrade-freqai:latest backtesting --strategy MACrossBaseline_4h \
    --strategy-path /freqtrade/user_data/strategies_macross \
    --config /freqtrade/user_data/configs/pairs/${cfg}.json \
    --datadir /freqtrade/user_data/data/synth/binance \
    --timerange $tr --cache none > $RUN/${cfg}_${yr}.txt 2>&1
  local z=$(ls $rdir/*.zip 2>/dev/null | head -1)
  [ -n "$z" ] && mv "$z" $RUN/${cfg}_${yr}.zip
  rm -rf $rdir
  echo "[$(date -u +%T)] $cfg $yr" >> $RUN/_progress.log
}
i=0
while read -r cfg; do
  ( for yr in 2021 2022 2023 2024 2025 2026; do run_one "$cfg" "$yr"; done ) &
  i=$((i+1)); [ $((i % 3)) = 0 ] && wait
done < $B/scr7_names.txt
wait
touch $RUN/done.flag
