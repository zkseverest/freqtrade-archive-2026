#!/usr/bin/env bash
# Регрессия портфельного 4h-бота (14.10.2026): ref25/ref28/ref29 — одиночные боты на своих движках; pf — портфель.
set -uo pipefail
cd /root/freqtrade-ai
U=/freqtrade/user_data
TR=20250101-20261005
one() {
  r=$1; strat=MACrossFreqAI_4h; model=XGBoostMultiMACross
  [ "$r" = pf ] && { strat=MACrossFreqAI_4h_pf; model=XGBoostMultiMACross_pf; }
  echo "=== $r start $(date -u +%H:%M:%S)"
  rm -rf models/pf4h_$r
  docker compose run --rm -T freqtrade-freqai backtesting --config $U/configs/pf4h_1014/bt_$r.json \
    --strategy $strat --strategy-path $U/strategies_macross/pf4h_1014/$r \
    --freqaimodel $model --freqaimodel-path $U/freqai_models_macross/pf4h_1014/$r \
    --timerange $TR --export trades > logs/pf4h_$r.log 2>&1
  echo "=== $r exit=$? $(date -u +%H:%M:%S)"
  rm -rf models/pf4h_$r
}
one pf > logs/pf4h_lane_pf.log 2>&1 &
one ref25 > logs/pf4h_lane_ref25.log 2>&1 &
( one ref28; one ref29 ) > logs/pf4h_lane_ref2829.log 2>&1 &
wait
echo "ALL DONE $(date -u +%H:%M:%S)" >> logs/pf4h_lane_pf.log
