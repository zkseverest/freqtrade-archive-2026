#!/bin/bash
# Grid-Range m3 (бриф §10.3): прогон узла m2 во freqtrade ЧАСТЯМИ по 12 пар (как run_chunks_m2.sh) с переопределениями секции grid из GX (JSON поверх узла),
# например плечо и диагностика ликвидаций: GX='{"leverage": 10, "liq_log": true}'.
#   GX='{"leverage":5,"liq_log":true}' bash runs/run_chunks_m3.sh <тег> <№ узла> [<пары через пробел> | ALL] [timerange 20220101-20261001]
# Перед частью — ожидание MemAvailable ≥ 1500 МБ. Zip: backtest_results/grid/<тег>_p<k>.zip (готовые части не пересчитываются); лог freqtrade — runs/bt/<тег>_p<k>.txt.
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
export R
TAG=$1; NUM=$2; PAIRS=${3:-ALL}; TR=${4:-20220101-20261001}
A=analytics/runs/grid_range
ALL="1000SHIB 1INCH AAVE ADA ARPA ATOM AVAX BAND BCH BNB BTC DASH DOGE DOT EGLD ENJ ETH FIL HBAR IOTA LINK LTC NEAR OP POL QTUM SOL SUI SUSHI TAO TRX UNI XLM XMR XRP ZEC"
G0=$(python3 $A/gl_m2_nodes.py grid --num $NUM)
G=$(python3 -c 'import json, sys; g = json.loads(sys.argv[1]); g.update(json.loads(sys.argv[2])); print(json.dumps(g, ensure_ascii=False))' "$G0" "${GX:-{\}}")
CLS=${STRAT:-$(python3 $A/gl_m2_nodes.py cls --num $NUM)}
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
  python3 $A/gen_bt_config.py --pairs $CH --out runs/bt/${T}_src.json --grid "$G" > /dev/null
  echo "=== $T $CLS ($CH) GX=${GX:-} $(date -u +%FT%TZ) · MemAvailable $(free -m | awk '/^Mem:/ {print $7}') МБ"
  STRAT=$CLS CPUS=${CPUS:-1} MEM=${MEM:-1500m} WARMUP=${WARMUP:-12} bash runs/run_bt_m2.sh runs/bt/${T}_src.json $T $TR 2>&1 | grep -E "^OK|^FAIL|Absolute profit|Total/Daily|Profit factor|Error|error" | head -6
done
echo "=== $TAG готов $(date -u +%FT%TZ)"
