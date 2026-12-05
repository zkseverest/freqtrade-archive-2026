#!/usr/bin/env bash
# Extrema_Swing цикл 5 — Итерации 4–5 (бриф `agent/factory/briefs/Extrema_Swing_v5_2026-10.md` §3 e4, e5; пре-регистрация — журнал §6 e2 / e3):
#   e4 — слой «интра» (e_stand intra): опорный 2R × {1h, 15m, коридор 0.5 / 1.0} на R1 / R2 / R3 + соседи коридора на R1; лучший по PF мин из e3
#        (R1 / R2 — 2R + e1t, R3 — p1r + e1t; составные e3 не прошли правило — информация) × {1h, коридор}; интра-вход (в): сетап с триггером (б) на ТФ
#        входа (2h / 4h-исполнение), с выходом на 1h и с входом по закрытиям 1h;
#   e5 — слой «сайзинг» (e_stand size): опорный 2R × S1–S4 (10 видов) + R1 e1t (прошёл e2) × 6 видов.
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/e45_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
X=analytics/runs/extrema/e_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
mkdir -p $Z/e4 $Z/e5 && chmod -R 777 $Z/e4 $Z/e5
V1='M:e200_4h,rt:fake'; V2='M:e200_4h,rg:off,rt:fake'; V3='M:e200_4h,rg:off,rt:fake,tr:c'
n() { echo "z=Z1|v=$1|tf=$2|sd=S|st=struct|tp=$3|bh=480|lim=0$4"; }
{
for x in "$V1 2h" "$V2 2h" "$V3 4h"; do set -- $x
  for ix in "|ix=1h" "|ix=15m" "|ix=cor050_10"; do n $1 $2 r2 "$ix"; done; done
n $V1 2h r2 "|ix=cor075_10"; n $V1 2h r2 "|ix=cor050_20"
for x in "$V1 2h r2+e1t" "$V2 2h r2+e1t" "$V3 4h p1r+e1t"; do set -- $x
  for ix in "" "|ix=1h" "|ix=cor050_10"; do n $1 $2 $3 "$ix"; done; done
for x in "M:e200_4h,rt:fake,tr:b 2h" "M:e200_4h,rg:off,rt:fake,tr:b 2h" "M:e200_4h,rg:off,rt:fake,tr:b 4h"; do set -- $x
  for ix in "" "|ix=1h" "|ix=ib1h"; do n $1 $2 r2 "$ix"; done; done
} > $Z/e4/nodes_e4.txt
SCRIPT=$X bash $R e4i intra --data $D --out $Z/e4 --tag e4 --nodes @$Z/e4/nodes_e4.txt
{ n $V1 2h r2; n $V2 2h r2; n $V3 4h r2; } > $Z/e5/nodes_e5a.txt
SCRIPT=$X bash $R e5a size --data $D --out $Z/e5 --tag e5a --nodes @$Z/e5/nodes_e5a.txt
n $V1 2h e1t > $Z/e5/nodes_e5b.txt
SCRIPT=$X bash $R e5b size --data $D --out $Z/e5 --tag e5b --nodes @$Z/e5/nodes_e5b.txt --kinds s1a,s2a,s3w,s3wr,s4,s4r
echo ok > runs/extrema/stand/e45chain.done
