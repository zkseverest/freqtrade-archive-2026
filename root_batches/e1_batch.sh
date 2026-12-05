#!/bin/bash
# ЭКСПЕРИМЕНТ E-1 — качественно разные наборы признаков × свип порога × годы.
# 7 наборов (12–31 признак, в бюджете §3.14) × 3 порога × 4 года = 84 прогона.
set -u
B=/root/freqtrade-ai; RUN=$B/runs/macross_E1; IMG=freqtrade-ai-freqtrade-freqai:latest
mkdir -p $RUN && chmod 777 $RUN
for S in axes weights geometry context event_core min8 std30; do
for Q in 60 70 80; do
  rm -rf $B/models/e1_${S}_q${Q}
for Y in 2023:20230101-20240101 2024:20240101-20250101 2025:20250101-20260101 2026:20260101-20260811; do
  yr=${Y%%:*}; tr=${Y##*:}
  out=$RUN/${S}_q${Q}_${yr}.txt
  [ -s "$out" ] && grep -q "Profit factor" "$out" && continue
  timeout 3600 docker run --rm \
    -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
    -v $B/freqai_models_macross:/freqtrade/user_data/freqai_models_macross \
    -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
    -v $B/models:/freqtrade/user_data/models -v $B/backtest_results:/freqtrade/user_data/backtest_results \
    $IMG backtesting --strategy MACrossFreqAI_4h \
      --strategy-path /freqtrade/user_data/strategies_macross \
      --freqaimodel-path /freqtrade/user_data/freqai_models_macross \
      --freqaimodel XGBoostRegressorMACross \
      --config /freqtrade/user_data/configs/macross/e1_${S}_q${Q}.json \
      --timerange $tr --cache none > "$out" 2>&1
done; done; done
echo BATCH_DONE > $RUN/done.flag
