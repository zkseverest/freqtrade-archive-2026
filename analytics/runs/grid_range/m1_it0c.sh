#!/bin/bash
# Grid-Range M, итерация 0c (13.10): исправлен ключ кэша grid_labels._context (отпечаток закрытий) — пересборка кэша 7 пар с одинаковой
# историей (BTC BCH ETH AAVE FIL EGLD SOL) в ОТДЕЛЬНЫХ процессах, m_dp, затем паритет масок / rg_g ↔ стенд и итерация 1.
#   nohup bash runs/m1_it0c.sh > runs/m1_it0c.log 2>&1 &
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
A=analytics/runs/grid_range
until [ -f runs/m1_it0.done ]; do sleep 20; done
date -u
for p in BTC BCH ETH AAVE FIL EGLD SOL; do
  rm -f out/ml_pool/cache_2h/$p.feather
  CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_fl_select.py cache --workers 1 --pairs $p 2>&1 | grep -E "кэш MR|Traceback|Error"
done
CPUS=2 MEM=1500m bash runs/run_py_ml.sh $A/gl_fl_select.py dp --workers 2 --pairs BTC BCH ETH AAVE FIL EGLD SOL 2>&1 | grep -E "m_dp|Traceback|Error"
CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_fl_select.py audit > runs/m1_audit2.log 2>&1
grep -E "n_keep|drop_geo|Traceback" runs/m1_audit2.log
date -u
CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_checks.py masks --pairs BTC ZEC IOTA > runs/m1_masks.log 2>&1
grep -E "ИТОГ|Traceback|Error" runs/m1_masks.log
CPUS=1 MEM=1500m bash runs/run_py_ml.sh $A/gl_checks.py rg --pairs ZEC BTC --carrier g --years 2024-2025 > runs/m1_rg.log 2>&1
grep -E "^\{|Traceback|Error" runs/m1_rg.log
date -u
echo IT0C_DONE
touch runs/m1_it0c.done
bash runs/m1_it1.sh > runs/m1_it1.log 2>&1
