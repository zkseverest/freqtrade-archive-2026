#!/bin/bash
# ЭКСПЕРИМЕНТ D-1 — матрица M3b: нужна ли доменная нормировка признаков (цель Ц1).
# 4 режима обработки × 2 набора признаков. Всё остальное зафиксировано.
set -u
RUN=/root/freqtrade-ai/runs/macross_D1
mkdir -p $RUN && chmod 777 $RUN
IMG=freqtrade-ai-freqtrade-freqai:latest

run_one () {  # $1 имя  $2 режим нормировки  $3 ступень (пусто = все 129)
  local LAD=""
  [ -n "$3" ] && LAD="--ladder $3"
  docker run --rm --cpus=1 \
    -v /root/freqtrade-ai/analytics:/work/analytics \
    -v /root/freqtrade-ai/data:/data \
    -v $RUN:/out \
    -e PYTHONPATH=/work -e MA_GEOM_NORM=$2 \
    -e MACROSS_DATA=/data/binance/futures/ETH_USDT_USDT-4h-futures.feather \
    -w /work/analytics --entrypoint python3 $IMG \
    -m target_lab._macross_eventlab \
      --regime events --is-start 2022-01-01 $LAD \
      --targets ma_cross_outcome --params '{"horizon":24}' --out /out/$1.json \
    > $RUN/$1.log 2>&1
  echo "DONE $1"
}

run_one F3_raw     raw     F3 &
run_one F3_domain  domain  F3 &
run_one F3_rank    rank    F3 &
run_one F3_zscore  zscore  F3 &
run_one all_raw    raw     "" &
run_one all_domain domain  "" &
run_one all_rank   rank    "" &
run_one all_zscore zscore  "" &
wait
echo BATCH_DONE > $RUN/done.flag
