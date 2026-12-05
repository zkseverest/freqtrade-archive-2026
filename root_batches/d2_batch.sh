#!/bin/bash
# ЭКСПЕРИМЕНТ D-2 — матрица M3c: ablation по блокам признаков (вторая половина цели Ц1).
# Базовый набор — полные 129 признаков. Каждая ячейка убирает ОДИН смысловой блок.
set -u
RUN=/root/freqtrade-ai/runs/macross_D2
mkdir -p $RUN && chmod 777 $RUN
IMG=freqtrade-ai-freqtrade-freqai:latest

run_one () {  # $1 имя  $2 блок ("" = базовый прогон без ablation)
  local ABL=""
  [ -n "$2" ] && ABL="--ablate $2"
  docker run --rm --cpus=1 \
    -v /root/freqtrade-ai/analytics:/work/analytics \
    -v /root/freqtrade-ai/data:/data \
    -v $RUN:/out \
    -e PYTHONPATH=/work -e MA_GEOM_NORM=domain \
    -e MACROSS_DATA=/data/binance/futures/ETH_USDT_USDT-4h-futures.feather \
    -w /work/analytics --entrypoint python3 $IMG \
    -m target_lab._macross_eventlab \
      --regime events --is-start 2022-01-01 $ABL \
      --targets ma_cross_outcome --params '{"horizon":24}' --out /out/$1.json \
    > $RUN/$1.log 2>&1
  echo "DONE $1"
}

run_one base "" &
for B in px dist slope event history ribbon adx vol cusum levels; do
  run_one no_$B $B &
done
wait
echo BATCH_DONE > $RUN/done.flag
