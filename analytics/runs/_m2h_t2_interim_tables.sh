#!/bin/bash
# Эшелон 2 MACross-2h — таблицы промежуточного отчёта 1 (бриф Tier2 §11.2 п. 2): по каждой паре база «чемпион» → фильтры 1b → слои 1c (→ слои + фильтр),
# формат §12.1 (`_m2h_t2_table.py`), + CSV всех строк фаз 1 / 1b / 1c → отбор `_m2h_t2_interim.py`.
# Выход: analytics/runs/m2h/t2/interim1/{pairs_tables.md, t2s_table.csv, select.md}. Запуск (VPS-2): bash analytics/runs/_m2h_t2_interim_tables.sh
set -u
cd /root/freqtrade-ai || exit 1
D=analytics/runs/m2h/t2/interim1
mkdir -p $D
: > $D/pairs_tables.md
for p in ENJ AAVE AVAX DASH EGLD FIL ARPA DOGE ADA LTC SOL QTUM; do
  pl=$(echo $p | tr 'A-Z' 'a-z')
  ch=$(python3 -c "import json; print(json.load(open('analytics/runs/m2h/t2/frames.json'))['$p']['ch_cfg'])")
  cfgs="$ch $(ls configs/pairs/m2h/t2g_${pl}_*.json configs/pairs/m2h/t2s_${pl}_*.json 2>/dev/null | xargs -n1 basename | sed 's/\.json$//' | tr '\n' ' ')"
  python3 analytics/runs/_m2h_t2_table.py --cfgs $cfgs --title "$p" >> $D/pairs_tables.md
  echo >> $D/pairs_tables.md
done
python3 analytics/runs/_m2h_t2_table.py --controls analytics/runs/m2h/t2/g1c/controls_t2s.csv --csv $D/t2s_table.csv > /dev/null
python3 analytics/runs/_m2h_t2_table.py --controls analytics/runs/m2h/t2/g1b/controls_t2g.csv --csv analytics/runs/m2h/t2/g1b/t2g_table.csv > /dev/null
python3 analytics/runs/_m2h_t2_table.py --controls analytics/runs/m2h/t2/p1/controls_t2p1.csv --csv analytics/runs/m2h/t2/p1/t2p1_table.csv > /dev/null
python3 analytics/runs/_m2h_t2_interim.py --p1 analytics/runs/m2h/t2/p1/t2p1_table.csv --g1b analytics/runs/m2h/t2/g1b/t2g_table.csv \
  --g1c $D/t2s_table.csv --near 3 > $D/select.md
echo "таблицы: $(grep -c '^| ' $D/pairs_tables.md) строк; отбор: $(wc -l < $D/select.md) строк"
