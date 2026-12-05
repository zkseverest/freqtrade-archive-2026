#!/usr/bin/env bash
# Ускорение 14.10: B_s46 сразу параллельно; B_s44 — после окончания B_s42 (очередь B остановлена, текущий B_s42 доигрывает)
set -uo pipefail
cd /root/freqtrade-ai
U=/freqtrade/user_data
TR=20230111-20261005
one() {
  name=$1
  echo "=== $name start $(date -u +%H:%M:%S)"
  rm -rf models/eth27h_$name
  docker compose run --rm -T freqtrade-freqai backtesting --config $U/configs/eth27h_1014/$name.json \
    --strategy MACrossFreqAI_4h --strategy-path $U/strategies_macross/eth27h_1014 \
    --freqaimodel XGBoostMultiMACross --freqaimodel-path $U/freqai_models_macross/eth27h_1014 \
    --timerange $TR --export trades --export-filename $U/backtest_results/eth27h_1014/$name.json \
    > logs/eth27h_$name.log 2>&1
  echo "=== $name exit=$? $(date -u +%H:%M:%S)"
  rm -rf models/eth27h_$name
}
one B_s46 > logs/eth27h_laneB46.log 2>&1 &
( while grep -q "B_s42 start" logs/eth27h_laneB.log && ! grep -q "B_s42 exit" logs/eth27h_laneB.log; do
    # очередь B убита — её echo «exit» не появится; ждём исчезновения контейнера B_s42
    pgrep -f "eth27h_1014/B_s42.json" > /dev/null || break; sleep 20; done
  one B_s44 ) > logs/eth27h_laneB44.log 2>&1 &
wait
echo "B2 DONE $(date -u +%H:%M:%S)" >> logs/eth27h_laneB44.log
