#!/bin/bash
# Очередь серии jks9 (НЕ ЗАПУСКАТЬ без решения пользователя).
# Порядок: блоки A → B → C → D, годы по умолчанию 2022 2023 2025 (переопределяются аргументом:
#   ./jks9_queue.sh "2022 2023 2025 2024"). Перед каждым блоком — проверка чужих активных батчей
# (бриф §3) и памяти ≥ 3 ГБ. Предусловие: докачка данных (jks9_download.sh) и QC пройдены.
set -u
YEARS=${1:-"2022 2023 2025"}
BLOCKS=${2:-"A B C D"}
B=/root/freqtrade-ai
cd $B
LOG=$B/runs/jks9_queue.log
wait_foreign () {
  while true; do
    busy=$(find runs -maxdepth 1 -mindepth 1 -type d -mmin -30 ! -name 'jks9*' ! -exec test -e '{}/done.flag' \; -print | head -1)
    n=$(docker ps --no-trunc --format '{{.Command}}' | grep -c 'backtesting' )
    if [ -z "$busy" ] && [ "$n" -eq 0 ]; then break; fi
    sleep 60
  done
  while [ "$(free -g | awk '/Mem:/{print $7}')" -lt 3 ]; do sleep 60; done
}
for BL in $BLOCKS; do
  wait_foreign
  echo "[$(date -u +%F' '%T)] старт блока $BL, годы: $YEARS" >> $LOG
  ./jks9_batch.sh $BL $YEARS
  echo "[$(date -u +%F' '%T)] блок $BL завершён" >> $LOG
done
echo "[$(date -u +%F' '%T)] серия jks9 завершена" >> $LOG
