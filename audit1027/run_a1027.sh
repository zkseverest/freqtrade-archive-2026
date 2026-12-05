#!/bin/bash
# Сверка live↔bt 27.10.2026 (агент 07): bot47 (MACross 2h pf2, П1 без ML) — окно live 16.10 11:47 → 27.10 08:00 UTC.
# Код и конфиг — копия с ВПС3 на 27.10 (движок с исправлением П1 / П2 от 23.10: Baseline 536eb74a, regime_dcbb 7c22a7c6, exit_cross 5a29bd2c);
# данные — копия audit1023/data, докачана до свечи 27.10 06:00. Наследник MACrossAudit1023.py (тот же, что 23.10): входы до запуска live
# запрещены, до рестарта 21.10 06:32 — прежний лимит 8 и без OP.
set -u
B=/root/freqtrade-ai; A=$B/audit1027; IMG=freqtrade-ai-freqtrade-freqai:latest
TR=1792108800-1793088000   # 2026-10-16 00:00 → 2026-10-27 08:00 UTC
cd $A || exit 1
n=47; tag=main; d=$A/bot$n
python3 - <<'PY'
import json
c = json.load(open("in/bot47/user_data/config.json"))
for k in ["api_server", "telegram", "db_url", "initial_state"]:
    c.pop(k, None)
c["bot_name"] = "a1027_bot47_main"
c["startup_candle_count"] = 2490
c["audit1023"] = {"live_start": "2026-10-16 11:47:37+00:00", "switch": "2026-10-21 06:32:30+00:00", "old_limit": 8, "new_pairs": ["OP/USDT:USDT"]}
json.dump(c, open("bot47/cfg_main.json", "w"), ensure_ascii=False, indent=1)
PY
mkdir -p $d/strategies; cp -rp in/bot$n/user_data/strategies/. $d/strategies/; cp -p MACrossAudit1023.py $d/strategies/
rm -rf $d/res_$tag; mkdir -p $d/res_$tag; chmod 777 $d/res_$tag; chown -R 1000:1000 $d
echo "[$(date -u +%T)] bot$n $tag start" >> $A/run.log
timeout 3600 docker run --rm --name a1027_bot${n}_$tag --dns 1.1.1.1 --cpus=2 --memory=2500m --memory-swap=2500m \
  -v $A/data:/freqtrade/user_data/data \
  -v $A/in/bot$n/user_data/configs:/freqtrade/user_data/configs:ro \
  -v $d/strategies:/freqtrade/user_data/strategies -v $d/cfg_$tag.json:/freqtrade/user_data/cfg_bt.json:ro \
  -v $d/res_$tag:/freqtrade/user_data/backtest_results \
  $IMG backtesting --config /freqtrade/user_data/cfg_bt.json --strategy MACrossBaseline_2h_a1023 \
    --timerange $TR --export trades --cache none --timeframe-detail 1h > $d/bt_$tag.log 2>&1
rc=$?
echo "[$(date -u +%T)] bot$n $tag exit=$rc $(grep -E 'Total/Daily Avg Trades|Absolute profit' $d/bt_$tag.log | head -2 | tr -s ' ' | tr '\n' ' ') zip=$(ls $d/res_$tag/*.zip 2>/dev/null | wc -l)" >> $A/run.log
echo "DONE" >> $A/run.log
