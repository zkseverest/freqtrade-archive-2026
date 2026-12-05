#!/bin/bash
# forward_sharpe OOS per-group: train(2025)→test 2026, 20 групп.
cd /root/freqtrade-ai
RES=eth_fs_oos.txt
echo "=== fs OOS26 (train2025→test2026) START $(date -u +%H:%M) ===" > $RES
for cfg in configs/eth_ablation/eth_A_fs_oos26_*.json; do
  name=$(basename "$cfg" .json); grp=${name#eth_A_fs_oos26_}
  docker compose run --rm freqtrade-freqai backtesting \
    --config "/freqtrade/user_data/$cfg" \
    --freqaimodel XGBoostRegressorMultiTarget --timerange 20260101-20260623 \
    > "logs/eth_ablation/${name}.log" 2>&1
  printf "%-18s done\n" "$grp" >> $RES
done
echo "=== FS_OOS DONE $(date -u +%H:%M) ===" >> $RES
