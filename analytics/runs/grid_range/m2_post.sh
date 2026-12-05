#!/bin/bash
# Grid-Range m2 — шаги после очереди m2_chain3.sh (ждёт runs/m2_chain.done; один контейнер за раз):
#   регрессия «гейт выкл = база» после правки движка для вьюера FreqUI (сокращение колонок в WEBSERVER, sys.modules.pop в файле узлов) → сводка 36 пар заново
#   (капитал = пик маржи + 2·maxDD IS) → портфели из двух узлов (gl_m2_combo.py).
#   nohup bash runs/m2_post.sh > runs/m2_post.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
export R
A=analytics/runs/grid_range
BT=/home/dev/trade/backtest_results/grid
memwait() { until [ "$(free -m | awk '/Mem/ {print $7}')" -ge 1500 ]; do sleep 20; done; free -m | awk '/Mem/ {print "MemAvailable", $7}'; }
step() { echo "=== $1 $(date -u +%T)"; echo "$1 $(date -u +%T)" >> runs/m2.progress; }
while [ ! -f runs/m2_chain.done ]; do sleep 30; done
step regress3
rm -f backtest_results/grid/m2_rg_pf_p1.zip
bash runs/run_chunks_m2.sh m2_rg_pf 0 "BTC ZEC" > runs/m2_rg_pf.log 2>&1
CPUS=1 MEM=1000m bash runs/run_py_ml.sh $A/gl_m2_ftcheck.py regress --a $BT/m2_rg_base_p1.zip --b $BT/m2_rg_pf_p1.zip > runs/m2_regress3.log 2>&1
tail -2 runs/m2_regress3.log
step report2
memwait
CPUS=1 MEM=1300m bash runs/run_py_ml.sh $A/gl_m2_ftcheck.py report --stand m2_s0 > runs/m2_ft_report.log 2>&1
grep -E "Traceback|Error" runs/m2_ft_report.log
step combo
memwait
CPUS=1 MEM=1300m bash runs/run_py_ml.sh $A/gl_m2_combo.py > runs/m2_combo.log 2>&1
grep -E "Traceback|Error" runs/m2_combo.log
echo M2_POST_DONE
touch runs/m2_post.done
