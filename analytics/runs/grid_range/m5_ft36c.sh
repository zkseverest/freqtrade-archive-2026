#!/bin/bash
# Grid-Range m5 (бриф §13.1): единый прогон freqtrade 36 пар одним ботом для НОСИТЕЛЯ без ML (контроль: К6, К6_8, GW8) — как runs/m3_ft36.sh, но секция grid —
# носитель из gl_nodes.CARRIER_NODES (+ GX поверх), класс GridRangePredFile (ml none). Режим: MEM 3500m (FAIL по памяти → 4000m), CPUS 2, MemAvailable ≥ 2500 МБ, пауза 30 с.
#   bash runs/m5_ft36c.sh <тег> <носитель> ['<GX JSON>']
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
export R
TAG=$1; CAR=$2; GXJ=${3:-"{}"}
A=analytics/runs/grid_range
ALL="1000SHIB 1INCH AAVE ADA ARPA ATOM AVAX BAND BCH BNB BTC DASH DOGE DOT EGLD ENJ ETH FIL HBAR IOTA LINK LTC NEAR OP POL QTUM SOL SUI SUSHI TAO TRX UNI XLM XMR XRP ZEC"
[ -f backtest_results/grid/$TAG.zip ] && { echo "$TAG есть"; exit 0; }
G=$(python3 $A/gl_m5_nodes.py ftgrid --carrier $CAR --gx "$GXJ")
python3 $A/gen_bt_config.py --pairs $ALL --max-open-trades 36 --out runs/bt/${TAG}_src.json --grid "$G" > /dev/null
for MEM in 3500m 4000m; do
  until [ "$(free -m | awk '/^Mem:/ {print $7}')" -ge 2500 ]; do sleep 20; done
  echo "=== $TAG GridRangePredFile ($CAR) GX=$GXJ MEM $MEM $(date -u +%FT%TZ) · MemAvailable $(free -m | awk '/^Mem:/ {print $7}') МБ"
  ( while sleep 5; do docker stats --no-stream --format '{{.Name}} {{.MemUsage}}' | grep -v ' dry-\|^dry-' ; done ) > runs/bt/${TAG}.mem 2>/dev/null &
  SP=$!
  STRAT=GridRangePredFile CPUS=2 MEM=$MEM WARMUP=12 bash runs/run_bt_m2.sh runs/bt/${TAG}_src.json $TAG 20220101-20261001 2>&1 | grep -E "^OK|^FAIL|Absolute profit|Total/Daily|Profit factor" | head -5
  kill $SP 2>/dev/null
  echo "пик памяти контейнера: $(awk '{print $2}' runs/bt/${TAG}.mem | sort -h | tail -1)"
  [ -f backtest_results/grid/$TAG.zip ] && break
  grep -qiE "killed|memory|oom" runs/bt/$TAG.txt || break
done
sleep 30
