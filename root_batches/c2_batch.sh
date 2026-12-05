#!/bin/bash
# ЭКСПЕРИМЕНТ C-2 — ярус 2 таргетов линии MACross. Событийный режим, окно с 2022, пер-годовой IC.
set -u
RUN=/root/freqtrade-ai/runs/macross_C2
mkdir -p $RUN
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

run_one regime_persist_h24 regime_persistence '{"horizon":24,"ema_fast":10,"ema_slow":50}' &
run_one future_chop_h24    future_chop        '{"horizon":24}' &
run_one sign_flip_h24      sign_flip_rate     '{"horizon":24}' &
run_one fwd_efficiency_h24 forward_efficiency '{"horizon":24}' &
run_one excursion_mae_h24  excursion_atr      '{"horizon":24,"mode":"mae"}' &
run_one excursion_mfe_h24  excursion_atr      '{"horizon":24,"mode":"mfe"}' &
run_one time_to_tp_h24     time_to_tp         '{"horizon":24,"TP_K":3.0}' &
wait
echo BATCH_DONE > $RUN/done.flag
