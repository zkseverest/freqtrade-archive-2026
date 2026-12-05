#!/bin/bash
# Сверка live↔bt 23.10.2026 (агент 07): bot47–49 (MACross 2h pf2) — окно live 16.10 → 23.10 04:00 UTC.
# Код, конфиги, EmV-файлы — копии с ВПС3 (in/botNN); данные — свой каталог audit1023/data (докачаны до 23.10 02:00).
# bot47 — обычный бэктест движка; bot48/49 — предсказания live (pkl + pair_candles API) вместо обучения FreqAI.
# Наследники MACrossAudit1023.py: запрет входов до запуска live, до рестарта 21.10 — прежний лимит и без OP.
set -u
B=/root/freqtrade-ai; A=$B/audit1023; IMG=freqtrade-ai-freqtrade-freqai:latest
TR=1792108800-1792728000   # 2026-10-16 00:00 → 2026-10-23 04:00 UTC
cd $A || exit 1
declare -A START=([47]="2026-10-16 11:47:37+00:00" [48]="2026-10-16 12:46:10+00:00" [49]="2026-10-16 12:46:08+00:00")
declare -A SW=([47]="2026-10-21 06:32:30+00:00" [48]="2026-10-21 06:50:30+00:00" [49]="2026-10-21 07:00:57+00:00")
declare -A OLD=([47]=8 [48]=6 [49]=5)
declare -A STRAT=([47]=MACrossBaseline_2h_a1023 [48]=MACrossFreqAI_2h_a1023 [49]=MACrossFreqAI_2h_a1023)
mkcfg() {  # $1 бот, $2 метка, $3 live_bars (0 = порог как в движке)
  python3 - "$1" "$2" "${START[$1]}" "${SW[$1]}" "${OLD[$1]}" "$3" <<'PY'
import json, sys
n, tag, st, sw, old, lb = sys.argv[1:7]
c = json.load(open(f"in/bot{n}/user_data/config.json"))
for k in ["api_server", "telegram", "db_url", "initial_state"]:
    c.pop(k, None)
c["bot_name"] = f"a1023_bot{n}_{tag}"
c["startup_candle_count"] = 2490
a = {"live_start": st, "switch": sw, "old_limit": int(old), "new_pairs": ["OP/USDT:USDT"]}
if "freqai" in c:
    c["freqai"]["enabled"] = False
    a.update({"pred_dir": "/preds", "bot": f"bot{n}", "live_bars": int(lb)})
c["audit1023"] = a
json.dump(c, open(f"bot{n}/cfg_{tag}.json", "w"), ensure_ascii=False, indent=1)
PY
}
run() {  # $1 бот, $2 метка, $3 live_bars
  local n=$1 tag=$2 d=$A/bot$1 rc
  mkdir -p $d/strategies_$tag; cp -rp in/bot$n/user_data/strategies/. $d/strategies_$tag/; cp -p MACrossAudit1023.py $d/strategies_$tag/; [ "${FIX:-0}" = 1 ] && cp -p ../strategies_macross2h_pf2fix/{MACrossBaseline_2h,MACrossFreqAI_2h,regime_dcbb,exit_cross}.py $d/strategies_$tag/
  mkcfg $n $tag $3
  rm -rf $d/res_$tag; mkdir -p $d/res_$tag; chmod 777 $d/res_$tag; chown -R 1000:1000 $d
  echo "[$(date -u +%T)] bot$n $tag start" >> $A/run.log
  timeout 3600 docker run --rm --name a1023_bot${n}_$tag --dns 1.1.1.1 --cpus=2 --memory=2500m --memory-swap=2500m \
    -v $A/data:/freqtrade/user_data/data -v $A/in/api:/preds:ro \
    -v $A/in/bot$n/user_data/configs:/freqtrade/user_data/configs:ro \
    -v $d/strategies_$tag:/freqtrade/user_data/strategies -v $d/cfg_$tag.json:/freqtrade/user_data/cfg_bt.json:ro \
    -v $d/res_$tag:/freqtrade/user_data/backtest_results \
    $IMG backtesting --config /freqtrade/user_data/cfg_bt.json --strategy ${STRAT[$n]} \
      --timerange $TR --export trades --cache none --timeframe-detail 1h > $d/bt_$tag.log 2>&1
  rc=$?
  echo "[$(date -u +%T)] bot$n $tag exit=$rc $(grep -E 'Total/Daily Avg Trades|Absolute profit' $d/bt_$tag.log | head -2 | tr -s ' ' | tr '\n' ' ') zip=$(ls $d/res_$tag/*.zip 2>/dev/null | wc -l)" >> $A/run.log
}
echo "=== run start $(date -u +%F_%T) $*" >> $A/run.log
case "${1:-all}" in
  47) run 47 main 0 ;;
  fix) FIX=1; run 47 fix 0; run 48 fix 2500; run 49 fix 2500 ;;
  ml) ( run 48 main 2500 ) & ( run 49 main 2500 ) & wait ;;
  mlfull) ( run 48 thrfull 0 ) & ( run 49 thrfull 0 ) & wait ;;
esac
echo "DONE $*" >> $A/run.log
