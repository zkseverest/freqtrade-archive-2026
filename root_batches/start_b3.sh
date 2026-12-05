#!/bin/bash
# Батч №3 Части 2 (P-11a/b + P-7 + P-8), журнал §4.10.
# setsid вместо tmux — по регламенту §3.2 п.11 (12.08 tmux-сессии погибли посреди батча).
cd /root/freqtrade-ai || exit 1
rm -rf runs/b3
setsid nohup bash orchestrator2.sh b3 run_queue_b3.tsv > /tmp/b3tail.log 2>&1 < /dev/null &
sleep 20
head -2 runs/b3/_progress.log
echo "контейнеров: $(docker ps -q | wc -l)"
