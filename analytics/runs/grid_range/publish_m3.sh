#!/bin/bash
# Grid-Range m3 (бриф §10.1(а), §10.3): публикация единых результатов во FreqUI вьюера ВПС2 (только файлы) по карте слияний <map.json>
# (теги → Filename, метка notes). Запуск на ВПС2: bash backtest_results/grid_m3/publish_m3.sh backtest_results/grid_m3/merge_map.json [тег-префикс]
set -u
cd /root/freqtrade-ai
MAP=$1; PFX=${2:-m3_}
python3 - "$MAP" "$PFX" <<'EOF' | while IFS=$'\t' read -r F N; do
import json, sys
for r in json.load(open(sys.argv[1])):
    if r.get("ok") and r["tag"].startswith(sys.argv[2]):
        print(f"{r['filename']}\t{r['notes']}")
EOF
  python3 scripts/publish_to_frequi.py --root /root/freqtrade-ai/backtest_results --notes "$N" backtest_results/grid_m3/$F.zip | tail -1
done
