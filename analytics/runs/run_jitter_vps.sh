#!/usr/bin/env bash
# Джиттер −1 д: те же годовые окна, старт на день раньше (сдвиг сетки переобучений).
# Использование: bash run_jitter_vps.sh <батч> <конфиг>
set -u
B=/root/freqtrade-ai; BATCH=$1; CFG=$2; RUN=$B/runs/$BATCH; mkdir -p "$RUN"; chmod 777 "$RUN"
for Y in 2023:20221231-20240101 2024:20231231-20250101 2025:20241231-20260101 2026:20251231-20260811; do
  yr=${Y%%:*}; tr=${Y##*:}; out=$RUN/${CFG}_${yr}.txt
  [ -s "$out" ] && grep -q "Profit factor" "$out" && continue
  timeout 2400 docker run --rm --dns 1.1.1.1 --dns 8.8.8.8 --cpus=2 --memory=2g \
    -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
    -v $B/freqai_models_macross:/freqtrade/user_data/freqai_models_macross \
    -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
    -v $B/models:/freqtrade/user_data/models -v $B/backtest_results:/freqtrade/user_data/backtest_results \
    freqtrade-ai-freqtrade-freqai:latest backtesting --strategy MACrossFreqAI_4h \
    --strategy-path /freqtrade/user_data/strategies_macross \
    --freqaimodel-path /freqtrade/user_data/freqai_models_macross --freqaimodel XGBoostMultiMACross \
    --config /freqtrade/user_data/configs/pairs/${CFG}.json --timerange $tr --cache none > "$out" 2>&1
done
rm -rf $B/models/${CFG}
echo JITTER_DONE > "$RUN/done.flag"
