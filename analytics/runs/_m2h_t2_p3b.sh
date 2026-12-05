#!/bin/bash
# Бриф MACross2h_Pairs_Tier2, ступень B, фаза 3 — сочетания D / E (`t2p3b`): лаборатории недостающих меток (tp36 / slf<H> / to24, по рангу соло `t2p3`)
# → батч `_m2h_t2_batch.sh t2p3b p3b p3` с теми же парами. Паритет: новые метки на горизонтах, уже проверенных в `t2p2` (все горизонты пары).
#   $1… = пары ступени B. Флаги runs/t2p3b_fl.done, затем runs/t2p3b.done (раннер батча). Лог runs/t2p3b.log.
# Запуск: cd /root/freqtrade-ai; setsid nohup bash runs/_m2h_t2_p3b.sh AAVE ADA … > runs/t2p3b.nohup 2>&1 < /dev/null &
set -u
cd /root/freqtrade-ai || exit 1
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
LOG=runs/t2p3b.log
log() { echo "[$(date -u +%d.%m\ %H:%M:%S)] $*" | tee -a "$LOG"; }
PAIRS="$*"
mkdir -p runs/t2p3b_fl
chmod -R a+rwX analytics/runs/m2h/t2 analytics/feature_lab/configs analytics/runs/feature_lab configs/pairs/m2h 2>/dev/null
GEN="docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG /freqtrade/analytics/runs/_m2h_t2_gen.py"
LAB="docker run --rm --cpus=2 -v $B/analytics:/home/dev/trade/analytics -v $B/data:/home/dev/trade/user-data-ai/data -v $B/configs:/home/dev/trade/user-data-ai/configs -e PYTHONPATH=/home/dev/trade/analytics:/home/dev/trade:/home/dev/trade/analytics/runs -w /home/dev/trade/analytics"
log "=== t2p3b: лаборатории недостающих меток D / E (пары: $PAIRS) ==="
$GEN --mode p3b --need --pairs $PAIRS --write 2>&1 | grep -v Warning | tee -a "$LOG"
fl_one () {
  local yaml="$1" cross="$2" nm; nm=$(basename "$yaml" .yaml)
  ls analytics/runs/feature_lab/*_${nm}/selected_features.yaml >/dev/null 2>&1 && return
  $LAB -e MA_CROSS_PRIMARY="$cross" --entrypoint bash $IMG -c "pip install --user -q seaborn >/dev/null 2>&1; python -m feature_lab.cli run --config $yaml" \
    > "runs/t2p3b_fl/fl_${nm}.log" 2>&1 || log "FL $nm ОШИБКА"
  ls analytics/runs/feature_lab/*_${nm}/selected_features.yaml >/dev/null 2>&1 && log "FL $nm: набор готов" || log "FL $nm: НЕТ набора"
}
while IFS=$'\t' read -r pair yaml cross; do
  [ -z "$pair" ] && continue
  while [ "$(jobs -rp | wc -l)" -ge 3 ]; do sleep 5; done
  fl_one "$yaml" "$cross" &
done < analytics/runs/m2h/t2/fl/fl_t2p3b.tsv
wait
touch runs/t2p3b_fl.done
log "=== t2p3b: лаборатории завершены → батч ==="
GEN_ARGS="--pairs $PAIRS" bash runs/_m2h_t2_batch.sh t2p3b p3b p3
