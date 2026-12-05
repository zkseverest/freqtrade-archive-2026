#!/usr/bin/env bash
# x3 (бриф §3 x3): плато по стопу / тейку / барьеру + джиттер старта +1 день + контроли (а) / (б) / (в) на 8 кандидатах.
set -uo pipefail
cd /root/freqtrade-ai
D=runs/extrema/stand
mkdir -p $D/x3 && chmod 777 $D/x3
N=analytics/runs/extrema/nodes_x3.txt
bash analytics/runs/extrema/stand_run.sh x3p_gen gen --set x3p --src $N --file $D/x3/nodes_x3p.txt
bash analytics/runs/extrema/stand_run.sh x3p sweep --data runs/grid_m7/data/binance/futures --out $D/x3 --tag x3p --nodes @$D/x3/nodes_x3p.txt
bash analytics/runs/extrema/stand_run.sh x3j sweep --data runs/grid_m7/data/binance/futures --out $D/x3 --tag x3j --nodes @$N --cut_days 1
bash analytics/runs/extrema/stand_run.sh x3b sweep --data runs/grid_m7/data/binance/futures --out $D/x3 --tag x3b --nodes @$N --save all
# дым контролей: 2 пары, 4 розыгрыша — проверка кода и времени
bash analytics/runs/extrema/stand_run.sh x3c_smoke controls --data runs/grid_m7/data/binance/futures --out $D/x3/smoke --tag smoke \
    --nodes @$N --pairs BTC,ZEC --draws 4 --shuffle_draws 4 --workers 2
