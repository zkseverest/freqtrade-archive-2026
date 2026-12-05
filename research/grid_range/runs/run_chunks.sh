#!/bin/bash
# Grid-Range: прогон одного узла (секция grid) во freqtrade ЧАСТЯМИ по парам — память ВПС3 (5 dry-ботов, MemAvailable ≈ 2 ГБ):
# 36 пар одним контейнером не влезают. Пары независимы (стейк фиксирован, одна сделка на пару), сделки частей складывает grid_report.py.
#   bash runs/run_chunks.sh <тег> '<JSON секции grid>' [<пары через пробел> | ALL] [timerange 20220101-20260101]
# Части: ALL → 3 × 12 пар (порядок универсума). Перед частью — ожидание MemAvailable ≥ 1500 МБ. Zip: backtest_results/grid/<тег>_p<k>.zip.
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
TAG=$1; G=$2; PAIRS=${3:-ALL}; TR=${4:-20220101-20260101}
ALL="1000SHIB 1INCH AAVE ADA ARPA ATOM AVAX BAND BCH BNB BTC DASH DOGE DOT EGLD ENJ ETH FIL HBAR IOTA LINK LTC NEAR OP POL QTUM SOL SUI SUSHI TAO TRX UNI XLM XMR XRP ZEC"
if [ "$PAIRS" = "ALL" ]; then
  set -- $ALL
  P1="${*:1:12}"; P2="${*:13:12}"; P3="${*:25:12}"
  CHUNKS=("$P1" "$P2" "$P3")
else
  CHUNKS=("$PAIRS")
fi
k=0
for CH in "${CHUNKS[@]}"; do
  k=$((k + 1))
  T=${TAG}_p$k
  [ -f backtest_results/grid/$T.zip ] && { echo "  $T есть"; continue; }
  while [ "$(free -m | awk '/^Mem:/ {print $7}')" -lt ${MINMEM:-1500} ]; do sleep 30; done
  python3 analytics/runs/grid_range/gen_bt_config.py --pairs $CH --out runs/bt/${T}_src.json --grid "$G" > /dev/null
  echo "=== $T ($CH) $(date -u +%FT%TZ) · MemAvailable $(free -m | awk '/^Mem:/ {print $7}') МБ"
  CPUS=${CPUS:-1} MEM=${MEM:-1300m} WARMUP=${WARMUP:-12} bash runs/run_bt.sh runs/bt/${T}_src.json $T $TR 2>&1 | grep -E "^OK|^FAIL|Absolute profit|Total/Daily|Profit factor" | head -4
done
echo "=== $TAG готов $(date -u +%FT%TZ)"
