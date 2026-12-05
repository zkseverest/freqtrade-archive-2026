#!/bin/bash
# Сверка 05.10.2026, этап 3 (ВПС2): ML-боты V1 (детализация 5m) и V2 (5m + стоп от средней после доливки) — свои identifier
# (повторное использование кэша предсказаний при другой детализации FreqAI не принимает: признаки считаются на коротком окне).
set -u
B=/root/freqtrade-ai; A=$B/audit1005; cd $A || exit 1
while [ ! -f $A/stage2.done ]; do sleep 30; done
source <(sed -n '/^log()/p;/^eng()/p;/^bt()/,/^}/p' stage2.sh)
IMG=freqtrade-ai-freqtrade-freqai:latest
python3 - <<'PY'
import json
for n in [25, 27, 28, 29, 30, 31, 32, 36, 37, 38, 39, 40]:
    c = json.load(open(f"bot{n}/cfg_r0.json"))
    for k, flag in [("v1", False), ("v2", True)]:
        r = json.loads(json.dumps(c)); r["freqai"]["identifier"] = f"r1005{k}_bot{n}"; r["r1005_stop_ref_open"] = flag
        json.dump(r, open(f"bot{n}/cfg_r{k}.json", "w"), ensure_ascii=False, indent=1)
print("stage3 configs OK")
PY
log "=== stage3 start"
( for n in 25 27 28 29; do bt $n r1 strategies_r cfg_rv1.json 5m; done; bt 36 r2 strategies_r cfg_rv2.json 5m; bt 37 r2 strategies_r cfg_rv2.json 5m ) &
( for n in 30 31 32; do bt $n r1 strategies_r cfg_rv1.json 5m; done; bt 32 r2 strategies_r cfg_rv2.json 5m; bt 38 r2 strategies_r cfg_rv2.json 5m; bt 39 r2 strategies_r cfg_rv2.json 5m ) &
( for n in 36 37 38 39 40; do bt $n r1 strategies_r cfg_rv1.json 5m; done; bt 40 r2 strategies_r cfg_rv2.json 5m ) &
wait
log "=== stage3 ALL DONE"; touch $A/stage3.done
