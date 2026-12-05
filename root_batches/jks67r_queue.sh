#!/bin/bash
# Перегон прежних батчей после фикса §9.1 (протухший temp-ключ): jks6, jks7
# → runs/jks6r, jks7r. Стартует после done.flag батча jks8.
B=/root/freqtrade-ai
cd $B
LOG=$B/runs/jks67r_queue.log
echo "[$(date -u +%T)] ожидание jks8" >> $LOG
while [ ! -e runs/jks8/done.flag ]; do sleep 30; done
while [ "$(free -g | awk '/Mem:/{print $7}')" -lt 3 ]; do sleep 60; done
for b in jks6 jks7; do
  echo "[$(date -u +%T)] старт ${b}r" >> $LOG
  ./jks_batch.sh ${b}r $b
done
echo "[$(date -u +%T)] готово" >> $LOG
