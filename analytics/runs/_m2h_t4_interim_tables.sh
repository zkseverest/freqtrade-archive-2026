#!/bin/bash
# Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_interim_tables.sh` (не меняется): пары OP, SUI; таблицы `_m2h_t4_table.py` (IS — окно пары
# и класса из `_m2h_t4_win.py`, колонка «окно IS»: без ML OP 2023–2025, SUI 2024–2025), каталоги `analytics/runs/m2h/t4/*`, отбор `_m2h_t4_interim.py`;
# добавлен необязательный блок FULL=1 (пул без ML + таблицы «лучшая точка оси» bx / cross / ix --noml для §4.2–4.3 промежуточного отчёта 1, как в эшелоне 3,
# где они собирались директором вручную в t3/interim1/{pool_a.json, bx_noml.md, cross_noml.md, ix_noml.md}).
# Исходная шапка:
# Эшелон 3 MACross-2h — таблицы промежуточного отчёта 1 (бриф Tier3 §4): по каждой паре база «чемпион» → фильтры 1b → слои 1c (сайзинг, L1 / L2, th) → связки t3ixc,
# формат §12.1 (`_m2h_t3_table.py`), + CSV всех строк фаз 1 / 1b / 1c (t3s, t3ix, t3bx, t3ixc) → отбор `_m2h_t3_interim.py` (только без ML).
# Сетка докупки t3ix (618) и выходы t3bx (363) в попарные таблицы не входят — для них таблицы «лучшая точка оси» (`_m2h_t3_report_render.py` bx / cross / ix --noml).
# Выход: analytics/runs/m2h/t4/interim1/{pairs_tables.md, t4s_table.csv, t4ix_table.csv, t4bx_table.csv, t4ixc_table.csv, select.md}
#        (+ при FULL=1: pool_a.json, bx_noml.md, cross_noml.md, ix_noml.md).
# ⚠️ CSV контролей g1c (`controls_t4ix.csv`, `controls_t4bx.csv`, `controls_t4ixc.csv`) генераторы `_m2h_t4_ix_gen.py` / `_m2h_t4_bx_gen.py` не пишут (только очереди
#    в корне) — как в эшелоне 3, их кладёт директор (cfg,pair,control,block; контроль — `ch_cfg` пары); без них соответствующий CSV просто пропускается.
# Запуск (VPS-2): bash analytics/runs/_m2h_t4_interim_tables.sh   [FULL=1 bash … — с пулом и таблицами осей]
set -u
cd /root/freqtrade-ai || exit 1
T=analytics/runs/m2h/t4
D=$T/interim1
mkdir -p $D
: > $D/pairs_tables.md
for p in OP SUI; do
  pl=$(echo $p | tr 'A-Z' 'a-z')
  ch=$(python3 -c "import json; print(json.load(open('$T/frames.json'))['$p']['ch_cfg'])")
  cfgs="$ch $(ls configs/pairs/m2h/t4g_${pl}_*.json configs/pairs/m2h/t4s_${pl}_*.json configs/pairs/m2h/t4ixc_${pl}_*.json 2>/dev/null | xargs -n1 basename | sed 's/\.json$//' | tr '\n' ' ')"
  python3 analytics/runs/_m2h_t4_table.py --cfgs $cfgs --title "$p" >> $D/pairs_tables.md
  echo >> $D/pairs_tables.md
done
for t in t4s t4ix t4bx t4ixc; do
  [ -s $T/g1c/controls_$t.csv ] && python3 analytics/runs/_m2h_t4_table.py --controls $T/g1c/controls_$t.csv --csv $D/${t}_table.csv > /dev/null
done
python3 analytics/runs/_m2h_t4_table.py --controls $T/g1b/controls_t4g.csv --csv $T/g1b/t4g_table.csv > /dev/null
python3 analytics/runs/_m2h_t4_table.py --controls $T/p1/controls_t4p1.csv --csv $T/p1/t4p1_table.csv > /dev/null
python3 analytics/runs/_m2h_t4_interim.py --p1 $T/p1/t4p1_table.csv --g1b $T/g1b/t4g_table.csv --frames $T/frames.json \
  --g1c $(ls $D/t4s_table.csv $D/t4ix_table.csv $D/t4bx_table.csv $D/t4ixc_table.csv 2>/dev/null) --near 3 > $D/select.md
echo "таблицы: $(grep -c '^| ' $D/pairs_tables.md) строк; отбор: $(wc -l < $D/select.md) строк"
if [ "${FULL:-0}" = "1" ]; then
  # t4: пул по zip (все фазы, что уже посчитаны) → таблицы осей только без ML (`--noml` у ix; bx / cross — без ML по построению)
  python3 analytics/runs/_m2h_t4_summary_pool.py > $D/pool_a.json
  python3 analytics/runs/_m2h_t4_report_render.py $D/pool_a.json bx > $D/bx_noml.md
  python3 analytics/runs/_m2h_t4_report_render.py $D/pool_a.json cross > $D/cross_noml.md
  python3 analytics/runs/_m2h_t4_report_render.py $D/pool_a.json ix --noml > $D/ix_noml.md
  echo "пул: $(python3 -c "import json; print(len(json.load(open('$D/pool_a.json'))))") конфигов; оси: $(cat $D/bx_noml.md $D/cross_noml.md $D/ix_noml.md | grep -c '^| ') строк"
fi
