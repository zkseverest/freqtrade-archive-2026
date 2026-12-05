#!/bin/bash
cd /root/freqtrade-ai
for spec in "base regime 15" "base mfe 15" "base meta 30"; do
  set -- $spec
  docker run --rm \
    -v /root/freqtrade-ai/models:/freqtrade/user_data/models \
    -v /root/freqtrade-ai/strategies:/freqtrade/user_data/strategies \
    -v /root/freqtrade-ai/data:/freqtrade/user_data/data \
    -e S1_STRAT_DIR=/freqtrade/user_data/strategies \
    -e S1_DATA=/freqtrade/user_data/data/binance/futures/ETH_USDT_USDT-1h-futures.feather \
    -e S1_OUT=/freqtrade/user_data/models/_e24 \
    -e E24_MASK=$1 -e E24_TARGET=$2 -e E24_BUDGET=$3 \
    --entrypoint python3 freqtrade-ai-freqtrade-freqai:latest \
    /freqtrade/user_data/models/eth_e24_select.py > /root/freqtrade-ai/runs/e24_sel_$1_$2.log 2>&1
  echo "DONE $1 $2"
done
