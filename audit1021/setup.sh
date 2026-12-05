#!/bin/bash
# Сверка 21.10.2026 (агенты 07+02): стенд ZEC 2h bot36–40 — свой каталог, свои данные и модели (чужое не трогаем).
set -eu
B=/root/freqtrade-ai; S=$B/audit1005; A=$B/audit1021
mkdir -p $A/data/binance/futures $A/models
for f in ZEC_USDT_USDT-2h-futures ZEC_USDT_USDT-1h-futures ZEC_USDT_USDT-1h-mark ZEC_USDT_USDT-1h-funding_rate; do
  cp -p $B/data/binance/futures/$f.feather $A/data/binance/futures/
done
for n in 36 37 38 39 40; do
  mkdir -p $A/bot$n/strategies $A/bot$n/freqaimodels
  cp -p $S/bot$n/config_live.json $S/bot$n/cfg_bt.json $A/bot$n/
  cp -rp $S/bot$n/strategies/fl_ma_cross_context.py $S/bot$n/strategies/fl_ma_geometry_ext.py $S/bot$n/strategies/fl_ma_geometry.py \
         $S/bot$n/strategies/vol_state.py $S/bot$n/strategies/signals $A/bot$n/strategies/
  cp -p $S/bot$n/freqaimodels/XGBoostMultiMACross.py $A/bot$n/freqaimodels/
done
cp -p $S/dl_config.json $A/
chown -R 1000:1000 $A
echo setup ok
