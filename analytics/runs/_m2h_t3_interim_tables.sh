#!/bin/bash
# Эшелон 3 MACross-2h — таблицы промежуточного отчёта 1 (бриф Tier3 §4): по каждой паре база «чемпион» → фильтры 1b → слои 1c (сайзинг, L1 / L2, th) → связки t3ixc,
# формат §12.1 (`_m2h_t3_table.py`), + CSV всех строк фаз 1 / 1b / 1c (t3s, t3ix, t3bx, t3ixc) → отбор `_m2h_t3_interim.py` (только без ML).
# Сетка докупки t3ix (618) и выходы t3bx (363) в попарные таблицы не входят — для них таблицы «лучшая точка оси» (`_m2h_t3_report_render.py` bx / cross / ix --noml).
# Выход: analytics/runs/m2h/t3/interim1/{pairs_tables.md, t3s_table.csv, t3ix_table.csv, t3bx_table.csv, t3ixc_table.csv, select.md}.
# Запуск (VPS-2): bash analytics/runs/_m2h_t3_interim_tables.sh   (копия `_m2h_t2_interim_tables.sh` 13.10.2026)
set -u
cd /root/freqtrade-ai || exit 1
D=analytics/runs/m2h/t3/interim1
mkdir -p $D
: > $D/pairs_tables.md
for p in BTC BNB ETH XRP XLM LINK ATOM 1INCH 1000SHIB TRX XMR; do
  pl=$(echo $p | tr 'A-Z' 'a-z')
  ch=$(python3 -c "import json; print(json.load(open('analytics/runs/m2h/t3/frames.json'))['$p']['ch_cfg'])")
  cfgs="$ch $(ls configs/pairs/m2h/t3g_${pl}_*.json configs/pairs/m2h/t3s_${pl}_*.json configs/pairs/m2h/t3ixc_${pl}_*.json 2>/dev/null | xargs -n1 basename | sed 's/\.json$//' | tr '\n' ' ')"
  python3 analytics/runs/_m2h_t3_table.py --cfgs $cfgs --title "$p" >> $D/pairs_tables.md
  echo >> $D/pairs_tables.md
done
for t in t3s t3ix t3bx t3ixc; do
  [ -s analytics/runs/m2h/t3/g1c/controls_$t.csv ] && python3 analytics/runs/_m2h_t3_table.py --controls analytics/runs/m2h/t3/g1c/controls_$t.csv --csv $D/${t}_table.csv > /dev/null
done
python3 analytics/runs/_m2h_t3_table.py --controls analytics/runs/m2h/t3/g1b/controls_t3g.csv --csv analytics/runs/m2h/t3/g1b/t3g_table.csv > /dev/null
python3 analytics/runs/_m2h_t3_table.py --controls analytics/runs/m2h/t3/p1/controls_t3p1.csv --csv analytics/runs/m2h/t3/p1/t3p1_table.csv > /dev/null
python3 analytics/runs/_m2h_t3_interim.py --p1 analytics/runs/m2h/t3/p1/t3p1_table.csv --g1b analytics/runs/m2h/t3/g1b/t3g_table.csv \
  --g1c $(ls $D/t3s_table.csv $D/t3ix_table.csv $D/t3bx_table.csv $D/t3ixc_table.csv 2>/dev/null) --near 3 > $D/select.md
echo "таблицы: $(grep -c '^| ' $D/pairs_tables.md) строк; отбор: $(wc -l < $D/select.md) строк"
