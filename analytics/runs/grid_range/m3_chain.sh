#!/bin/bash
# Grid-Range m3 (бриф §10.0): очередь ВПС3 — строго один контейнер за раз. Задания — файлы runs/m3_q/<NN>_<имя>.sh (по возрастанию имени; новые задания
# кладутся в каталог, сам скрипт не правится); выполненное → <имя>.sh.done, лог — <имя>.log. Перед заданием: нет чужого исследовательского контейнера
# (например, пробы trade-b6) и MemAvailable ≥ 1500 МБ. Остановка — файл runs/m3_chain.stop.
#   nohup bash runs/m3_chain.sh > runs/m3_chain.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
export R
Q=runs/m3_q
mkdir -p $Q
busy() { docker ps --format '{{.Image}} {{.Names}}' | grep -v ' dry-' | grep -q 'freqtrade'; }
memwait() { until [ "$(free -m | awk '/^Mem:/ {print $7}')" -ge ${MINMEM:-1500} ]; do sleep 20; done; }
date -u
while true; do
  [ -f runs/m3_chain.stop ] && { echo "STOP $(date -u +%T)"; break; }
  while busy; do sleep 20; done
  J=$(ls $Q/*.sh 2>/dev/null | sort | head -1)
  if [ -z "$J" ]; then sleep 30; continue; fi
  memwait
  echo "=== $(basename $J) $(date -u +%T) · MemAvailable $(free -m | awk '/^Mem:/ {print $7}') МБ"
  bash $J > ${J%.sh}.log 2>&1
  RC=$?
  echo "rc $RC $(date -u +%T)" >> ${J%.sh}.log
  echo "    rc $RC $(date -u +%T)"
  mv $J $J.done
done
