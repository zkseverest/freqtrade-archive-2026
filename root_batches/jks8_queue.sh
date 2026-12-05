#!/bin/bash
# Очередь ТЗ №3: дождаться чужого батча z5 (бриф §3), затем jks8fix → jks8.
B=/root/freqtrade-ai
cd $B
LOG=$B/runs/jks8_queue.log
echo "[$(date -u +%T)] ожидание чужого батча z5" >> $LOG
idle=0
while true; do
  [ -e runs/z5/done.flag ] && { echo "[$(date -u +%T)] z5 done.flag" >> $LOG; break; }
  n=$(docker ps --no-trunc --format '{{.Command}}' | grep -c 'MACrossFreqAI_2h')
  if [ "$n" -eq 0 ]; then idle=$((idle+1)); else idle=0; fi
  [ $idle -ge 6 ] && { echo "[$(date -u +%T)] z5: 3 мин без контейнеров" >> $LOG; break; }
  sleep 30
done
while [ "$(free -g | awk '/Mem:/{print $7}')" -lt 3 ]; do sleep 60; done
echo "[$(date -u +%T)] старт jks8fix" >> $LOG
./jks_batch.sh jks8fix jks8fix
echo "[$(date -u +%T)] старт jks8" >> $LOG
./jks_batch.sh jks8 jks8
echo "[$(date -u +%T)] готово" >> $LOG
