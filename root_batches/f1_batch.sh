#!/bin/bash
# ЭКСПЕРИМЕНТ F-1 — деньги с ML-фильтром: свип перцентильного порога × годы.
# ⚠️ Прямой docker run, а НЕ compose: compose VPS-2 монтирует только свои каталоги
# (strategies, strategies_sol, strategies_zec) и не видит strategies_macross.
# Общий identifier: модели обучаются один раз, пороги применяются к готовым предсказаниям.
set -u
B=/root/freqtrade-ai
RUN=$B/runs/macross_F1
IMG=freqtrade-ai-freqtrade-freqai:latest
mkdir -p $RUN && chmod 777 $RUN
mkdir -p $B/models $B/backtest_results && chmod -R 777 $B/models $B/backtest_results
rm -rf $B/models/macross_ml                      # чистка перед серией (правило проекта)

for Q in 30 40 50 60 70; do
for Y in 2023:20230101-20240101 2024:20240101-20250101 2025:20250101-20260101 2026:20260101-20260811; do
  yr=${Y%%:*}; tr=${Y##*:}
  out=$RUN/ml_q${Q}_${yr}.txt
  [ -s "$out" ] && grep -q "Profit factor" "$out" && continue
  timeout 3600 docker run --rm \
    -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
    -v $B/freqai_models_macross:/freqtrade/user_data/freqai_models_macross \
    -v $B/configs:/freqtrade/user_data/configs \
    -v $B/data:/freqtrade/user_data/data \
    -v $B/models:/freqtrade/user_data/models \
    -v $B/backtest_results:/freqtrade/user_data/backtest_results \
    $IMG backtesting \
      --strategy MACrossFreqAI_4h \
      --strategy-path /freqtrade/user_data/strategies_macross \
      --freqaimodel-path /freqtrade/user_data/freqai_models_macross \
      --freqaimodel XGBoostRegressorMACross \
      --config /freqtrade/user_data/configs/macross/ml_q${Q}.json \
      --timerange $tr --cache none > "$out" 2>&1
done; done
echo BATCH_DONE > $RUN/done.flag
