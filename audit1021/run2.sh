#!/bin/bash
# Сверка 21.10.2026 (агенты 07+02): бэктест ZEC 2h bot36–40 за 06.11.2025 → 21.10.2026 06:00 UTC (последняя закрытая 2h-свеча 04:00).
# Тот же способ, что audit1005/rerun_zec.sh: наследник MACrossFreqAI_2h_a1005 (запрет входов до запуска live),
# --timeframe-detail 1h, старт на четверг (день live-retrain), backtest_period_days 7 = live_retrain_hours/24.
# Свой каталог данных и моделей (audit1021/data, audit1021/models); кэш a1005z удалён → полный walk-forward, identifier a1021_botNN.
# Контроль «без ML-гейта» (macross.gate = none) — после основного прогона, тот же identifier → предсказания из кэша.
set -u
B=/root/freqtrade-ai; A=$B/audit1021; IMG=freqtrade-ai-freqtrade-freqai:latest
END=1792562400   # 2026-10-21 06:00 UTC (исправлено: было 2025)
cd $A || exit 1
declare -A TF=([36]="2026-09-24 07:36" [37]="2026-09-24 07:50" [38]="2026-09-24 07:53" [39]="2026-09-24 07:56" [40]="2026-09-24 08:57")
mkcfg() {  # $1 бот, $2 метка прогона, $3 gate (пусто = как в live)
  python3 - "$A/bot$1" "$1" "${TF[$1]}" "$2" "$3" <<'PY'
import json, sys
d, n, tf, tag, gate = sys.argv[1:6]
c = json.load(open(f"{d}/config_live.json"))
for k in ["api_server", "telegram", "db_url", "initial_state"]:
    c.pop(k, None)
c["bot_name"] = f"a1021_bot{n}_{tag}"
c["freqai"]["identifier"] = f"a1021_bot{n}"
assert int(c["freqai"]["live_retrain_hours"]) == 168
c["freqai"]["backtest_period_days"] = 7
c["freqai"]["save_backtest_models"] = False
c["a1005_trade_from"] = tf
if gate:
    c["macross"]["gate"] = gate
json.dump(c, open(f"{d}/cfg_{tag}.json", "w"), ensure_ascii=False, indent=1)
PY
}
run() {  # $1 бот, $2 метка, $3 gate
  local n=$1 tag=$2 d=$A/bot$1 rc
  mkcfg $n $tag "$3"
  rm -rf $d/res_$tag; mkdir -p $d/res_$tag; chmod 777 $d/res_$tag
  echo "[$(date -u +%T)] bot$n $tag start" >> $A/run.log
  timeout 3600 docker run --rm --name a1021_bot${n}_$tag --dns 1.1.1.1 --cpus=2 --memory=2g --memory-swap=2g \
    -v $A/data:/freqtrade/user_data/data -v $A/models:/freqtrade/user_data/models \
    -v $d/strategies:/freqtrade/user_data/strategies -v $d/cfg_$tag.json:/freqtrade/user_data/cfg_bt.json:ro \
    -v $d/res_$tag:/freqtrade/user_data/backtest_results -v $d/freqaimodels:/freqtrade/user_data/freqaimodels \
    $IMG backtesting --config /freqtrade/user_data/cfg_bt.json --strategy MACrossFreqAI_2h_a1005 \
      --freqaimodel-path /freqtrade/user_data/freqaimodels --freqaimodel XGBoostMultiMACross \
      --timerange 20251106-$END --export trades --cache none --timeframe-detail 1h > $d/bt_$tag.log 2>&1
  rc=$?
  echo "[$(date -u +%T)] bot$n $tag exit=$rc trained=$(grep -c 'Starting training' $d/bt_$tag.log) $(grep -E 'Total/Daily Avg Trades|Absolute profit' $d/bt_$tag.log | head -2 | tr -s ' ' | tr '\n' ' ') zip=$(ls $d/res_$tag/*.zip 2>/dev/null | wc -l)" >> $A/run.log
}
echo "=== run start $(date -u +%F_%T)" >> $A/run.log
( run 36 main ""; run 37 main ""; run 36 nogate none; run 37 nogate none ) &
( run 38 main ""; run 39 main ""; run 40 main "" ) &
wait
echo DONE >> $A/run.log
touch $A/run.done
