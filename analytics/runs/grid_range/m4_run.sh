#!/bin/bash
# Grid-Range m4 (бриф §12): единый прогон 36 пар одним ботом (runs/m3_ft36.sh: MEM 3500m → 4000m, CPUS 2, MemAvailable ≥ 2500 МБ, пауза 30 с) + проверка приёмки A0
# по логу движка (host, awk): LIQX — нарушения «расстояние от средней до ликвидации < расстояния до стопа + резерв» на каждом исполнении; ликвидаций (exit_reason) — из
# таблицы причин выхода; LEV — назначения плеча (floor / nosig / miss / запасная формула). Для динамического плеча (lev_mode atr) при нарушениях или ликвидациях —
# runs/m4_chain.stop + runs/m4_a0.fail (остановка очереди и вопрос trade-b6, бриф §12.2).
#   bash runs/m4_run.sh <тег> <№ узла> '<GX JSON поверх секции grid>' [max_open_trades 36]
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
export R
TAG=$1; NUM=$2; GXJ=$3; MOT=${4:-36}
bash runs/m3_ft36.sh $TAG $NUM $MOT "$GXJ"
LOG=runs/bt/$TAG.txt
[ -f backtest_results/grid/$TAG.zip ] || { echo "A0 $TAG: нет zip"; exit 1; }
RES=$(python3 -c 'import json, sys; g = json.loads(sys.argv[1]); print(float(g.get("lev_reserve", 1.0)) / 100.0)' "$GXJ")
MODE=$(python3 -c 'import json, sys; print(json.loads(sys.argv[1]).get("lev_mode", "fixed"))' "$GXJ")
NX=$(grep -c 'LIQX|' $LOG)
NV=$(grep -o 'LIQX|.*' $LOG | awk -F'|' -v r=$RES '$11 + 0 < $12 + r - 0.000002 {n++} END {print n + 0}')
NV1=$(grep -o 'LIQX|.*' $LOG | awk -F'|' -v r=$RES '$5 == 1 && $11 + 0 < $12 + r - 0.000002 {n++} END {print n + 0}')
NLQ=$(grep -m1 -E '^│ +liquidation │' $LOG | awk -F'│' '{print $3 + 0}')
NLQ=${NLQ:-0}
LEVS=$(grep -o 'LEV|.*' $LOG | awk -F'|' '{c[$11]++} END {for (k in c) printf "%s %d; ", k, c[k]}')
FB=$(grep -o 'LEV|.*' $LOG | awk -F'|' '$12 == 1 {n++} END {print n + 0}')
echo "A0 $TAG ($MODE): исполнений LIQX $NX, нарушений «ликв. < стоп + резерв» $NV (из них на первом входе $NV1), ликвидаций $NLQ; назначения LEV: $LEVS запасная формула $FB"
if [ "$MODE" = "atr" ] && { [ "$NV" -gt 0 ] || [ "$NLQ" -gt 0 ]; }; then
  echo "A0_FAIL $TAG" | tee -a runs/m4_a0.fail
  touch runs/m4_chain.stop
  exit 2
fi
echo "A0_OK $TAG"
