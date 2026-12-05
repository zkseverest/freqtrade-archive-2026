#!/bin/bash
cd /root/freqtrade-ai || exit 1
SVC=freqtrade-freqai
PROG=/root/freqtrade-ai/inv_A_progress.txt
: > "$PROG"
log(){ echo "[$(date -u +%H:%M:%S)] $*" | tee -a "$PROG"; }
log "INV-A backtest START (fade PPR, invert_gate, RR1, fade-стоп, 17 пар, 3d, 2025-2026)"
docker compose run --rm "$SVC" backtesting \
  --config user_data/configs/investigation_2026-07/bot20_inv_A.json \
  --strategy PPRFreqAI_1h_ATR_v18_fi_INV \
  --freqaimodel XGBoostRegressorMultiTarget \
  --timerange 20250101-20260705 --timeframe 1h < /dev/null >> inv_A_backtest.log 2>&1
log "INV-A DONE rc=$?"
grep -A6 "BACKTESTING REPORT\|Tot Profit" inv_A_backtest.log | tail -12 | tee -a "$PROG"
tail -3 inv_A_backtest.log | tee -a "$PROG"
log "ALL DONE"
