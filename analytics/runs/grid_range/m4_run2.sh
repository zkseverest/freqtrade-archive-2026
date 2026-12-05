#!/bin/bash
# Grid-Range m4 (бриф §12): единый прогон 36 пар (runs/m3_ft36.sh) + приёмка A0 по логу движка — версия 2 (15.10 ≈ 12:05, мнение trade-b6 по пре-регистрации §12.2:
# «нет такого L → lev_min» — предусмотренный путь; A0 читается как «нарушений 0 вне floor»): нарушения на сделках с назначением floor (L = lev_min не годится даже
# при 3×) считаются отдельно и очередь не останавливают; нарушения вне floor или ликвидации при lev_mode atr — runs/m4_chain.stop + runs/m4_a0.fail.
#   bash runs/m4_run2.sh <тег> <№ узла> '<GX JSON поверх секции grid>' [max_open_trades 36]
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
grep -o 'LEV|.*' $LOG > runs/bt/$TAG.lev
grep -o 'LIQX|.*' $LOG > runs/bt/$TAG.liqx
NX=$(wc -l < runs/bt/$TAG.liqx)
# floor-сделки: (пара, вход) с флагом floor в LEV; нарушения — вне их и на них отдельно
CNT=$(awk -F'|' -v r=$RES 'FNR == NR { if ($11 == "floor") fl[$2 "|" $3] = 1; next }
  $11 + 0 < $12 + r - 0.000002 { if (($2 "|" $3) in fl) f++; else { n++; if ($5 == 1) n1++ } }
  END { printf "%d %d %d", n + 0, n1 + 0, f + 0 }' runs/bt/$TAG.lev runs/bt/$TAG.liqx)
read NV NV1 NVF <<< "$CNT"
NLQ=$(grep -m1 -E '^│ +liquidation │' $LOG | awk -F'│' '{print $3 + 0}')
NLQ=${NLQ:-0}
LEVS=$(awk -F'|' '{c[$11]++} END {for (k in c) printf "%s %d; ", k, c[k]}' runs/bt/$TAG.lev)
FB=$(awk -F'|' '$12 == 1 {n++} END {print n + 0}' runs/bt/$TAG.lev)
echo "A0 $TAG ($MODE): исполнений LIQX $NX, нарушений вне floor $NV (на первом входе $NV1), на floor-сделках $NVF, ликвидаций $NLQ; назначения LEV: $LEVS запасная формула $FB"
if [ "$MODE" = "atr" ] && { [ "$NV" -gt 0 ] || [ "$NLQ" -gt 0 ]; }; then
  echo "A0_FAIL $TAG" | tee -a runs/m4_a0.fail
  touch runs/m4_chain.stop
  exit 2
fi
echo "A0_OK $TAG"
