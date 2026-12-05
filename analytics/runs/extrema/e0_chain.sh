#!/usr/bin/env bash
# Extrema_Swing цикл 5 — Итерация 0 (e0, бриф `agent/factory/briefs/Extrema_Swing_v5_2026-10.md` §3), часть 1 — ДО флага swap.done
# (на старых данных разрешены только код и приёмка BTC + ZEC):
#   (1) e_check.py: супертренд побарно, причинность правил выхода / уровней E2 / супертренда (4 обрезки), пошаговое исполнение 28 узлов
#       с новыми выходами (каждый тип ≥ 2 узла, частичный, составной) против z_stand.run_node;
#   (2) регрессия кода на BTC + ZEC: 84 узла z1 цикла 3 + R2 / R3 — пара × год BTC / ZEC бит-в-бит с JSON циклов 3–4;
#   (3) e1 «путь сделки» на BTC + ZEC (проверка кода e_stand path).
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/e0_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
E=$Z/e0
IMG=freqtradeorg/freqtrade:stable_freqai
py() { docker run --rm --network none --memory 1500m --cpus 1 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG "$@"; }
mkdir -p $E/chk $E/reg $E/path && chmod -R 777 $E
R1='z=Z1|v=M:e200_4h,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
R2='z=Z1|v=M:e200_4h,rg:off,rt:fake|tf=2h|sd=S|st=struct|tp=r2|bh=480|lim=0'
R3='z=Z1|v=M:e200_4h,rg:off,rt:fake,tr:c|tf=4h|sd=S|st=struct|tp=r2|bh=480|lim=0'
# (1) приёмка механики
SCRIPT=analytics/runs/extrema/e_check.py bash $R e0chk --data $D --out $E/chk --parts st,causal,exec
# (2) регрессия кода, BTC + ZEC
cp $Z/z2/nodes_z1all.txt $E/reg/nodes_reg.txt && printf '%s\n%s\n' "$R2" "$R3" >> $E/reg/nodes_reg.txt
SCRIPT=$S bash $R e0reg sweep --data $D --out $E/reg --tag reg2p --nodes @$E/reg/nodes_reg.txt --pairs BTC,ZEC
py -c "
import json
ref={}
for f in ('$Z/z2/nodes_z1r.json','$Z/w0/nodes_w0s.json','$Z/w2/nodes_w2.json'):
    ref.update(json.load(open(f)))
b=json.load(open('$E/reg/nodes_reg2p.json'))
bad,n=[],0
for k,m in b.items():
    py=ref[k]['pair_year']; my=m.get('pair_year',{})
    for key in [x for x in py if x.split('|')[0] in ('BTC','ZEC')]+[x for x in my]:
        n+=1
        if py.get(key)!=my.get(key): bad.append((k[:70],key,py.get(key),my.get(key)))
print('узлов',len(b),'ячеек пара×год',n,'расхождений',len(bad)); print(bad[:10])" > $E/reg/regress.txt 2>&1
# (3) e1 путь сделки — проверка кода на BTC + ZEC
SCRIPT=analytics/runs/extrema/e_stand.py bash $R e0path path --data $D --out $E/path --tag e1smoke --nodes "$R1;$R2;$R3" --names "R1;R2;R3" --pairs BTC,ZEC
echo ok > runs/extrema/stand/e0a.done
