#!/bin/bash
# Сверка live↔bt 05.10.2026 (агент 07): бэктест каждого dry-бота на копии его кода/конфига. 3 дорожки (ВПС2 без свопа + прод FitCoach).
set -u
B=/root/freqtrade-ai; A=$B/audit1005; CUST=freqtrade-ai-freqtrade-freqai:latest; STAB=freqtradeorg/freqtrade:stable_freqai
cd $A || exit 1
while [ ! -f dl.done ]; do sleep 20; done
python3 gen.py > gen.log 2>&1 || { echo "gen FAIL"; cat gen.log; exit 1; }
mkdir -p $B/models && chmod 777 $B/models
log() { echo "[$(date -u +%d.%m\ %H:%M:%S)] $*" >> $A/run.log; }
run_bot() {
  local n=$1 d=$A/bot$1 img=$CUST mem=2g strat extra=() fa=() detail=(--timeframe-detail 1h)
  strat=$(python3 -c "import json;print(json.load(open('$d/config_live.json')).get('strategy') or '')")
  case $n in
    21) strat=PPRFreqAI_1h_ATR_v23_dtfl;; 22) strat=PPRFreqAI_TC_FSX_h20;;
    25|27|28|29|30|31|32) strat=MACrossFreqAI_4h;; 26|33) strat=MACrossBaseline_4h;;
    34|35) strat=MACrossBaseline_2h;; 36|37|38|39|40) strat=MACrossFreqAI_2h;; 41) strat=MRRangeBaseline;;
  esac
  case $n in
    21|22) img=$STAB; mem=3g; detail=()
           extra=(-v $d/freqaimodels/XGBoostRegressorMultiTarget.py:/freqtrade/freqtrade/freqai/prediction_models/XGBoostRegressorMultiTarget.py:ro)
           fa=(--freqaimodel XGBoostRegressorMultiTarget);;
    25|27|28|29|30|31|32)
           extra=(-v $d/freqaimodels/XGBoostMultiMACross.py:/freqtrade/freqtrade/freqai/prediction_models/XGBoostMultiMACross.py:ro)
           fa=(--freqaimodel XGBoostMultiMACross);;
    36|37|38|39|40)
           extra=(-v $d/freqaimodels:/freqtrade/user_data/freqaimodels)
           fa=(--freqaimodel-path /freqtrade/user_data/freqaimodels --freqaimodel XGBoostMultiMACross);;
    41) mem=3g; extra=(-v $d/analytics:/freqtrade/analytics -e PYTHONPATH=/freqtrade);;
  esac
  [ -d $d/configs ] && extra+=(-v $d/configs:/freqtrade/user_data/configs:ro)
  rm -rf $B/models/a1005_bot$n $d/results; mkdir -p $d/results; chmod 777 $d/results
  local tr; tr=$(python3 -c "import json;print(json.load(open('$d/cfg_bt.json'))['timerange'])")
  log "bot$n start $strat $tr img=${img##*/}"
  timeout 7200 docker run --rm --dns 1.1.1.1 --cpus=2 --memory=$mem --memory-swap=$mem \
    -v $B/data:/freqtrade/user_data/data -v $B/models:/freqtrade/user_data/models \
    -v $d/strategies:/freqtrade/user_data/strategies -v $d/cfg_bt.json:/freqtrade/user_data/cfg_bt.json:ro \
    -v $d/results:/freqtrade/user_data/backtest_results "${extra[@]}" \
    $img backtesting --config /freqtrade/user_data/cfg_bt.json --strategy $strat "${fa[@]}" \
      --timerange $tr --export trades --cache none "${detail[@]}" > $d/bt.log 2>&1
  local rc=$?
  log "bot$n exit=$rc $(grep -E 'Total/Daily Avg Trades|Absolute profit' $d/bt.log | head -2 | tr -s ' ' | tr '\n' ' ') zip=$(ls $d/results/*.zip 2>/dev/null | wc -l)"
}
log "=== run start"
( for n in 21 26 33 34 35 41; do run_bot $n; done ) &
( for n in 22 36 37 38 39 40; do run_bot $n; done ) &
( for n in 25 27 28 29 30 31 32; do run_bot $n; done ) &
wait
log "=== ALL DONE"; touch $A/run.done
