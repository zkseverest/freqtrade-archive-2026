#!/bin/bash
# m3 (бриф §10.2): портфельная ось стенда — повтор с разложением «отсеяно опорных / новые» и доходом плацебо (правило «хуже случайного → искать дефект»);
# выгрузка сделок стенда slip 0 (опорный, лимит 10, пауза 24 ч входы) № 1 и № 6 — для сверки с единым прогоном freqtrade 36 пар.
set -u
cd /home/dev/research/grid_range
export R=$PWD
CPUS=1 MEM=1500m bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_pf.py --tag m3_pf --p23 1 2 6 8 9 --p5 1 2 5 8 --draws 200 2>&1 | grep -v -E "Warning|ind\[|^  [A-Z0-9]+: сигналов"
GRID_SLIP=0 CPUS=1 MEM=1500m bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_pf.py --tag m3_pf_s0 --p23 1 6 --draws 0 --export base L10 P24e 2>&1 | grep -E "REG|готово|Traceback|Error"
