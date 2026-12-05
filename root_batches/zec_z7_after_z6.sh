#!/bin/bash
# Трек ZEC 11.09.2026: батч z7 (барьерные наборы slB14/tpB15) стартует после done.flag батча z6.
cd /root/freqtrade-ai
while [ ! -f runs/z6/done.flag ]; do sleep 60; done
while pgrep -f "bash orchestrator_m2h.sh" > /dev/null; do sleep 30; done
echo "[$(date -u +%F\ %T)] z6 завершён — старт z7" >> runs/zec_z7_after_z6.log
DETAIL=1h WORKERS=5 YEARS="2022 2023 2024 2025 2026" bash orchestrator_m2h.sh z7 run_queue_z7.tsv >> runs/z7_nohup.log 2>&1
echo "[$(date -u +%F\ %T)] z7 завершён: $(tail -1 runs/z7/_progress.log)" >> runs/zec_z7_after_z6.log
