#!/bin/bash
# Раннер Пакета H (1h: E1→E1c→E3). Timerange — из конфига (генератор проставил is/oos).
cd /root/freqtrade-ai || exit 1
PARALLEL="${1:-2}"
LOG=/root/freqtrade-ai/eth_pkgH.txt

run_one() {
  id="$1"
  rm -rf "models/${id}" 2>/dev/null
  t0=$(date +%s)
  docker compose run --rm \
    -e OMP_NUM_THREADS=3 -e MKL_NUM_THREADS=3 -e NUMEXPR_NUM_THREADS=3 -e OPENBLAS_NUM_THREADS=3 \
    freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/${id}.json" \
    --freqaimodel XGBoostRegressorMultiTarget \
    > "pblog_${id}.txt" 2>&1
  echo "done ${id} rc=$? $(( $(date +%s) - t0 ))s $(date +%H:%M:%S)"
}
export -f run_one

# Порядок: E1 (ar,rp приоритет, потом ts,fs) → E1c → E3
IDS="eth_H_e1_ar_is eth_H_e1_ar_oos eth_H_e1_rp_is eth_H_e1_rp_oos \
eth_H_e1_ts_is eth_H_e1_ts_oos eth_H_e1_fs_is eth_H_e1_fs_oos \
eth_H_e1c_ar_is eth_H_e1c_ar_oos eth_H_e1c_rp_is eth_H_e1c_rp_oos \
eth_H_e3_ar_is eth_H_e3_ar_oos eth_H_e3_rp_is eth_H_e3_rp_oos"

echo "START pkgH P=${PARALLEL} $(printf '%s\n' $IDS | grep -c .) конфигов (1h: E1/E1c/E3) $(date)" > "$LOG"
printf "%s\n" $IDS | xargs -P "$PARALLEL" -I{} bash -c 'run_one "$@"' _ {} >> "$LOG" 2>&1
echo "ALL DONE $(date)" >> "$LOG"
