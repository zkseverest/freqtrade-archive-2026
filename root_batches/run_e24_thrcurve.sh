#!/bin/bash
cd /root/freqtrade-ai
ls configs/ichimoku_hyp/ichi_e24m00_g2a_*.json configs/ichimoku_hyp/ichi_e24m20_g2a_*.json configs/ichimoku_hyp/ichi_e24m30_g2a_*.json configs/ichimoku_hyp/ichi_e24m40_g2a_*.json configs/ichimoku_hyp/ichi_e24m60_g2a_*.json configs/ichimoku_hyp/ichi_e24m60v9_g2a_*.json | xargs -n1 basename | sed "s/\.json$//" | \
  xargs -P 2 -I{} bash -c "docker compose run --rm freqtrade-freqai backtesting --config /freqtrade/user_data/configs/ichimoku_hyp/{}.json --freqaimodel CascadeIchimokuXGB --cache none > /root/freqtrade-ai/runs/ichimoku_hyp/{}.log 2>&1; echo DONE: {}"
