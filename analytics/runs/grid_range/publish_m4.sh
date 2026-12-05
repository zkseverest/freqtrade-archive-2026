#!/bin/bash
# Grid-Range m4 (бриф §12.5): публикация единых прогонов во FreqUI вьюера ВПС2 (только файлы) по списку <tsv> «тег<TAB>метка notes»; zip — backtest_results/grid_m4/<тег>.zip.
# Запуск на ВПС2: bash backtest_results/grid_m4/publish_m4.sh backtest_results/grid_m4/publish_list.tsv
set -u
cd /root/freqtrade-ai
while IFS=$'\t' read -r T N; do
  [ -z "$T" ] && continue
  echo "$T :: $(python3 scripts/publish_to_frequi.py --root /root/freqtrade-ai/backtest_results --notes "$N" backtest_results/grid_m4/$T.zip | tail -1)"
done < "$1"
