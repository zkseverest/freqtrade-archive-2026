#!/bin/bash
# Починка серии jks9: после завершения основной очереди перегнать прогоны без zip
# (блок C: 8 сбоев 15.09 — контейнеры убиты при старте цикла бэктеста, параллельно шёл чужой
# ML-батч MACrossFreqAI_2h). jks9_batch.sh пропускает уже посчитанные zip → перегоняются
# только недостающие. WORKERS=2 для запаса по памяти. Ждёт чужие батчи по правилу брифа §3.
set -u
B=/root/freqtrade-ai
cd $B
LOG=$B/runs/jks9_repair.log
echo "[$(date -u +%F' '%T)] ожидание конца основной очереди jks9" >> $LOG
while pgrep -f jks9_queue.sh >/dev/null; do sleep 120; done
wait_foreign () {
  while true; do
    busy=$(find runs -maxdepth 1 -mindepth 1 -type d -mmin -30 ! -name 'jks9*' ! -exec test -e '{}/done.flag' \; -print | head -1)
    n=$(docker ps --no-trunc --format '{{.Command}}' | grep -c 'backtesting')
    if [ -z "$busy" ] && [ "$n" -eq 0 ]; then break; fi
    sleep 60
  done
  while [ "$(free -g | awk '/Mem:/{print $7}')" -lt 3 ]; do sleep 60; done
}
for pass in 1 2; do
  for bl in A B C D; do
    miss=0
    for y in 2022 2023 2025; do
      for c in configs/jks9/$bl/*.json; do
        [ -s runs/jks9/$bl/$(basename $c .json)_$y.zip ] || miss=$((miss+1))
      done
    done
    [ "$miss" -eq 0 ] && continue
    wait_foreign
    echo "[$(date -u +%F' '%T)] проход $pass, блок $bl: недостающих $miss → перегон (WORKERS=2)" >> $LOG
    rm -f runs/jks9/$bl/done.flag
    WORKERS=2 ./jks9_batch.sh $bl 2022 2023 2025
  done
done
echo "[$(date -u +%F' '%T)] починка завершена; без zip осталось: $(for bl in A B C D; do for y in 2022 2023 2025; do for c in configs/jks9/$bl/*.json; do [ -s runs/jks9/$bl/$(basename $c .json)_$y.zip ] || echo x; done; done; done | wc -l)" >> $LOG
