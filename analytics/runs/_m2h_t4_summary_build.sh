#!/bin/bash
# Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_summary_build.sh` (не меняется): сборка итоговой сводки эшелона 4 (OP, SUI; бриф §8).
# Отличия от t3:
#   • каталог `t4/final`; все шаги — копии `_m2h_t4_*` (окна лет по паре и классу, `_m2h_t4_win.py`); пул — `analytics/runs/_m2h_t4_summary_pool.py`
#     (в t3 — `runs/_m2h_t3_summary_pool.py`; новые t4-файлы директор кладёт в `analytics/runs/` VPS-2);
#   • список конфигов ног — общий `analytics/runs/m2h/t3/final/legs_cfgs.py` эшелона 3 (только чтение; специфики t3 в нём нет) — в t4/final своего нет;
#   • расширенный состав (`_m2h_t4_legs_ext.py`, обе пары) и лимит позиций N ∈ {1, 2} (`_m2h_t4_portfolios_slots.py`, бриф §8 п. 4) — включены в сборку
#     (в t3 — «отдельно, директором»): slots считаются и для основного состава (`$S/pf/slots.md`), и для расширенного (`$S/pf_ext/slots.md`);
#   • каталог локальных результатов — в проекте (`$S`, по умолчанию `analytics/runs/m2h/t4_final_build`; можно задать S=…), не в чужом scratchpad.
# Окна портфелей: П1 / REF (без ML) — пересечение OP 2023–2025 ∩ SUI 2024–2025 = 2024–2025 + 2026; П2 / П3 (ML) — 2025 + 2026; строка ноги — ещё и на своём окне.
# Исходная шапка:
# Эшелон 3 — сборка итоговой сводки (копия `_m2h_t2_summary_build.sh` 15.10.2026, бриф Tier3 §8): пул по zip (VPS-2) → ноги портфелей правилом `_m2h_t3_legs.py`
# (только ноги эшелона 3, без чужих ботов) → сделки ног (`runs/_pf_trades.py`) → таблицы (`_m2h_t3_report_render.py`) → портфели (`_m2h_t3_portfolios.py`) → файлы сводки.
# Отличия от t2: каталог `t3/final`; рендер таблиц — на VPS-2 (рендер t3 читает `analytics/runs/m2h/t3/frames.json` по абсолютному пути VPS-2, только stdlib),
# готовые md копируются в scratchpad; шаг удаления P1all / P3all убран (в t3 их нет — решение пользователя 12.10).
# ЗАПУСК (локально, лёгкий): bash analytics/runs/_m2h_t4_summary_build.sh   [S=<каталог> bash …]
set -euo pipefail
cd /home/dev/trade
S=${S:-/home/dev/trade/analytics/runs/m2h/t4_final_build}
mkdir -p "$S/pf" "$S/pf_ext"
D=/root/freqtrade-ai/analytics/runs/m2h/t4/final
LC=analytics/runs/m2h/t3/final/legs_cfgs.py
DAY=$(date -u +%F)
ssh root@212.8.229.89 "set -e; cd /root/freqtrade-ai; mkdir -p $D; chmod a+rwX $D
  python3 analytics/runs/_m2h_t4_summary_pool.py > $D/pool.json
  python3 analytics/runs/_m2h_t4_legs.py $D/pool.json analytics/runs/m2h/t4/frames.json > $D/legs.json
  python3 analytics/runs/_m2h_t4_legs_ext.py $D/pool.json > $D/legs_ext.json
  python3 $LC $D/legs.json > $D/legs_cfgs.txt
  python3 $LC $D/legs_ext.json > $D/legs_ext_cfgs.txt
  python3 runs/_pf_trades.py \$(cat $D/legs_cfgs.txt) > $D/trades.json
  python3 runs/_pf_trades.py \$(cat $D/legs_ext_cfgs.txt) > $D/trades_ext.json
  for m in noml ml; do python3 analytics/runs/_m2h_t4_report_render.py $D/pool.json \$m > $D/r_\${m}_f.md; python3 analytics/runs/_m2h_t4_report_render.py $D/pool.json \$m --short > $D/r_\${m}_s.md; done
  for m in bx cross ix; do python3 analytics/runs/_m2h_t4_report_render.py $D/pool.json \$m > $D/r_\$m.md; done
  python3 -c \"import json;print('пул', len(json.load(open('$D/pool.json'))))\""
P=analytics/runs/m2h/t4_final_pool_$DAY.json
scp -q root@212.8.229.89:$D/pool.json "$P"
for f in legs.json legs_ext.json trades.json trades_ext.json; do scp -q root@212.8.229.89:$D/$f "$S/$f"; done
scp -q "root@212.8.229.89:$D/r_*.md" "$S/"
python3 -c "
import json
for n in ('legs.json', 'legs_ext.json'):
    L = json.load(open('$S/' + n))
    print(n, {k: (list(v['legs'].keys()), v.get('win')) if isinstance(v, dict) and 'legs' in v else v for k, v in L.items()})"
python3 analytics/runs/_m2h_t4_portfolios.py --trades "$S/trades.json" --legs "$S/legs.json" --outdir "$S/pf" > "$S/pf/tables.md"
python3 analytics/runs/_m2h_t4_portfolios_slots.py --trades "$S/trades.json" --legs "$S/legs.json" --outdir "$S/pf" > "$S/pf/slots.md"
python3 analytics/runs/_m2h_t4_portfolios_slots.py --trades "$S/trades_ext.json" --legs "$S/legs_ext.json" --outdir "$S/pf_ext" > "$S/pf_ext/slots.md"
echo "готово: $S (пул — $P)"
