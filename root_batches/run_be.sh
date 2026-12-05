#!/bin/bash
cd /root/freqtrade-ai
rm -f runs/ichimoku_hyp/_be.log
for t in abe20 abe15 bbe20; do
  for p in 2024 solo oos26; do echo "ichimoku1h_${t}_${p}"; done
done | xargs -P 2 -I{} bash -c 'cd /root/freqtrade-ai && docker compose run --rm freqtrade-freqai backtesting --config /freqtrade/user_data/configs/ichimoku_hyp/{}.json --freqaimodel CascadeIchimokuXGB --cache none > /root/freqtrade-ai/runs/ichimoku_hyp/{}.log 2>&1; echo "DONE: {}" >> /root/freqtrade-ai/runs/ichimoku_hyp/_be.log'
echo BE_COMPLETE >> runs/ichimoku_hyp/_be.log
