#!/bin/bash
# Параллельный раннер Пакета F (dual-абляции): конфиги eth_D_<tag>_*.json, пул xargs -P.
cd /root/freqtrade-ai || exit 1
PARALLEL="${1:-3}"
TAGS="${2:-exd tsd}"
LOG=/root/freqtrade-ai/eth_pkgF.txt

run_one() {
  id="$1"
  case "$id" in
    *_oos26_*) tr="20260101-20260623" ;;
    *)         tr="20250101-20260101" ;;
  esac
  rm -rf "models/${id}" 2>/dev/null
  t0=$(date +%s)
  docker compose run --rm \
    -e OMP_NUM_THREADS=3 -e MKL_NUM_THREADS=3 -e NUMEXPR_NUM_THREADS=3 -e OPENBLAS_NUM_THREADS=3 \
    freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/configs/${id}.json" \
    --freqaimodel XGBoostRegressorMultiTarget \
    --timerange "$tr" > "pblog_${id}.txt" 2>&1
  echo "done ${id} rc=$? $(( $(date +%s) - t0 ))s $(date +%H:%M:%S)"
}
export -f run_one

IDS=""
for tag in $TAGS; do
  for f in configs/eth_D_${tag}_*.json; do
    [ -e "$f" ] || continue
    IDS="${IDS} $(basename "$f" .json)"
  done
done

echo "START pkgF P=${PARALLEL} tags=[${TAGS}] $(printf '%s\n' $IDS | grep -c .) конфигов $(date)" > "$LOG"
printf "%s\n" $IDS | grep . | xargs -P "$PARALLEL" -I{} bash -c 'run_one "$@"' _ {} >> "$LOG" 2>&1
echo "ALL DONE $(date)" >> "$LOG"
