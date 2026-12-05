#!/bin/bash
# Бриф MACross2h_Pairs_Tier2 §13.2 (09.10.2026) — разбор добора `t2bx` «выходы на базе без ML»: таблицы §12.1 по парам (база «чемпион» → t2bx, рядом L2 фазы 1c)
# + сводка «лучшая точка оси против базы» (оси: tc — трейл по закрытиям; tcsz — трейл + сайзинг ×2/×0.25; be — безубыток в R; xr — обратный крест с тейком;
# xrnt — обратный крест без тейка). Выход: analytics/runs/m2h/t2/bx/{bx_tables.md, bx_table.csv, bx_best.md}. Запуск (VPS-2): bash analytics/runs/_m2h_t2_bx_tables.sh
set -u
cd /root/freqtrade-ai || exit 1
D=analytics/runs/m2h/t2/bx
mkdir -p $D
: > $D/bx_tables.md
ALL=""
for p in ENJ AAVE AVAX DASH EGLD FIL ARPA DOGE ADA LTC SOL QTUM; do
  pl=$(echo $p | tr 'A-Z' 'a-z')
  ch=$(python3 -c "import json; print(json.load(open('analytics/runs/m2h/t2/frames.json'))['$p']['ch_cfg'])")
  bx=$(ls configs/pairs/m2h/t2bx_${pl}_*.json 2>/dev/null | xargs -n1 basename | sed 's/\.json$//' | sort -V | tr '\n' ' ')
  python3 analytics/runs/_m2h_t2_table.py --cfgs $ch t2s_${pl}_L2 $bx --title "$p" >> $D/bx_tables.md
  echo >> $D/bx_tables.md
  ALL="$ALL $ch $bx"
done
python3 analytics/runs/_m2h_t2_table.py --cfgs $ALL --csv $D/bx_table.csv > /dev/null
python3 - > $D/bx_best.md <<'PY'
import csv, json, re
fr = json.load(open("analytics/runs/m2h/t2/frames.json"))
R = {r["cfg"]: r for r in csv.DictReader(open("analytics/runs/m2h/t2/bx/bx_table.csv"))}
f = lambda r: f"{float(r['eq100_year']):+.0f} / {float(r['pf_avg']):.2f} / {float(r['pf_min']):.2f} / {float(r['s2026']):+.0f}"
axes = {"tc": r"_tc[\d.]+$", "tcsz": r"_tc[\d.]+_sz025$", "be": r"_be[\d.]+$", "xr": r"_xr\d$", "xrnt": r"_xr\d_nt$"}
print("| Пара | база «чемпион» (экв. / PF ср / PF мин / 2026) | " + " | ".join(f"лучший {a}" for a in axes) + " |")
print("|---" * (2 + len(axes)) + "|")
for p in ("ENJ", "AAVE", "AVAX", "DASH", "EGLD", "FIL", "ARPA", "DOGE", "ADA", "LTC", "SOL", "QTUM"):
    b = R[fr[p]["ch_cfg"]]
    cells = []
    for a, rx in axes.items():
        rows = [r for c, r in R.items() if c.startswith(f"t2bx_{p.lower()}_") and re.search(rx, c)]
        if not rows:
            cells.append("—")
            continue
        r = max(rows, key=lambda r: float(r["eq100_year"]))
        star = " *" if float(r["eq100_year"]) > float(b["eq100_year"]) and float(r["pf_min"]) >= float(b["pf_min"]) else ""
        cells.append(f"{r['cfg'].split('_', 2)[2]}: {f(r)}{star}")
    print(f"| {p} | {f(b)} | " + " | ".join(cells) + " |")
PY
echo "таблицы: $(grep -c '^| ' $D/bx_tables.md) строк; сводка: $(wc -l < $D/bx_best.md) строк"
