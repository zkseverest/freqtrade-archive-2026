#!/bin/bash
# Матрица 3 метки × 2 фичсета: 6 ретрейнов, 3-параллельно. Свежие модели на ячейку.
cd /root/freqtrade-ai || exit 1
MOUNT="-v /root/freqtrade-ai/freqai_models/CascadeMetaXGB.py:/freqtrade/freqtrade/freqai/prediction_models/CascadeMetaXGB.py:ro"
> logs/abl_all.log
run_one() {
  local cfg=$1 id=$2
  rm -rf "models/$id"
  docker compose run --rm -T $MOUNT freqtrade-freqai backtesting \
    --config "user_data/configs/mc/abl/$cfg" --strategy PPRFreqAI_MC_traj --freqaimodel CascadeMetaXGB \
    --timerange 20250101-20260101 > "logs/abl_$id.log" 2>&1
  echo "DONE_$id exit=$?" >> logs/abl_all.log
}
pairs="config_bin_all.json:mc_s4_bin_all config_bin_cur.json:mc_s4_bin_cur config_rm_all.json:mc_s4_rm_all config_rm_cur.json:mc_s4_rm_cur config_mfe_all.json:mc_s4_mfe_all config_mfe_cur.json:mc_s4_mfe_cur"
N=0
for p in $pairs; do
  cfg=${p%%:*}; id=${p##*:}
  run_one "$cfg" "$id" &
  N=$((N+1)); [ $((N % 3)) -eq 0 ] && wait
done
wait
echo "ALL_DONE" >> logs/abl_all.log
