#!/bin/bash
set -u
B=/root/freqtrade-ai; RUN=$B/runs/macross_F1; IMG=freqtrade-ai-freqtrade-freqai:latest
mkdir -p $RUN && chmod 777 $RUN
rm -rf $B/models/macross_ml_q80 $B/models/macross_ml_q85
for Q in 80 85; do
for Y in 2023:20230101-20240101 2024:20240101-20250101 2025:20250101-20260101 2026:20260101-20260811; do
  yr=${Y%%:*}; tr=${Y##*:}
  timeout 3600 docker run --rm \
    -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
    -v $B/freqai_models_macross:/freqtrade/user_data/freqai_models_macross \
    -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
    -v $B/models:/freqtrade/user_data/models -v $B/backtest_results:/freqtrade/user_data/backtest_results \
    $IMG backtesting --strategy MACrossFreqAI_4h \
      --strategy-path /freqtrade/user_data/strategies_macross \
      --freqaimodel-path /freqtrade/user_data/freqai_models_macross \
      --freqaimodel XGBoostRegressorMACross \
      --config /freqtrade/user_data/configs/macross/ml_q${Q}.json \
      --timerange $tr --cache none > $RUN/ml_q${Q}_${yr}.txt 2>&1
done; done
echo DONE > $RUN/q80_done.flag
