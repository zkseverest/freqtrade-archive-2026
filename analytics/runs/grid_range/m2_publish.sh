#!/bin/bash
# Grid-Range m2 (бриф §9.1 п. 6): публикация частей узлов m2 во FreqUI вьюера ВПС2 (только файлы): ВПС3 → ВПС1 (scratch) → ВПС2 backtest_results/grid_m2/
# → publish_to_frequi.py --notes «Grid m2 №k <узел словами> [носитель · гейт] · часть i/3 (12 пар)». Вывод — таблица Filename (метка времени) в лог.
#   bash analytics/runs/grid_range/m2_publish.sh <scratch_dir> <№> [<№> …]          (запуск на ВПС1)
set -u
S=$1; shift
NODES=/home/dev/trade/analytics/runs/grid_range/out/m2/m2_ft_nodes.json
mkdir -p $S
for n in "$@"; do
  T=m2_n$(printf %02d $n)
  W=$(python3 -c "import json,sys; r=[x for x in json.load(open('$NODES')) if x['num']==$n][0]; print(r['words'] + ' [' + r['tag'].replace('|', ' · ') + ']')")
  for k in 1 2 3; do
    scp -q vps3:/home/dev/research/grid_range/backtest_results/grid/${T}_p$k.zip $S/
    scp -q $S/${T}_p$k.zip root@212.8.229.89:/root/freqtrade-ai/backtest_results/grid_m2/
    ssh root@212.8.229.89 "cd /root/freqtrade-ai && python3 scripts/publish_to_frequi.py --root /root/freqtrade-ai/backtest_results --notes 'Grid m2 №$n $W · часть $k/3 (12 пар)' backtest_results/grid_m2/${T}_p$k.zip" | tail -1
  done
done
