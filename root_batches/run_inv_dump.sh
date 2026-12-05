#!/bin/bash
cd /root/freqtrade-ai || exit 1
SVC=freqtrade-freqai
PROG=/root/freqtrade-ai/inv_dump_progress.txt
: > "$PROG"
log(){ echo "[$(date -u +%H:%M:%S)] $*" | tee -a "$PROG"; }
rm -rf backtest_results/preds_v18fi; mkdir -p backtest_results/preds_v18fi
log "bot20 INV dump START (17 пар Q1+Q2, Fi12 own, 3d cadence, 2025-2026)"
docker compose run --rm "$SVC" backtesting \
  --config user_data/configs/investigation_2026-07/bot20_inv_dump.json \
  --strategy PPRFreqAI_1h_ATR_v18_fi_DUMP \
  --freqaimodel XGBoostRegressorMultiTarget \
  --timerange 20250101-20260705 --timeframe 1h < /dev/null >> inv_dump_backtest.log 2>&1
log "dump DONE rc=$?  files=$(ls backtest_results/preds_v18fi/ 2>/dev/null | wc -l)"
tail -4 inv_dump_backtest.log | tee -a "$PROG"
log "ALL DONE"
