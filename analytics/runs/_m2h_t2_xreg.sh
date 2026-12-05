#!/bin/bash
# Бриф MACross2h_Pairs_Tier2 §2 (08.10.2026) — регрессия РАСШИРЕННОГО движка (`strategies_macross2h_pf/` MACrossFreqAI_2h 484f4da0, MACrossBaseline_2h 65b7adc8,
# `freqai_models_macross2h_pf/` a809183b) против zip основного движка (`strategies_macross2h/` 6e90b340 / 048a50fb, модель 622ed52f): 3 эталона эшелона 1 × 2024,
# WARMUP 6, DETAIL 1h, SUFFIX _t2xreg, оркестратор-копия `orchestrator_m2h_t2x.sh`; посделочно `_m2h_zip_equal.py` (пара, сторона, вход / выход, цены, прибыль, причина).
# Расхождение → «СТОП: регрессия расширенного движка ≠» (эскалация, бриф §5). Флаг runs/t2xr.done, лог runs/t2xr.log.
# Запуск: cd /root/freqtrade-ai; setsid nohup bash runs/_m2h_t2_xreg.sh > runs/t2xr.nohup 2>&1 < /dev/null &
set -u
cd /root/freqtrade-ai || exit 1
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
TAG=t2xr
LOG=runs/$TAG.log
log() { echo "[$(date -u +%d.%m\ %H:%M:%S)] $*" | tee -a "$LOG"; }
REFS="pp1_iota_w20_100_s3t4_h48:base pp3_iota_sl24_c30:XGBoostMultiMACross pp4b_hbar_B_c5:XGBoostMultiMACross"
Q=run_queue_$TAG.tsv
: > $Q
for c in $REFS; do printf "T2XR\tm2h/%s\t-\t%s\n" "${c%%:*}" "${c##*:}" >> $Q; done
log "=== $TAG: регрессия расширенного движка, $(wc -l < $Q) эталона × 2024; md5 $(md5sum strategies_macross2h_pf/MACrossFreqAI_2h.py | cut -c1-8) / $(md5sum strategies_macross2h_pf/MACrossBaseline_2h.py | cut -c1-8) / $(md5sum freqai_models_macross2h_pf/XGBoostMultiMACross.py | cut -c1-8) ==="
WARMUP=6 DETAIL=1h WORKERS=3 YEARS="2024" SUFFIX=_t2xreg bash orchestrator_m2h_t2x.sh $TAG $Q > runs/${TAG}_batch.nohup 2>&1
bad=0
for c in $REFS; do
  c=${c%%:*}
  ref=backtest_results/m2h/m2h/${c}_2024.zip
  new=backtest_results/m2h/m2h/${c}_2024_t2xreg.zip
  if [ ! -f "$new" ]; then log "$c: НЕТ zip копии"; bad=1; continue; fi
  out=$(docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG \
        /freqtrade/analytics/runs/_m2h_zip_equal.py /freqtrade/$ref /freqtrade/$new 2>&1)
  rc=$?
  log "$c: rc=$rc | $(echo "$out" | tail -2 | tr '\n' ' ' | cut -c1-220)"
  [ $rc -eq 0 ] || bad=1
done
log "обучений в ML-логах (ожидание 79 — каденция 7 эталонов): $(for f in runs/$TAG/m2h/*_t2xreg.txt; do printf '%s ' $(grep -c 'Starting training' $f); done)"
[ "$bad" = "0" ] && log "РЕГРЕССИЯ расширенного движка: 3 / 3 ИДЕНТИЧНЫ" || log "СТОП: регрессия расширенного движка ≠ (эскалация, бриф §5)"
touch runs/$TAG.done
