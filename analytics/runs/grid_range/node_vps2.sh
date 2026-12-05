#!/bin/bash
# Grid-Range (ВПС2): один узел на 36 парах одним контейнером + сводка. Вызывается из queue_v5_vps2.sh (xargs -P).
#   bash runs/node_vps2.sh <тег> '<JSON секции grid>' [timerange]
set -u
export R=${R:-/root/freqtrade-ai/research/grid_range} DATA=${DATA:-/root/freqtrade-ai/research/grid_range/data} IMG=${IMG:-freqtrade-ai-freqtrade-freqai:latest}
cd $R
TAG=$1; G=$2; TR=${3:-20220101-20260101}
if [ -f backtest_results/grid/$TAG.zip ]; then echo "  $TAG есть"; exit 0; fi
python3 analytics/runs/grid_range/gen_bt_config.py --out runs/bt/${TAG}_src.json --grid "$G" > /dev/null
echo "=== $TAG $G старт $(date -u +%FT%TZ)"
CPUS=${CPUS:-1} MEM=${MEM:-3000m} WARMUP=${WARMUP:-12} bash runs/run_bt.sh runs/bt/${TAG}_src.json $TAG $TR 2>&1 | grep -E "^OK|^FAIL|Absolute profit|Profit factor|Total/Daily" | head -4
MEM=1500m bash runs/run_py.sh analytics/runs/grid_range/grid_report.py --zips "backtest_results/grid/$TAG.zip" --title $TAG \
    --out analytics/runs/grid_range/out/${TAG}_report.md --years 2022 2023 2024 2025 --n-pairs 36 > /dev/null 2>&1
echo "=== $TAG готов $(date -u +%FT%TZ)"
