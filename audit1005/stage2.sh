#!/bin/bash
# Сверка 05.10.2026, этап 2 (ВПС2): (а) регрессия П1 — исправленный движок в бэктесте бит-в-бит с аудитом;
# (б) исследование П8/П9 на 2022-01 → 2026-10: V0 детализация 1h (как исследования), V1 детализация 5m (тейк/интра «по цене» почти по касанию),
#     V2 = V1 + стоп от средней цены после доливки (только боты с интра); LW — окно live на 5m для ботов на правилах.
set -u
B=/root/freqtrade-ai; A=$B/audit1005; IMG=freqtrade-ai-freqtrade-freqai:latest
cd $A || exit 1
log() { echo "[$(date -u '+%d.%m %H:%M:%S')] $*" >> $A/stage2.log; }
declare -A VER=([25]=v25 [26]=v26 [27]=v27 [28]=v27 [29]=v29 [30]=v30 [31]=v30 [32]=v32 [33]=v33 [34]=v34 [35]=v34 [36]=v36 [37]=v36 [38]=v36 [39]=v36 [40]=v36)
eng() { case $1 in 25|27|28|29|30|31|32) echo MACrossFreqAI_4h;; 36|37|38|39|40) echo MACrossFreqAI_2h;; 26|33) echo MACrossBaseline_4h;; 34|35) echo MACrossBaseline_2h;; esac; }
for n in "${!VER[@]}"; do
  e=$(eng $n); v=${VER[$n]}
  rm -rf bot$n/strategies_p1 bot$n/strategies_r
  cp -r bot$n/strategies bot$n/strategies_p1; cp -r bot$n/strategies bot$n/strategies_r
  rm -f bot$n/strategies_p1/MACrossFreqAI_2h_a1005.py bot$n/strategies_r/MACrossFreqAI_2h_a1005.py
  cp p1/$v/$e.py bot$n/strategies_p1/; cp research/$v/$e.py bot$n/strategies_r/
done
python3 - <<'PY'
import json
ML = {25, 27, 28, 29, 30, 31, 32, 36, 37, 38, 39, 40}
for n in range(25, 41):
    c = json.load(open(f"bot{n}/cfg_bt.json")); c.pop("a1005_trade_from", None)
    if n in ML:
        r = json.loads(json.dumps(c)); r["freqai"]["identifier"] = f"p1005_bot{n}"
        json.dump(r, open(f"bot{n}/cfg_reg.json", "w"), ensure_ascii=False, indent=1)
    else:
        json.dump(c, open(f"bot{n}/cfg_reg.json", "w"), ensure_ascii=False, indent=1)
    for k, flag in [("r0", False), ("r2", True)]:
        r = json.loads(json.dumps(c)); r["timerange"] = "20220101-20261001"; r["r1005_stop_ref_open"] = flag
        if n in ML:
            r["freqai"]["identifier"] = f"r1005_bot{n}"
        json.dump(r, open(f"bot{n}/cfg_{k}.json", "w"), ensure_ascii=False, indent=1)
        l = json.loads(json.dumps(c)); l["r1005_stop_ref_open"] = flag
        json.dump(l, open(f"bot{n}/cfg_lw{k[1]}.json", "w"), ensure_ascii=False, indent=1)
print("configs OK")
PY
bt() {  # n tag stratdir cfg detail [timerange из конфига]
  local n=$1 tag=$2 sd=$3 cfg=$4 det=$5 d=$A/bot$1 extra=() fa=() mem=2g strat; strat=$(eng $n)
  case $n in
    25|27|28|29|30|31|32) extra=(-v $d/freqaimodels/XGBoostMultiMACross.py:/freqtrade/freqtrade/freqai/prediction_models/XGBoostMultiMACross.py:ro); fa=(--freqaimodel XGBoostMultiMACross);;
    36|37|38|39|40) extra=(-v $d/freqaimodels:/freqtrade/user_data/freqaimodels); fa=(--freqaimodel-path /freqtrade/user_data/freqaimodels --freqaimodel XGBoostMultiMACross);;
    33|34|35) mem=2500m;;
  esac
  [ -d $d/configs ] && extra+=(-v $d/configs:/freqtrade/user_data/configs:ro)
  local tr; tr=$(python3 -c "import json;print(json.load(open('$d/$cfg'))['timerange'])")
  local out=$d/res_$tag; rm -rf $out; mkdir -p $out; chmod 777 $out
  log "bot$n $tag start det=$det tr=$tr"
  timeout 10800 docker run --rm --dns 1.1.1.1 --cpus=2 --memory=$mem --memory-swap=$mem \
    -v $B/data:/freqtrade/user_data/data -v $B/models:/freqtrade/user_data/models \
    -v $d/$sd:/freqtrade/user_data/strategies -v $d/$cfg:/freqtrade/user_data/cfg.json:ro \
    -v $out:/freqtrade/user_data/backtest_results "${extra[@]}" \
    $IMG backtesting --config /freqtrade/user_data/cfg.json --strategy $strat "${fa[@]}" \
      --timerange $tr --export trades --cache none --timeframe-detail $det > $out/bt.log 2>&1
  log "bot$n $tag exit=$? $(grep -E 'Total/Daily Avg Trades|Absolute profit' $out/bt.log | head -2 | tr -s ' ' | tr '\n' ' ') zip=$(ls $out/*.zip 2>/dev/null | wc -l)"
}
log "=== stage2 start"
# 5m-свечи для V1/V2/LW (параллельно с регрессией)
( docker run --rm --dns 1.1.1.1 -v $B/data:/freqtrade/user_data/data -v $A/dl_config.json:/cfg.json:ro $IMG \
    download-data --config /cfg.json --trading-mode futures --timeframes 5m --timerange 20211215- \
    --pairs OP/USDT:USDT ETH/USDT:USDT XLM/USDT:USDT XRP/USDT:USDT ADA/USDT:USDT AVAX/USDT:USDT DASH/USDT:USDT ATOM/USDT:USDT \
            BNB/USDT:USDT IOTA/USDT:USDT LTC/USDT:USDT DOT/USDT:USDT SOL/USDT:USDT 1INCH/USDT:USDT ZEC/USDT:USDT > $A/dl5m.log 2>&1
  log "5m download exit=$? $(grep -c 'Downloaded data' $A/dl5m.log) рядов"; touch $A/dl5m.done ) &
# (а) регрессия: по одному боту на версию движка + bot35
( bt 25 reg strategies_p1 cfg_reg.json 1h; bt 29 reg strategies_p1 cfg_reg.json 1h; bt 26 reg strategies_p1 cfg_reg.json 1h; bt 35 reg strategies_p1 cfg_reg.json 1h ) &
( bt 27 reg strategies_p1 cfg_reg.json 1h; bt 30 reg strategies_p1 cfg_reg.json 1h; bt 33 reg strategies_p1 cfg_reg.json 1h ) &
( bt 32 reg strategies_p1 cfg_reg.json 1h; bt 36 reg strategies_p1 cfg_reg.json 1h; bt 34 reg strategies_p1 cfg_reg.json 1h ) &
wait %2 %3 %4 2>/dev/null; wait $(jobs -p | tail -n +2) 2>/dev/null
python3 - <<'PY' > $A/reg_verdict.tmp
import json, zipfile, glob
def tr(p):
    z = zipfile.ZipFile(p); n = [x for x in z.namelist() if x.endswith(".json") and not x.endswith("_config.json") and "_market_change" not in x][0]
    s = next(iter(json.loads(z.read(n))["strategy"].values()))
    return sorted((t["pair"], t["open_date"], t["close_date"], round(t["profit_abs"], 6), t["exit_reason"]) for t in s["trades"])
ok, rows = True, []
for n in [25, 26, 27, 29, 30, 32, 33, 34, 35, 36]:
    ref = sorted(glob.glob(f"bot{n}/results/*.zip")); new = sorted(glob.glob(f"bot{n}/res_reg/*.zip"))
    if not ref or not new:
        ok = False; rows.append(f"bot{n}: нет zip (ref {len(ref)}, new {len(new)})"); continue
    a, b = tr(ref[-1]), tr(new[-1]); same = a == b; ok &= same
    rows.append(f"bot{n}: {'бит-в-бит' if same else 'РАЗЛИЧИЕ'} — сделок {len(a)} / {len(b)}")
print("REG_OK" if ok else "REG_FAIL"); print("\n".join(rows))
PY
mv $A/reg_verdict.tmp $A/reg_verdict.txt; log "регрессия: $(head -1 $A/reg_verdict.txt)"
# (б) исследование
w5() { while [ ! -f $A/dl5m.done ]; do sleep 30; done; }
( for n in 25 27 28 29; do bt $n r0 strategies_r cfg_r0.json 1h; w5; bt $n r1 strategies_r cfg_r0.json 5m; done
  w5; bt 26 r0 strategies_r cfg_r0.json 1h; bt 26 r1 strategies_r cfg_r0.json 5m; bt 26 lw1 strategies_r cfg_lw0.json 5m ) &
( for n in 30 31; do bt $n r0 strategies_r cfg_r0.json 1h; w5; bt $n r1 strategies_r cfg_r0.json 5m; done
  bt 32 r0 strategies_r cfg_r0.json 1h; w5; bt 32 r1 strategies_r cfg_r0.json 5m; bt 32 r2 strategies_r cfg_r2.json 5m
  bt 33 r0 strategies_r cfg_r0.json 1h; bt 33 r1 strategies_r cfg_r0.json 5m; bt 33 r2 strategies_r cfg_r2.json 5m
  bt 33 lw1 strategies_r cfg_lw0.json 5m; bt 33 lw2 strategies_r cfg_lw2.json 5m ) &
( for n in 36 37 38 39 40; do bt $n r0 strategies_r cfg_r0.json 1h; w5; bt $n r1 strategies_r cfg_r0.json 5m; bt $n r2 strategies_r cfg_r2.json 5m; done
  for n in 34 35; do bt $n r0 strategies_r cfg_r0.json 1h; bt $n r1 strategies_r cfg_r0.json 5m; bt $n lw1 strategies_r cfg_lw0.json 5m; done
  bt 34 r2 strategies_r cfg_r2.json 5m; bt 34 lw2 strategies_r cfg_lw2.json 5m ) &
wait
log "=== stage2 ALL DONE"; touch $A/stage2.done
