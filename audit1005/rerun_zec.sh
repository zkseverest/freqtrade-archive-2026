#!/bin/bash
# Сверка 05.10: повтор ZEC 2h (bot36–40) с запретом входов до запуска live (наследник MACrossFreqAI_2h_a1005).
# Кэш предсказаний models/a1005_botNN не удаляется → walk-forward тот же, что в первом прогоне.
set -u
B=/root/freqtrade-ai; A=$B/audit1005; IMG=freqtrade-ai-freqtrade-freqai:latest
cd $A || exit 1
declare -A TF=([36]="2026-09-24 07:36" [37]="2026-09-24 07:50" [38]="2026-09-24 07:53" [39]="2026-09-24 07:56" [40]="2026-09-24 08:57")
run() {
  local n=$1 d=$A/bot$1
  cp $A/MACrossFreqAI_2h_a1005.py $d/strategies/
  python3 - "$d" "${TF[$n]}" <<'PY'
import json, sys
d, tf = sys.argv[1], sys.argv[2]
c = json.load(open(f"{d}/cfg_bt.json")); c["a1005_trade_from"] = tf; c["freqai"]["identifier"] = c["freqai"]["identifier"].replace("a1005_", "a1005z_")
json.dump(c, open(f"{d}/cfg_bt2.json", "w"), ensure_ascii=False, indent=1)
PY
  rm -rf $d/results2; mkdir -p $d/results2; chmod 777 $d/results2
  timeout 3600 docker run --rm --dns 1.1.1.1 --cpus=2 --memory=2g --memory-swap=2g \
    -v $B/data:/freqtrade/user_data/data -v $B/models:/freqtrade/user_data/models \
    -v $d/strategies:/freqtrade/user_data/strategies -v $d/cfg_bt2.json:/freqtrade/user_data/cfg_bt.json:ro \
    -v $d/results2:/freqtrade/user_data/backtest_results -v $d/freqaimodels:/freqtrade/user_data/freqaimodels \
    $IMG backtesting --config /freqtrade/user_data/cfg_bt.json --strategy MACrossFreqAI_2h_a1005 \
      --freqaimodel-path /freqtrade/user_data/freqaimodels --freqaimodel XGBoostMultiMACross \
      --timerange 20251106-20261005 --export trades --cache none --timeframe-detail 1h > $d/bt2.log 2>&1
  echo "bot$n exit=$? trained=$(grep -c 'Starting training' $d/bt2.log) $(grep -E 'Total/Daily Avg Trades|Absolute profit' $d/bt2.log | head -2 | tr -s ' ' | tr '\n' ' ') zip=$(ls $d/results2/*.zip 2>/dev/null | wc -l)" >> $A/rerun_zec.log
}
( run 36; run 37; run 38 ) &
( run 39; run 40 ) &
wait; echo DONE >> $A/rerun_zec.log
