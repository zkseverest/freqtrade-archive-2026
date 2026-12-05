#!/bin/bash
# ВПС2: остановить очереди Grid-Range (по PID) и контейнеры бэктестов (не трогая compose-контейнер freqtrade-freqai и прочие сервисы)
cd /root/freqtrade-ai/research/grid_range
for pat in "bash runs/queue_v5_vps2.sh" "xargs -P" "bash runs/node_vps2.sh" "bash runs/run_bt.sh"; do
  for pid in $(ps -eo pid,args | grep -F "$pat" | grep -v grep | grep -v stop_vps2 | awk '{print $1}'); do kill $pid 2>/dev/null && echo "kill $pid $pat"; done
done
C=$(docker ps --filter ancestor=freqtrade-ai-freqtrade-freqai:latest --format '{{.Names}}' | grep -v '^freqtrade-freqai$')
[ -n "$C" ] && docker kill $C
sleep 2
echo "##### ОСТАНОВЛЕНО по указанию пользователя $(date -u +%FT%TZ): расчёты только на ВПС3" >> runs/queue_v5_vps2.log
echo "контейнеры бэктестов: $(docker ps --filter ancestor=freqtrade-ai-freqtrade-freqai:latest --format '{{.Names}}' | grep -v '^freqtrade-freqai$' | wc -l)"
ls backtest_results/grid/ | tr '\n' ' '; echo
