#!/bin/bash
# Grid 1h, часть 7 (ВПС2): батч стенда — прогоны по списку «ТФ:тег[:тег файла узлов[:дамп]]» последовательно (идемпотентно: готовый out/<тег>/summary.csv пропускается),
# контроль диска и памяти. Копия на ВПС2 — runs/grid_1h4h_p7/batch.sh (образец — runs/grid_1h4h_p2/batch.sh).
#   setsid nohup bash runs/grid_1h4h_p7/batch.sh e_3 1h:e_3a::e_b2x_s42 > runs/grid_1h4h_p7/e_3.log 2>&1 &
# Окружение: STAND (ge_stand.py), WORKERS (4), YEARS (2022-2026), PAIRS (36), EXTRA, CPUS / MEM / GRID_PLC_K2E → run_stand.sh. STOP — runs/grid_1h4h_p7/STOP. Диск < 5 ГБ — стоп.
set -u
cd /root/freqtrade-ai
B=$1; shift
PY=analytics/runs/grid_range
L=runs/grid_1h4h_p7
echo "=== батч $B старт $(date -u +%FT%TZ) · диск $(df -h /root | awk 'NR==2{print $4}') · MemAvailable $(free -m | awk '/^Mem:/ {print $7}') МБ"
if [ -f $L/STOP ]; then echo "STOP — батч не начат"; exit 0; fi
if [ "$(df -BG /root | awk 'NR==2{gsub("G","",$4); print $4}')" -lt 5 ]; then echo "ДИСК < 5 ГБ — батч не начат"; exit 3; fi
for spec in "$@"; do
  IFS=: read -r tf tag ntag pred <<< "$spec"
  ntag=${ntag:-$tag}
  PD=""; [ -n "${pred:-}" ] && PD="--pred-dir $PY/pred_h/$pred"
  if [ -f $PY/out/$tag/summary.csv ]; then echo "  $tag есть"; continue; fi
  if [ -f $L/STOP ]; then echo "  STOP — остановка перед $tag"; break; fi
  while [ "$(free -m | awk '/^Mem:/ {print $7}')" -lt 2500 ]; do sleep 30; done
  s=$(date +%s)
  STAND=${STAND:-ge_stand.py} bash $L/run_stand.sh --tf $tf --tag $tag --years ${YEARS:-2022-2026} --workers ${WORKERS:-4} ${PAIRS:+--pairs $PAIRS} \
    --nodes $PY/nodes_$ntag.json $PD ${EXTRA:-} > $L/$tag.log 2>&1
  echo "  $tag ($tf, узлы nodes_$ntag): $(( $(date +%s) - s )) с $(grep -q 'готово' $L/$tag.log && echo OK || echo ОШИБКА)"
  grep -q 'готово' $L/$tag.log || grep -E "Error|Traceback|error" $L/$tag.log | tail -5
done
echo "=== батч $B конец $(date -u +%FT%TZ) · диск $(df -h /root | awk 'NR==2{print $4}')"
