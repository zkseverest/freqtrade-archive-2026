#!/bin/bash
cd /root/freqtrade-ai
for m in 0.25 0.75; do
  docker run --rm \
    -v /root/freqtrade-ai/models:/freqtrade/user_data/models \
    -v /root/freqtrade-ai/strategies:/freqtrade/user_data/strategies \
    -v /root/freqtrade-ai/data:/freqtrade/user_data/data \
    -e S1_STRAT_DIR=/freqtrade/user_data/strategies \
    -e S1_DATA=/freqtrade/user_data/data/binance/futures/ETH_USDT_USDT-1h-futures.feather \
    -e S1_OUT=/freqtrade/user_data/models/_e24 \
    -e E24_MASK=base -e E24_TARGET=mfe -e E24_BUDGET=15 -e E24_MFE_MARGIN=$m \
    --entrypoint python3 freqtrade-ai-freqtrade-freqai:latest \
    /freqtrade/user_data/models/eth_e24_select.py > /root/freqtrade-ai/runs/e24_sel_mfe_m$m.log 2>&1
  echo "DONE margin $m"
done
