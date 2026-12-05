#!/bin/bash
# J3: свип пары × базовый ТФ × периоды, дефолты C# (ветка JKS, бриф §1)
# 5 пар × 3 ТФ × 5 периодов = 75 прогонов, 3 воркера по модулю индекса комбинации
set -u
B=/root/freqtrade-ai
RUN=$B/runs/jks3b; mkdir -p $RUN; chmod 777 $RUN

COMBOS=()
for P in BTC ETH SOL XLM XRP; do
  for TF in 15m 30m 1h; do
    COMBOS+=("$P $TF")
  done
done

run_combo () {
  local P=$1 TF=$2
  for yr in 2022 2023 2024 2025 2026; do
    tr="${yr}0101-$((yr+1))0101"; [ $yr = 2026 ] && tr="20260101-20260701"
    local tag="jks3b_${P}_${TF}_${yr}"
    local rdir=$RUN/_tmp_${P}_${TF}_${yr}; rm -rf $rdir; mkdir -p $rdir; chmod 777 $rdir
    timeout 1800 docker run --rm --cpus=2 --memory=2g \
      -v $B/strategies_jks:/freqtrade/user_data/strategies_jks \
      -v $B/configs/jks:/freqtrade/user_data/configs/jks \
      -v $B/data:/freqtrade/user_data/data \
      -v $rdir:/freqtrade/user_data/backtest_results \
      freqtrade-ai-freqtrade-freqai:latest backtesting --strategy JKSLevels_15m \
      --strategy-path /freqtrade/user_data/strategies_jks \
      --config /freqtrade/user_data/configs/jks/${P}_${TF}.json \
      --timerange $tr --cache none --enable-protections \
      --export trades > $RUN/${tag}.txt 2>&1
    local z=$(ls $rdir/*.zip 2>/dev/null | head -1)
    [ -n "$z" ] && mv "$z" $RUN/${tag}.zip
    rm -rf $rdir
    echo "[$(date -u +%T)] $tag" >> $RUN/_progress.log
  done
}

for w in 0 1 2; do
  (
    for i in "${!COMBOS[@]}"; do
      [ $((i % 3)) -ne $w ] && continue
      run_combo ${COMBOS[$i]}
    done
  ) &
done
wait
touch $RUN/done.flag
