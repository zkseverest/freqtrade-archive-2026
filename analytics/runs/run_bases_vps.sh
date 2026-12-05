#!/usr/bin/env bash
# Базы (MACrossBaseline_4h, без ML) на VPS-2: full-period 20230101-, 4 параллельно.
# Использование: bash run_bases_vps.sh <батч> <список_имен_конфигов.txt>   (конфиги в configs/pairs/)
set -u
B=/root/freqtrade-ai; BATCH=$1; LIST=$2; RUN=$B/runs/$BATCH; mkdir -p "$RUN"; chmod 777 "$RUN"
run_one() {
  local name=$1; local out=$RUN/$name.txt
  [ -s "$out" ] && grep -q "TOTAL" "$out" && { echo "[skip] $name"; return; }
  timeout 1800 docker run --rm --dns 1.1.1.1 --dns 8.8.8.8 --cpus=2 --memory=2g \
    -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
    -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
    -v $B/backtest_results:/freqtrade/user_data/backtest_results \
    freqtrade-ai-freqtrade-freqai:latest backtesting --strategy MACrossBaseline_4h \
    --strategy-path /freqtrade/user_data/strategies_macross \
    --config /freqtrade/user_data/configs/pairs/$name.json \
    --timerange 20230101- --cache none --export trades > "$out" 2>&1
  echo "[done] $name $(grep -c TOTAL "$out")"
}
export -f run_one; export B RUN
xargs -a "$LIST" -n1 -P4 -I{} bash -c 'run_one {}'
echo BASES_DONE > "$RUN/done.flag"
