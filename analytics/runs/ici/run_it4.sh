#!/usr/bin/env bash
# ICI итерация 4 (ВПС2): freqtrade 36 пар для финалистов B2 (режим ema20_50) и B1 (режим off); последовательно, один контейнер.
set -u
cd /root/freqtrade-ai
OUT=runs/ici/ft
free -m | sed -n 2p > $OUT/it4_mem.txt
bash analytics/runs/ici/ft_run.sh f_b2_36 '{"regime":"ema20_50"}' > $OUT/f_b2_36.run.log 2>&1
free -m | sed -n 2p >> $OUT/it4_mem.txt
bash analytics/runs/ici/ft_run.sh f_b1_36 '{"regime":"off"}' > $OUT/f_b1_36.run.log 2>&1
echo ok > $OUT/it4.done
