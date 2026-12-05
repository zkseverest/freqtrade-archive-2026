#!/bin/bash
# Запуск батча P-2 (ансамбли двух голов) на VPS-2 вне tmux — см. Ч2 §3.2 п.11.
cd /root/freqtrade-ai || exit 1
rm -rf runs/p2ens
export MODEL=XGBoostMultiMACross
setsid nohup bash orchestrator2.sh p2ens run_queue_p2.tsv > /tmp/p2tail.log 2>&1 < /dev/null &
sleep 20
head -2 runs/p2ens/_progress.log
echo "контейнеров: $(docker ps -q | wc -l)"
