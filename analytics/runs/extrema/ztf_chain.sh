#!/usr/bin/env bash
# Extrema_Swing цикл 3 — ось ТФ входа (решение пользователя 23.10): z0 события Z1–Z7 и Z1 в деньги (z1tf, 14 узлов) на ТФ $1.
# С ключом REG=1 сначала регрессия после правок кода: z0 2h (events.csv / placebo.csv = runs/extrema/z/z0) и 84 узла z1 (= nodes_z1r.json).
# Запуск на ВПС2 из /root/freqtrade-ai: REG=1 nohup bash analytics/runs/extrema/ztf_chain.sh 1h > /dev/null 2>&1 &
set -uo pipefail
cd /root/freqtrade-ai
TF=$1
R=analytics/runs/extrema/stand_run.sh
D=runs/grid_m7/data/binance/futures
Z=runs/extrema/z
IMG=freqtradeorg/freqtrade:stable_freqai
py() { docker run --rm --network none --memory 800m --cpus 1 --entrypoint python3 -v /root/freqtrade-ai:/w -w /w $IMG "$@"; }
if [[ "${REG:-0}" == "1" ]]; then
  mkdir -p $Z/reg && chmod 777 $Z/reg
  SCRIPT=analytics/runs/extrema/z_events.py bash $R zreg0 run --data $D --out $Z/reg/z0
  SCRIPT=analytics/runs/extrema/z_stand.py bash $R zreg1 sweep --data $D --out $Z/reg --tag z1reg --nodes @$Z/z2/nodes_z1all.txt
  {
    md5sum $Z/z0/events.csv $Z/reg/z0/events.csv $Z/z0/placebo.csv $Z/reg/z0/placebo.csv
    py -c "
import json
a=json.load(open('$Z/z2/nodes_z1r.json')); b=json.load(open('$Z/reg/nodes_z1reg.json'))
bad=[k for k in a if json.dumps(a[k],sort_keys=True)!=json.dumps(b.get(k),sort_keys=True)]
print('z1 узлов', len(a), len(b), 'расхождений', len(bad), bad[:3])"
  } > $Z/reg/regress.txt 2>&1
fi
O0=$Z/z0_$TF; O1=$Z/z1tf_$TF
mkdir -p $O0 $O1 && chmod 777 $O0 $O1
SCRIPT=analytics/runs/extrema/z_events.py bash $R z0_$TF run --data $D --out $O0 --tf $TF
py analytics/runs/extrema/z_events.py summary --out $O0 > /dev/null 2>&1
py analytics/runs/extrema/z_stand.py gen --set z1tf --tf $TF --file $O1/nodes_z1tf.txt
SCRIPT=analytics/runs/extrema/z_stand.py bash $R z1tf_$TF sweep --data $D --out $O1 --tag z1tf --nodes @$O1/nodes_z1tf.txt
py analytics/runs/extrema/z_stand.py report --out $O1 --tag z1tf > /dev/null 2>&1
echo ok > runs/extrema/stand/ztf_$TF.done
