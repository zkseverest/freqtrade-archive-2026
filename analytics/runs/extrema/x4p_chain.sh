#!/usr/bin/env bash
# x4 часть 1: стенд финалистов с сохранением сделок (+ регрессия после переноса фильтров в extrema_core) → freqtrade BTC + ZEC
# по каждому финалисту → сверка стенд ↔ freqtrade (бриф §4: ΔN ≤ 3 %, Σ ±5 %).
set -uo pipefail
cd /root/freqtrade-ai
D=runs/extrema/stand
mkdir -p $D/x4 && chmod 777 $D/x4
N=analytics/runs/extrema/nodes_x4.txt
bash analytics/runs/extrema/stand_run.sh x4s sweep --data runs/grid_m7/data/binance/futures --out $D/x4 --tag x4s --nodes @$N --save all
python3 - <<'EOF' > $D/x4/regress_filters_move.txt
import json
new = json.load(open("runs/extrema/stand/x4/nodes_x4s.json"))
old = {}
for f in ("runs/extrema/stand/x3/nodes_x3b.json", "runs/extrema/stand/x2/nodes_x2b.json"):
    old.update(json.load(open(f)))
for k, m in new.items():
    o = old.get(k)
    print(k, "старый", None if o is None else round(o["usdt_per_year"], 6), "новый", round(m["usdt_per_year"], 6),
          "совпал" if o is not None and abs(o["usdt_per_year"] - m["usdt_per_year"]) < 1e-9 else "РАЗНИЦА")
EOF
i=0
while read -r NODE; do
  [[ -z "$NODE" || "$NODE" == \#* ]] && continue
  i=$((i + 1))
  bash analytics/runs/extrema/xs_ft_run.sh p$i "$NODE" BTC,ZEC < /dev/null
  SCRIPT=analytics/runs/extrema/xs_parity.py bash analytics/runs/extrema/stand_run.sh x4par$i \
      --zip backtest_results/extrema/p$i.zip --trades $D/x4/trades_x4s.parquet --node "$NODE" --pairs BTC,ZEC \
      --out runs/extrema/ft/parity_p$i.md < /dev/null
done < $N
