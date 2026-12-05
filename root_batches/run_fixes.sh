#!/bin/bash
cd /root/freqtrade-ai || exit 1
SVC=freqtrade-freqai
PROG=/root/freqtrade-ai/fixes_progress.txt
: > "$PROG"
log(){ echo "[$(date -u +%H:%M:%S)] $*" | tee -a "$PROG"; }
run(){ # $1=config $2=strategy $3=logfile $4=label
  log "$4 START"
  docker compose run --rm "$SVC" backtesting --config "user_data/configs/investigation_2026-07/$1" \
    --strategy "$2" --freqaimodel XGBoostRegressorMultiTarget \
    --timerange 20250101-20260705 --timeframe 1h < /dev/null >> "$3" 2>&1
  log "$4 DONE rc=$?"
  grep -E "TOTAL|Tot Profit|stop_loss|tp_long|tp_short|time_exit" "$3" | tail -12 | tee -a "$PROG"
}
run bot20_dump7d.json PPRFreqAI_1h_ATR_v18_fi_DUMP dump7d.log "DUMP-7d (сравнение каденции)"
run bot20_inv_A3.json PPRFreqAI_1h_ATR_v18_fi_INV inv_A3.log "INV-A3 (12h тайм-экзит + intrabar TP + ценз 0.6%)"
log "ALL DONE"
