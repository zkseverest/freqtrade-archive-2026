#!/usr/bin/env bash
# Extrema_Swing цикл 5 — Итерация 5 (e5, бриф `agent/factory/briefs/Extrema_Swing_v5_2026-10.md` §3; пре-регистрация — журнал §6 e2):
# слой «сайзинг» (e_stand size): опорный 2R × S1–S4 (10 видов) на R1 / R2 / R3 + R1 e1t (прошёл e2) × 6 видов.
# (Повтор части e5 из e45_chain.sh: там функция n() падала на set -u при трёх аргументах — список узлов e5 был пустым.)
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/e5_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
X=analytics/runs/extrema/e_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
mkdir -p $Z/e5 && chmod -R 777 $Z/e5
V1='M:e200_4h,rt:fake'; V2='M:e200_4h,rg:off,rt:fake'; V3='M:e200_4h,rg:off,rt:fake,tr:c'
n() { echo "z=Z1|v=$1|tf=$2|sd=S|st=struct|tp=$3|bh=480|lim=0${4:-}"; }
{ n $V1 2h r2; n $V2 2h r2; n $V3 4h r2; } > $Z/e5/nodes_e5a.txt
SCRIPT=$X bash $R e5a size --data $D --out $Z/e5 --tag e5a --nodes @$Z/e5/nodes_e5a.txt
n $V1 2h e1t > $Z/e5/nodes_e5b.txt
SCRIPT=$X bash $R e5b size --data $D --out $Z/e5 --tag e5b --nodes @$Z/e5/nodes_e5b.txt --kinds s1a,s2a,s3w,s3wr,s4,s4r
echo ok > runs/extrema/stand/e5chain.done
