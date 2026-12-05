#!/bin/bash
# Перегон витринных intra-прогонов с тегированным движком (intra_add) для FreqUI
B=/root/freqtrade-ai
run() { local cfg=$1 tr=$2
  local rdir=$B/backtest_results/xfc/_tmp_show_$cfg; rm -rf "$rdir"; mkdir -p "$rdir"; chmod 777 "$rdir"
  docker run --rm --dns 1.1.1.1 --cpus=2 --memory=2g \
    -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
    -v $B/freqai_models_macross:/freqtrade/user_data/freqai_models_macross \
    -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
    -v $B/models:/freqtrade/user_data/models -v $rdir:/freqtrade/user_data/backtest_results \
    freqtrade-ai-freqtrade-freqai:latest backtesting --strategy MACrossFreqAI_4h \
    --strategy-path /freqtrade/user_data/strategies_macross \
    --freqaimodel-path /freqtrade/user_data/freqai_models_macross --freqaimodel XGBoostMultiMACross \
    --config /freqtrade/user_data/configs/pairs/$cfg.json --timerange $tr --cache none --export trades \
    > /dev/null 2>&1
  local z=$(ls $rdir/*.zip 2>/dev/null | head -1)
  [ -n "$z" ] && mv "$z" $B/backtest_results/xfc/show_${cfg}.zip && mv "${z%.zip}.meta.json" $B/backtest_results/xfc/show_${cfg}.meta.json 2>/dev/null
  rm -rf "$rdir" $B/models/$cfg
  echo "[done] $cfg"
}
run n2ib_k035m20_s42 20250101-20260101 &
run n2ic_k05m20_s42 20250101-20260101 &
run n2ie_k035m20_s42 20240101-20250101 &
run n2io_k075m15_s42 20250101-20260101 &
wait
run n2ir_k05m10_s42 20250101-20260101
echo ALL_DONE
