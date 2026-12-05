#!/bin/bash
# Grid-Range m3 (бриф §10.0 — решение пользователя 14.10: «На ВПС3 достаточно места»): ЕДИНЫЙ прогон freqtrade 36 пар одним ботом.
# Режим trade-b6: MEM 3500m (при FAIL по памяти — повтор 4000m), CPUS 2, перед стартом MemAvailable ≥ 2500 МБ, пауза 30 с после прогона; пик памяти — docker stats.
#   bash runs/m3_ft36.sh <тег> <№ узла> <max_open_trades> ['<GX JSON поверх секции grid>']
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
export R
TAG=$1; NUM=$2; MOT=$3; GXJ=${4:-"{}"}
A=analytics/runs/grid_range
ALL="1000SHIB 1INCH AAVE ADA ARPA ATOM AVAX BAND BCH BNB BTC DASH DOGE DOT EGLD ENJ ETH FIL HBAR IOTA LINK LTC NEAR OP POL QTUM SOL SUI SUSHI TAO TRX UNI XLM XMR XRP ZEC"
[ -f backtest_results/grid/$TAG.zip ] && { echo "$TAG есть"; exit 0; }
G0=$(python3 $A/gl_m2_nodes.py grid --num $NUM)
G=$(python3 -c 'import json, sys; g = json.loads(sys.argv[1]); g.update(json.loads(sys.argv[2])); print(json.dumps(g, ensure_ascii=False))' "$G0" "$GXJ")
CLS=$(python3 $A/gl_m2_nodes.py cls --num $NUM)
python3 $A/gen_bt_config.py --pairs $ALL --max-open-trades $MOT --out runs/bt/${TAG}_src.json --grid "$G" > /dev/null
for MEM in 3500m 4000m; do
  until [ "$(free -m | awk '/^Mem:/ {print $7}')" -ge 2500 ]; do sleep 20; done
  echo "=== $TAG $CLS max_open_trades $MOT GX=$GXJ MEM $MEM $(date -u +%FT%TZ) · MemAvailable $(free -m | awk '/^Mem:/ {print $7}') МБ"
  ( while sleep 5; do docker stats --no-stream --format '{{.Name}} {{.MemUsage}}' | grep -v ' dry-\|^dry-' ; done ) > runs/bt/${TAG}.mem 2>/dev/null &
  SP=$!
  STRAT=$CLS CPUS=2 MEM=$MEM WARMUP=12 bash runs/run_bt_m2.sh runs/bt/${TAG}_src.json $TAG 20220101-20261001 2>&1 | grep -E "^OK|^FAIL|Absolute profit|Total/Daily|Profit factor" | head -5
  kill $SP 2>/dev/null
  echo "пик памяти контейнера: $(awk '{print $2}' runs/bt/${TAG}.mem | sort -h | tail -1)"
  [ -f backtest_results/grid/$TAG.zip ] && break
  grep -qiE "killed|memory|oom" runs/bt/$TAG.txt || break
done
sleep 30
