#!/bin/bash
# Сверочный бэктест bot1 (2026-09-17). Запуск: bash run.sh <var:full|live> <per:p1|p2>
set -u
W=/root/freqtrade-ai/bt_bot1_0917
VAR=$1; PER=$2
case $PER in p1) TR=20260623-20260824;; p2) TR=20260824-20260914;; esac
docker run --rm --name bt1_${VAR}_${PER} --memory 3g --cpus 3 \
  -v $W/strategies:/freqtrade/user_data/strategies \
  -v $W/freqaimodels/XGBoostRegressorMultiTarget.py:/freqtrade/freqtrade/freqai/prediction_models/XGBoostRegressorMultiTarget.py:ro \
  -v $W/data_${VAR}:/freqtrade/user_data/data \
  -v $W/models:/freqtrade/user_data/models \
  -v $W/results:/freqtrade/user_data/backtest_results \
  -v $W/cfg_${VAR}_${PER}.json:/freqtrade/user_data/cfg.json:ro \
  freqtrade-ai-freqtrade-freqai:latest backtesting \
  --config /freqtrade/user_data/cfg.json --strategy PPRFreqAI_TC_F0nf \
  --freqaimodel XGBoostRegressorMultiTarget --timerange $TR --timeframe 1h \
  --export trades --cache none \
  --backtest-directory /freqtrade/user_data/backtest_results/${VAR}_${PER} --notes bt1_0917_${VAR}_${PER} > $W/logs/bt_${VAR}_${PER}.log 2>&1
echo "exit=$?" >> $W/logs/bt_${VAR}_${PER}.log
touch $W/logs/${VAR}_${PER}.done
