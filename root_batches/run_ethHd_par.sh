#!/bin/bash
# Раннер дедуп-132 (E1d/E1cd/E3d). Timerange из конфига.
cd /root/freqtrade-ai || exit 1
PARALLEL="${1:-2}"
LOG=/root/freqtrade-ai/eth_pkgHd.txt
run_one() {
  id="$1"; rm -rf "models/${id}" 2>/dev/null; t0=$(date +%s)
  docker compose run --rm -e OMP_NUM_THREADS=3 -e MKL_NUM_THREADS=3 -e NUMEXPR_NUM_THREADS=3 -e OPENBLAS_NUM_THREADS=3 \
    freqtrade-freqai backtesting --config "/freqtrade/user_data/configs/${id}.json" \
    --freqaimodel XGBoostRegressorMultiTarget > "pblog_${id}.txt" 2>&1
  echo "done ${id} rc=$? $(( $(date +%s) - t0 ))s $(date +%H:%M:%S)"
}
export -f run_one
IDS="eth_H_e1d_ar_is eth_H_e1d_ar_oos eth_H_e1d_rp_is eth_H_e1d_rp_oos \
eth_H_e1d_ts_is eth_H_e1d_ts_oos eth_H_e1d_fs_is eth_H_e1d_fs_oos \
eth_H_e1cd_ar_is eth_H_e1cd_ar_oos eth_H_e1cd_rp_is eth_H_e1cd_rp_oos \
eth_H_e3d_ar_is eth_H_e3d_ar_oos eth_H_e3d_rp_is eth_H_e3d_rp_oos"
echo "START pkgHd P=${PARALLEL} $(printf '%s\n' $IDS|grep -c .) конфигов (дедуп-132) $(date)" > "$LOG"
printf "%s\n" $IDS | xargs -P "$PARALLEL" -I{} bash -c 'run_one "$@"' _ {} >> "$LOG" 2>&1
echo "ALL DONE $(date)" >> "$LOG"
