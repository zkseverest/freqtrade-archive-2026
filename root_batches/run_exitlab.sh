#!/usr/bin/env bash
# Лаборатория выходов (VolZone §6): full-period 20220101-, 4 параллельно, детерминированные zip.
set -u
B=/root/freqtrade-ai; BATCH=$1; LIST=$2; RUN=$B/runs/$BATCH; ZDIR=$B/backtest_results/xfc
mkdir -p "$RUN" "$ZDIR"; chmod 777 "$RUN"
run_one() {
  local name=$1; local out=$RUN/$name.txt
  [ -f "$ZDIR/${name}_full.zip" ] && { echo "[skip] $name"; return; }
  local rdir=$ZDIR/_tmp_$name; rm -rf "$rdir"; mkdir -p "$rdir"; chmod 777 "$rdir"
  timeout 1800 docker run --rm --dns 1.1.1.1 --dns 8.8.8.8 --cpus=2 --memory=2g \
    -v $B/strategies_macross:/freqtrade/user_data/strategies_macross \
    -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
    -v $rdir:/freqtrade/user_data/backtest_results \
    freqtrade-ai-freqtrade-freqai:latest backtesting --strategy MACrossBaseline_4h \
    --strategy-path /freqtrade/user_data/strategies_macross \
    --config /freqtrade/user_data/configs/pairs/$name.json \
    --timerange 20220101- --cache none --export trades > "$out" 2>&1
  local z=$(ls $rdir/*.zip 2>/dev/null | head -1)
  if [ -n "$z" ]; then
    mv "$z" "$ZDIR/${name}_full.zip"
    [ -f "${z%.zip}.meta.json" ] && mv "${z%.zip}.meta.json" "$ZDIR/${name}_full.meta.json"
  fi
  rm -rf "$rdir"
  echo "[done] $(date -u +%T) $name" >> $RUN/_progress.log
}
export -f run_one; export B RUN ZDIR
xargs -a "$LIST" -n1 -P4 -I{} bash -c "run_one {}"
echo DONE > "$RUN/done.flag"
