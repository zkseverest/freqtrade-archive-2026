#!/bin/bash
# ЭКСПЕРИМЕНТ C-3 — ярус 3: пересмотр АРХИВНЫХ таргетов условно на барах креста.
# Основание пересмотра: архивные вердикты получены на БЕЗУСЛОВНОМ скрине (все бары).
# Здесь оценка только на барах пересечения — другая выборка, другой вопрос.
set -u
RUN=/root/freqtrade-ai/runs/macross_C3
mkdir -p $RUN && chmod 777 $RUN
IMG=freqtrade-ai-freqtrade-freqai:latest

run_one () {
  docker run --rm --cpus=1 \
    -v /root/freqtrade-ai/analytics:/work/analytics \
    -v /root/freqtrade-ai/data:/data \
    -v $RUN:/out \
    -e PYTHONPATH=/work -e MA_GEOM_NORM=domain \
    -e MACROSS_DATA=/data/binance/futures/ETH_USDT_USDT-4h-futures.feather \
    -w /work/analytics --entrypoint python3 $IMG \
    -m target_lab._macross_eventlab \
      --regime events --is-start 2022-01-01 \
      --targets "$2" --params "$3" --out /out/$1.json \
    > $RUN/$1.log 2>&1
  echo "DONE $1"
}

run_one dual_barrier_h24  dual_barrier_atr_norm '{"horizon":24,"mode":"profit"}' &
run_one triple_barrier_h24 triple_barrier       '{"horizon":24,"TP_K":2.0}' &
run_one atr_hit21_h24     atr_hit_21            '{"horizon":24,"TP_K":3.0,"SL_K":1.5}' &
run_one ema_gap_rev_h24   ema_gap_revert        '{"horizon":24,"ema_period":50}' &
run_one path_asym_h24     path_asymmetry        '{"horizon":24}' &
run_one mae_revert_h24    mae_before_revert     '{"horizon":24,"ema_period":50}' &
wait
echo BATCH_DONE > $RUN/done.flag
