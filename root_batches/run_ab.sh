#!/bin/bash
# A/B «ценность ML-гейта» v18_fi — докачка данных + FreqAI-бэктест с выгрузкой предсказаний.
cd /root/freqtrade-ai || exit 1
PROG=/root/freqtrade-ai/ab_progress.txt
: > "$PROG"
log(){ echo "[$(date -u +%H:%M:%S)] $*" | tee -a "$PROG"; }

SVC=$(docker compose config --services 2>/dev/null | head -1)
log "SERVICE=$SVC"
[ -z "$SVC" ] && { log "НЕТ сервиса в compose — стоп"; exit 1; }

PAIRS="XMR/USDT:USDT AAVE/USDT:USDT SUI/USDT:USDT XRP/USDT:USDT LINK/USDT:USDT ETH/USDT:USDT IOTA/USDT:USDT DOT/USDT:USDT QTUM/USDT:USDT ATOM/USDT:USDT BCH/USDT:USDT BTC/USDT:USDT SOL/USDT:USDT"

log "download main 20250101-20260705"
docker compose run --rm "$SVC" download-data --pairs $PAIRS --timeframes 1h \
  --timerange 20250101-20260705 --trading-mode futures < /dev/null >> ab_download.log 2>&1
log "download rc=$?  (Downloaded lines: $(grep -c 'Downloaded data for' ab_download.log))"

log "prepend 20250101-20251101"
docker compose run --rm "$SVC" download-data --pairs $PAIRS --timeframes 1h \
  --timerange 20250101-20251101 --trading-mode futures --prepend < /dev/null >> ab_download.log 2>&1
log "prepend rc=$?"

# диапазоны данных (sanity)
python3 - <<'PY' 2>>"$PROG" | tee -a "$PROG"
import pandas as pd, glob, os
d="/root/freqtrade-ai/data/binance/futures"
for p in ["BCH","AAVE","XMR","LINK","BTC"]:
    f=f"{d}/{p}_USDT_USDT-1h-futures.feather"
    if os.path.exists(f):
        x=pd.read_feather(f); print(f"  {p}: {len(x)} {x.date.iloc[0].date()}..{x.date.iloc[-1].date()}")
    else:
        print(f"  {p}: MISSING")
PY

rm -rf backtest_results/preds_v18fi; mkdir -p backtest_results/preds_v18fi
log "backtest START (v18fi_ab, 11 пар, 2025-01→2026-07, bt_period 7d)"
docker compose run --rm "$SVC" backtesting \
  --config user_data/configs/investigation_2026-07/bot19_ab.json \
  --strategy PPRFreqAI_1h_ATR_v18_fi_DUMP \
  --freqaimodel XGBoostRegressorMultiTarget \
  --timerange 20250101-20260705 --timeframe 1h < /dev/null >> ab_backtest.log 2>&1
RC=$?
log "backtest DONE rc=$RC"
log "dump files: $(ls backtest_results/preds_v18fi/ 2>/dev/null | wc -l)"
ls -la backtest_results/preds_v18fi/ 2>/dev/null | tee -a "$PROG"
tail -5 ab_backtest.log | tee -a "$PROG"
log "ALL DONE"
