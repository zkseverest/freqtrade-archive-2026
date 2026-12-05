#!/usr/bin/env bash
# Extrema_Swing цикл 5 — Итерации 1–2 (бриф `agent/factory/briefs/Extrema_Swing_v5_2026-10.md` §3 e1, e2):
#   (1) e1 — путь сделки R1 / R2 / R3, 36 пар (e_stand path) → runs/extrema/z/e1/path_e1.{parquet,md};
#   (2) e2 — стенд: 3 опорных + 37 выходов (z_stand gen --set e2), 36 пар, сделки всех узлов → runs/extrema/z/e2/;
#   (3) e2 — контроль (а) «случайный выход того же возраста сделки», 200 розыгрышей, самопроверка (e_stand xctl).
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/e1_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
X=analytics/runs/extrema/e_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
IMG=freqtradeorg/freqtrade:stable_freqai
py() { docker run --rm --network none --memory 1500m --cpus 1 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG "$@"; }
mkdir -p $Z/e1 $Z/e2 && chmod -R 777 $Z/e1 $Z/e2
R1='z=Z1|v=M:e200_4h,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
R2='z=Z1|v=M:e200_4h,rg:off,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
R3='z=Z1|v=M:e200_4h,rg:off,rt:fake,tr:c|tf=4h|sd=S|st=struct|tp=r2|bh=480|lim=0'
# (1) e1
SCRIPT=$X bash $R e1path path --data $D --out $Z/e1 --tag e1 --nodes "$R1;$R2;$R3" --names "R1 (2h, крест);R2 (2h, без креста);R3 (4h, без креста)"
# (2) e2 стенд
py $S gen --set e2 --file $Z/e2/nodes_e2.txt > $Z/e2/gen.log 2>&1
SCRIPT=$S bash $R e2s sweep --data $D --out $Z/e2 --tag e2 --nodes @$Z/e2/nodes_e2.txt --save all
py $S report --out $Z/e2 --tag e2 > /dev/null 2>&1
# (3) e2 контроль (а) — 37 узлов с выходами цикла 5 (опорные пропускаются)
tail -n +4 $Z/e2/nodes_e2.txt > $Z/e2/nodes_e2x.txt
SCRIPT=$X bash $R e2x xctl --data $D --out $Z/e2 --tag e2x --nodes @$Z/e2/nodes_e2x.txt --draws 200 --selfcheck
echo ok > runs/extrema/stand/e1chain.done
