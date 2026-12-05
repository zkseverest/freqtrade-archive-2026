#!/usr/bin/env bash
# Extrema_Swing цикл 5 — Итерация 0 (e0), часть 2 — ПОСЛЕ флага runs/extrema/dl/swap.done: регрессия стенда на 36 парах —
# 84 узла z1 цикла 3 (runs/extrema/z/z2/nodes_z1r.json) + R2 (w0/nodes_w0s.json) + R3 (w2/nodes_w2.json): метрики узлов целиком
# (json, sort_keys) против JSON циклов 3–4. Подмена 2h-файлов монитором не понадобилась (данные Binance = старым) → ожидание Δ = 0.
# Запуск на ВПС2 из /root/freqtrade-ai: nohup bash analytics/runs/extrema/e0b_chain.sh > /dev/null 2>&1 < /dev/null &
set -uo pipefail
cd /root/freqtrade-ai
R=analytics/runs/extrema/stand_run.sh
S=analytics/runs/extrema/z_stand.py
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
E=$Z/e0
IMG=freqtradeorg/freqtrade:stable_freqai
py() { docker run --rm --network none --memory 1500m --cpus 1 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG "$@"; }
mkdir -p $E/reg36 && chmod -R 777 $E
SCRIPT=$S bash $R e0reg36 sweep --data $D --out $E/reg36 --tag reg36 --nodes @$E/reg/nodes_reg.txt
py -c "
import json
ref={}
for f in ('$Z/z2/nodes_z1r.json','$Z/w0/nodes_w0s.json','$Z/w2/nodes_w2.json'):
    ref.update(json.load(open(f)))
b=json.load(open('$E/reg36/nodes_reg36.json'))
bad=[k for k in b if json.dumps(ref[k],sort_keys=True)!=json.dumps(b[k],sort_keys=True)]
print('узлов',len(b),'расхождений',len(bad)); print([k[:90] for k in bad[:5]])
for k in bad[:3]:
    a,c=ref[k],b[k]
    print(k[:90],[(x,a.get(x),c.get(x)) for x in ('usdt_per_year','is_pf','dd_k2_is','is_n') if a.get(x)!=c.get(x)])" > $E/reg36/regress.txt 2>&1
echo ok > runs/extrema/stand/e0b.done
