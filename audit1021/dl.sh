#!/bin/bash
# Сверка 21.10.2026: докачка ZEC 2h + 1h (детализация) + mark + funding в СВОЙ каталог данных audit1021/data.
set -u
B=/root/freqtrade-ai; A=$B/audit1021; IMG=freqtrade-ai-freqtrade-freqai:latest
cd $A || exit 1
run() {  # $1 tf, $2 timerange
  docker run --rm --dns 1.1.1.1 --cpus=1 --memory=1g -v $A/data:/freqtrade/user_data/data -v $A/dl_config.json:/cfg.json:ro $IMG \
    download-data --config /cfg.json --trading-mode futures --timeframes $1 --timerange $2 --pairs ZEC/USDT:USDT 2>&1 | grep -vE "━|Downloading" | tail -6
}
echo "=== dl start $(date -u +%T)"
run 2h 20240101-
run 1h 20250101-
echo "=== dl done $(date -u +%T)"
touch $A/dl.done
