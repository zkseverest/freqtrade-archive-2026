#!/bin/bash
# Grid-Range m2 — продолжение очереди (14.10 ≈ 10:25; заменяет m2_chain2.sh): стенд m2_vp остановлен (узлы шли «узел × vp_n», кэш индикаторов стенда ≤ 6 таблиц
# на пару → таблица пересчитывалась 80 раз вместо 8; события порога уже в out/_pf) — узлы vp переупорядочены (vp_n — внешний цикл) и стенд vp перенесён после 36 пар.
# Один контейнер за раз: ждёт окончания текущего контейнера, затем
#   стопы заново → регрессия заново (правка движка) → сверка BTC + ZEC заново → при REGRESS_OK и RECON_OK: 36 пар × 15 + отчёт + капитал → стенд m2_vp + таблица
#   → каденция 14 (дамп, контроль, стенд, таблица).
#   nohup bash runs/m2_chain3.sh > runs/m2_chain3.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
export R
A=analytics/runs/grid_range
P=analytics/runs/grid_range/pred
BT=/home/dev/trade/backtest_results/grid
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
step() { echo "=== $1 $(date -u +%T)"; echo "$1 $(date -u +%T)" >> runs/m2.progress; }
busy() { docker ps --format '{{.Image}} {{.Names}}' | grep -v ' dry-' | grep -q 'user-data-ai-freqtrade-freqai'; }
date -u
while busy; do sleep 20; done
# ---------- §9.2 стопы заново (исправлены кластеры: единое представление дня; час выхода — доля всех стопов) ----------
step stops2
memwait
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_stops.py --tag m2_s > runs/m2_stops.log 2>&1
grep -E "Traceback|Error" runs/m2_stops.log
touch runs/m2_stops.done
# ---------- регрессия и сверка заново ----------
step regress2
rm -f backtest_results/grid/m2_rg_pf_p1.zip backtest_results/grid/m2_rc01_p1.zip backtest_results/grid/m2_rc08_p1.zip backtest_results/grid/m2_rc09_p1.zip \
      backtest_results/grid/m2_rc12_p1.zip backtest_results/grid/m2_rc14_p1.zip
bash runs/run_chunks_m2.sh m2_rg_pf 0 "BTC ZEC" > runs/m2_rg_pf.log 2>&1
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_ftcheck.py regress --a $BT/m2_rg_base_p1.zip --b $BT/m2_rg_pf_p1.zip > runs/m2_regress.log 2>&1
tail -2 runs/m2_regress.log
step recon2
for n in 1 8 9 14 12; do
  T=m2_rc$(printf %02d $n)
  bash runs/run_chunks_m2.sh $T $n "BTC ZEC" > runs/$T.log 2>&1
  grep -E "^OK|^FAIL" runs/$T.log
done
grep -h "с порогом из файла" runs/bt/m2_rc01_p1.txt runs/bt/m2_rc08_p1.txt | head -4
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_ftcheck.py recon --stand m2_s0 --nums 1 8 9 14 12 --fmt "m2_rc{num:02d}" --pairs BTC ZEC > runs/m2_recon.log 2>&1
cat runs/m2_recon.log
if grep -q REGRESS_OK runs/m2_regress.log && grep -q RECON_OK runs/m2_recon.log; then touch runs/m2_ft.go; echo FT_GO; else echo FT_HOLD; fi
# ---------- §9.1 freqtrade 36 пар × 15 узлов ----------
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
  echo FT36_DONE
fi
# ---------- §9.3 окно области стоимости (узлы vp_n-major) ----------
python3 $A/gl_m2_nodes.py vp --out $A/nodes_m2_vp.json
step vp2
memwait
CPUS=1 MEM=1300m bash runs/run_stand_ml.sh --tag m2_vp --years 2022-2026 --workers 1 --nodes $A/nodes_m2_vp.json --pred-dir $P/m2_top15 > runs/m2_vp.log 2>&1
grep -E "Traceback|Error|готово" runs/m2_vp.log | tail -2
CPUS=1 MEM=1000m bash runs/run_py.sh $A/gl_m2_vp_table.py --tag m2_vp --tags $A/nodes_m2_vp_tags.json > runs/m2_vp_table.log 2>&1
grep -E "Traceback|Error" runs/m2_vp_table.log
touch runs/m2_vp.done
echo VP_DONE
# ---------- §9.4 каденция 14 ----------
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
