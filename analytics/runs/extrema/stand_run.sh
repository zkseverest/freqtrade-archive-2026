#!/usr/bin/env bash
# Extrema_Swing цикл 2 — запуск стенда на ВПС2 с ожиданием памяти (бриф Extrema_Swing_v2_2026-10.md §7).
# Ждёт MemAvailable ≥ 3000 МБ и отсутствия своего контейнера extrema_*, затем запускает
# `extrema_stand.py <args>` в контейнере (--memory 2000m --cpus 2); лог runs/extrema/stand/<tag>.log,
# флаги runs/extrema/stand/<tag>.done (код 0) / <tag>.fail (иначе) / <tag>.nomem (не дождался за MAX_WAIT_S).
#
# Использование (на ВПС2, из /root/freqtrade-ai):
#   nohup bash analytics/runs/extrema/stand_run.sh <tag> <команда стенда и аргументы> > /dev/null 2>&1 &
set -uo pipefail
TAG="$1"; shift
cd /root/freqtrade-ai
D=runs/extrema/stand
mkdir -p "$D" && chmod 777 "$D"
rm -f "$D/$TAG.done" "$D/$TAG.fail" "$D/$TAG.nomem"
MAX_WAIT_S="${MAX_WAIT_S:-5400}"
waited=0
while true; do
    mem=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)
    # extrema_dl — лёгкая докачка данных монитором (23.10), не счётный контейнер
    busy=$(docker ps --format '{{.Names}}' | grep '^extrema_' | grep -vc '^extrema_dl$' || true)
    if [[ "$mem" -ge 3000 && "$busy" -eq 0 ]]; then
        break
    fi
    if [[ "$waited" -ge "$MAX_WAIT_S" ]]; then
        echo "$(date -u '+%F %T') не дождался памяти: MemAvailable ${mem} МБ, своих контейнеров ${busy}" >> "$D/$TAG.log"
        echo "nomem" > "$D/$TAG.nomem"
        exit 2
    fi
    sleep 15; waited=$((waited + 15))
done
echo "$(date -u '+%F %T') старт (MemAvailable ${mem} МБ, ждал ${waited} с): $*" >> "$D/$TAG.log"
SCRIPT="${SCRIPT:-analytics/runs/extrema/extrema_stand.py}"     # другой скрипт ветки (сверки x0) — через SCRIPT=
docker run --rm --name "extrema_${TAG}" --network none --memory 2000m --cpus 2 --entrypoint python3 \
    -v /root/freqtrade-ai:/w -w /w freqtradeorg/freqtrade:stable_freqai \
    "$SCRIPT" "$@" >> "$D/$TAG.log" 2>&1
rc=$?
echo "$(date -u '+%F %T') конец, код $rc" >> "$D/$TAG.log"
if [[ $rc -eq 0 ]]; then echo ok > "$D/$TAG.done"; else echo "$rc" > "$D/$TAG.fail"; fi
