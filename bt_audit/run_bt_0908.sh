#!/bin/bash
# Сверочные бэктесты bt-vs-live для bot23 (Ichimoku ETH 1h) и bot24 (Ichimoku SOL 1h).
# Период 01.08–08.09.2026. Паритет каденции: bot23 bpd=2 (live_retrain 48ч до 03.09),
# bot24 bpd=14 (live_retrain 336ч). Образ = точный digest локального stable_freqai (2026.4).
# Последовательно, лимит памяти 3g (VPS-2 делит ресурсы с другими прогонами).
IMG=ft_stable_freqai_777:latest
H=/root/freqtrade-ai
C=/freqtrade/user_data
mkdir -p $H/bt_audit/models
chown -R 1000:1000 $H/bt_audit
run() {
  b=$1; strat=$2; model=$3; tr=$4
  echo "=== bot$b START $(date -u +%H:%M:%S) ==="
  mkdir -p $H/bt_audit/bot$b/results; chown 1000:1000 $H/bt_audit/bot$b/results  # предсказания из models/ переиспользуются (детерминизм seed 42)
  docker run --rm --memory 3g --memory-swap 3g --cpus 4 \
    -v $H/data:$C/data \
    -v $H/bt_audit:$C/bt_audit \
    -v $H/bt_audit/models:$C/models -v $H/bt_audit/bot$b/results:$C/backtest_results \
    $IMG backtesting \
    --config $C/bt_audit/bot$b/cfg_bt.json \
    --strategy $strat --strategy-path $C/bt_audit/bot$b/strategies \
    --freqaimodel $model --freqaimodel-path $C/bt_audit/bot$b/freqaimodels \
    --timerange $tr --export trades \
    --cache none \
    > $H/bt_audit/bot$b/run.log 2>&1
  echo "=== bot$b EXIT=$? $(date -u +%H:%M:%S) ==="
}
run 23 IchimokuFreqAI_1h_ETH CascadeIchimokuXGB 20260801-20260908
run 24 IchimokuSOL XGBoostRegressorSOLUniq 20260801-20260908
echo "ALL DONE $(date -u +%H:%M:%S)"
