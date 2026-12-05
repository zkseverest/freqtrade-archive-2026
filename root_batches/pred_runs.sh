#!/bin/bash
# Перегон ctrl-узлов с СОХРАНЕНИЕМ каталога моделей — ради backtesting_predictions
# (квантильная проверка score→PnL). Годы подряд в одном каталоге (правило §10.3 п.2).
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
RUN=$B/runs/predq; mkdir -p $RUN; chmod 777 $RUN
tr_of () { case "$1" in 2022) echo 20220101-20230101;; 2023) echo 20230101-20240101;; 2024) echo 20240101-20250101;; 2025) echo 20250101-20260101;; esac; }
one_cfg () {
  local cfg=$1
  for yr in 2022 2023 2024 2025; do
    local tr=$(tr_of $yr)
    local rdir=$RUN/_tmp_${cfg}_${yr}
    rm -rf "$rdir"; mkdir -p "$rdir"; chmod 777 "$rdir"
    timeout 2400 docker run --rm --dns 1.1.1.1 --cpus=2 --memory=2g \
      -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
      -v $B/freqai_models_macross:/freqtrade/user_data/freqai_models_macross \
      -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
      -v $B/models:/freqtrade/user_data/models -v $rdir:/freqtrade/user_data/backtest_results \
      $IMG backtesting --strategy MACrossFreqAI_4h \
        --strategy-path /freqtrade/user_data/strategies_macross \
        --freqaimodel-path /freqtrade/user_data/freqai_models_macross --freqaimodel XGBoostMultiMACross \
        --config /freqtrade/user_data/configs/pairs/${cfg}.json \
        --timerange $tr --cache none > $RUN/${cfg}_${yr}.txt 2>&1
    local z=$(ls $rdir/*.zip 2>/dev/null | head -1)
    [ -n "$z" ] && mv "$z" $RUN/${cfg}_${yr}.zip
    rm -rf "$rdir"
    echo "[$(date -u +%T)] $cfg $yr done" >> $RUN/_progress.log
  done
  # модели НЕ удаляем — в них backtesting_predictions
}
one_cfg d2fx_ctrl_s42 & one_cfg d2fc_ctrl_s42 &
wait
one_cfg d2fr_ctrl_s42 & one_cfg d2ge_ctrl_s42 &
wait
touch $RUN/done.flag
echo "predq ЗАВЕРШЁН $(date -u +%T)" >> $RUN/_progress.log
