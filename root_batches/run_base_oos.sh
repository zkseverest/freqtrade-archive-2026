#!/bin/bash
# База trailc1 (детерминированная, MACrossBaseline_4h, без FreqAI) на OOS-периодах P1/P2 —
# референс для чтения Итерации 4 (фабрика XLM). Запуск: setsid nohup bash run_base_oos.sh > runs/xfc4b_nohup.log 2>&1 &
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
RUN=$B/runs/xfc4b
ZDIR=$B/backtest_results/xfc
mkdir -p $RUN && chmod 777 $RUN
for item in 2021:20210201-20220101 2022:20220101-20230101; do
  y=${item%%:*}; tr=${item#*:}
  rdir=$ZDIR/_tmp_base_$y
  rm -rf "$rdir"; mkdir -p "$rdir"; chmod 777 "$rdir"
  timeout 1800 docker run --rm --dns 1.1.1.1 --dns 8.8.8.8 --cpus=2 --memory=2g \
    -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
    -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
    -v $rdir:/freqtrade/user_data/backtest_results \
    $IMG backtesting --strategy MACrossBaseline_4h \
      --strategy-path /freqtrade/user_data/strategies_macross \
      --config /freqtrade/user_data/configs/pairs/xfc0_base_trailc1.json \
      --timerange $tr --cache none > $RUN/xfc0_base_trailc1_$y.txt 2>&1
  z=$(ls $rdir/*.zip 2>/dev/null | head -1)
  if [ -n "$z" ]; then
    mv "$z" $ZDIR/xfc0_base_trailc1_$y.zip
    [ -f "${z%.zip}.meta.json" ] && mv "${z%.zip}.meta.json" $ZDIR/xfc0_base_trailc1_$y.meta.json
  else
    echo "нет zip: base $y" >> $RUN/_progress.log
  fi
  rm -rf "$rdir"
  echo "[$(date -u +%T)] base $y done" >> $RUN/_progress.log
done
echo BATCH_DONE > $RUN/done.flag
