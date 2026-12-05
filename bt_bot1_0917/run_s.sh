#!/bin/bash
# Сид-реплики сверки bot1: bash run_s.sh <var> <per> <seed>
set -u
W=/root/freqtrade-ai/bt_bot1_0917
VAR=$1; PER=$2; SD=$3; TAG=${VAR}_${PER}_s${SD}
case $PER in p1) TR=20260623-20260824;; p2) TR=20260824-20260914;; esac
mkdir -p $W/results/$TAG
docker run --rm --name bt1_$TAG --memory 3g --cpus 2 \
  -v $W/strategies:/freqtrade/user_data/strategies \
  -v $W/freqaimodels/XGBoostRegressorMultiTarget.py:/freqtrade/freqtrade/freqai/prediction_models/XGBoostRegressorMultiTarget.py:ro \
  -v $W/data_${VAR}:/freqtrade/user_data/data \
  -v $W/models:/freqtrade/user_data/models \
  -v $W/results:/freqtrade/user_data/backtest_results \
  -v $W/cfg_${TAG}.json:/freqtrade/user_data/cfg.json:ro \
  freqtrade-ai-freqtrade-freqai:latest backtesting \
  --config /freqtrade/user_data/cfg.json --strategy PPRFreqAI_TC_F0nf \
  --freqaimodel XGBoostRegressorMultiTarget --timerange $TR --timeframe 1h \
  --export trades --cache none --backtest-directory /freqtrade/user_data/backtest_results/$TAG \
  > $W/logs/bt_$TAG.log 2>&1
echo "exit=$?" >> $W/logs/bt_$TAG.log
touch $W/logs/$TAG.done
