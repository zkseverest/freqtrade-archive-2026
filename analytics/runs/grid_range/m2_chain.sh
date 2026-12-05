#!/bin/bash
# Grid-Range m2 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §9) — единая очередь ВПС3, ОДИН контейнер за раз (MemAvailable ≥ 1500 МБ перед каждым):
#   1) сводный дамп pred/m2_top15 → стенд m2_s (slip 0.02 %) + приёмка против сводки пользователя → стенд m2_s0 (slip 0);
#   2) узлы freqtrade (GridM2Nodes.py) → регрессия GridRangePredFile (ml none) = GridRangeBaseline (BTC + ZEC) → сверка стенд ↔ freqtrade BTC + ZEC (№ 1, 8, 9, 14, 12)
#      → флаг runs/m2_ft.go при REGRESS_OK и RECON_OK;
#   3) §9.2 стопы во времени (m2_s); 4) §9.3 стенд m2_vp + таблица; 5) §9.1 freqtrade 36 пар × 15 узлов (при m2_ft.go) + сводка + капитал;
#   6) §9.4 дамп каденции 14 (m2_c14_s42) + контроль первых 14 дней + стенд m2_c14 + таблица.
#   nohup bash runs/m2_chain.sh > runs/m2_chain.log 2>&1 &      (прогресс — runs/m2.progress, флаги runs/m2_*.done)
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
export R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
BT=/home/dev/trade/backtest_results/grid
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
step() { echo "=== $1 $(date -u +%T)"; echo "$1 $(date -u +%T)" >> runs/m2.progress; }
date -u
# ---------- 1. сводный дамп и стенд ----------
step dump
memwait
CPUS=1 MEM=1300m bash runs/run_py_ml.sh $A/gl_m2_dump.py --out m2_top15 \
  --src m1_A_mae_s42:mae_13,maes_13 m1_A_hold_s42:hold_13,holds_13 m1_A_eo_s42:ext_12 m1_E7_ext_s42:ext_3 > runs/m2_dump.log 2>&1
tail -2 runs/m2_dump.log
if ! grep -q DUMP_OK runs/m2_dump.log; then echo DUMP_FAIL; touch runs/m2_chain.fail; exit 1; fi
python3 $A/gl_m2_nodes.py stand --out $A/nodes_m2_s.json
step stand_s
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m2_s --years 2022-2026 --workers 1 --nodes $A/nodes_m2_s.json --pred-dir $P/m2_top15 > runs/m2_s.log 2>&1
grep -E "Traceback|Error|готово" runs/m2_s.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_digest.py --tag m2_s --tags $A/nodes_m2_s_tags.json > runs/m2_s_digest.log 2>&1
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_m2_accept.py --tag m2_s > runs/m2_accept.log 2>&1
tail -2 runs/m2_accept.log
if ! grep -q ACCEPT_OK runs/m2_accept.log; then echo ACCEPT_FAIL; touch runs/m2_chain.fail; exit 1; fi
step stand_s0
memwait
GRID_SLIP=0 CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m2_s0 --years 2022-2026 --workers 1 --nodes $A/nodes_m2_s.json --pred-dir $P/m2_top15 > runs/m2_s0.log 2>&1
grep -E "Traceback|Error|готово" runs/m2_s0.log | tail -2
touch runs/m2_stand.done
# ---------- 2. движок: узлы, регрессия, сверка BTC + ZEC ----------
step ftnodes
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_nodes.py ft > runs/m2_ftnodes.log 2>&1
tail -1 runs/m2_ftnodes.log
cp out/m2/GridM2Nodes.py strategies_grid/GridM2Nodes.py
step regress
STRAT=GridRangeBaseline bash runs/run_chunks_m2.sh m2_rg_base 0 "BTC ZEC" > runs/m2_rg_base.log 2>&1
bash runs/run_chunks_m2.sh m2_rg_pf 0 "BTC ZEC" > runs/m2_rg_pf.log 2>&1
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_ftcheck.py regress --a $BT/m2_rg_base_p1.zip --b $BT/m2_rg_pf_p1.zip > runs/m2_regress.log 2>&1
tail -2 runs/m2_regress.log
step recon
for n in 1 8 9 14 12; do
  T=m2_rc$(printf %02d $n)
  bash runs/run_chunks_m2.sh $T $n "BTC ZEC" > runs/$T.log 2>&1
  grep -E "^OK|^FAIL" runs/$T.log
done
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_ftcheck.py recon --stand m2_s0 --nums 1 8 9 14 12 --fmt "m2_rc{num:02d}" --pairs BTC ZEC > runs/m2_recon.log 2>&1
cat runs/m2_recon.log
if grep -q REGRESS_OK runs/m2_regress.log && grep -q RECON_OK runs/m2_recon.log; then touch runs/m2_ft.go; echo FT_GO; else echo FT_HOLD; fi
# ---------- 3. §9.2 стопы во времени ----------
step stops
memwait
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_stops.py --tag m2_s > runs/m2_stops.log 2>&1
grep -E "Traceback|Error" runs/m2_stops.log
touch runs/m2_stops.done
# ---------- 4. §9.3 окно области стоимости ----------
python3 $A/gl_m2_nodes.py vp --out $A/nodes_m2_vp.json
step vp
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m2_vp --years 2022-2026 --workers 1 --nodes $A/nodes_m2_vp.json --pred-dir $P/m2_top15 > runs/m2_vp.log 2>&1
grep -E "Traceback|Error|готово" runs/m2_vp.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_m2_vp_table.py --tag m2_vp --tags $A/nodes_m2_vp_tags.json > runs/m2_vp_table.log 2>&1
grep -E "Traceback|Error" runs/m2_vp_table.log
touch runs/m2_vp.done
# ---------- 5. §9.1 freqtrade 36 пар × 15 узлов ----------
if [ -f runs/m2_ft.go ]; then
  step ft36
  for n in $(seq 1 15); do
    T=m2_n$(printf %02d $n)
    bash runs/run_chunks_m2.sh $T $n ALL > runs/$T.log 2>&1
    echo "$T $(grep -c '^OK' runs/$T.log) частей OK $(date -u +%T)" >> runs/m2.progress
  done
  memwait
  CPUS=1 MEM=1300m bash runs/run_py_ml.sh $A/gl_m2_ftcheck.py report --stand m2_s0 > runs/m2_ft_report.log 2>&1
  grep -E "Traceback|Error" runs/m2_ft_report.log
  ZS=""
  for n in $(seq 1 15); do
    T=m2_n$(printf %02d $n)
    ZS="$ZS $BT/${T}_p1.zip+$BT/${T}_p2.zip+$BT/${T}_p3.zip:№$n"
  done
  CPUS=1 MEM=1300m bash runs/run_py_ml.sh analytics/runs/mr_range/capital_from_bt.py --zips $ZS > out/m2/ft_capital.md 2> runs/m2_capital.err
  touch runs/m2_ft36.done
fi
# ---------- 6. §9.4 каденция 14 ----------
step c14
memwait
FL_N_JOBS=2 CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_pooled.py --id m2_c14_s42 --heads mae_13 maes_13 hold_13 holds_13 ext_12 ext_3 --cadence 14 > runs/m2_c14_dump.log 2>&1
tail -2 runs/m2_c14_dump.log
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_c14.py ctrl --dump m2_c14_s42 > runs/m2_c14_ctrl.log 2>&1
tail -2 runs/m2_c14_ctrl.log
python3 $A/gl_m2_nodes.py c14 --out $A/nodes_m2_c14.json
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m2_c14 --years 2022-2026 --workers 1 --nodes $A/nodes_m2_c14.json --pred-dir $P/m2_c14_s42 > runs/m2_c14.log 2>&1
grep -E "Traceback|Error|готово" runs/m2_c14.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_c14.py table --c14 m2_c14 --c30 m2_s > runs/m2_c14_table.log 2>&1
grep -E "Traceback|Error|^Улучшение" runs/m2_c14_table.log
touch runs/m2_c14.done
date -u
echo M2_CHAIN_DONE
touch runs/m2_chain.done
