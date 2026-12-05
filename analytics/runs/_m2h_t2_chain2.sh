#!/bin/bash
# v2 (09.10.2026 08:30, бриф §13.2): комбо стартуют только после runs/t2bx.done (добор «выходы на базе без ML»).
# Бриф MACross2h_Pairs_Tier2 §12 / §12.1 (09.10.2026) — цепочка без простоя между батчами ступени B:
#   ждёт runs/t2p4all.done (оси фазы 4) → комбо `t2p4c` (основной движок, WORKERS 5) → `t2p4cx` (расширенный, WORKERS 5; пустая очередь — пропуск)
#   → фаза 5: YAML hold-out (`--mode p5fl`), лаборатории 2 параллельно ‖ база с теми же слоями `t2p5b` (базовый движок, WORKERS 7)
#   → hold-out ML `t2p5h` (WORKERS 5) → флаг runs/t2chain.done. Правила комбо и объектов фазы 5 — предрегистрация журнала §9 (09.10 02:50, 04:12).
# Запуск: cd /root/freqtrade-ai; setsid nohup bash runs/_m2h_t2_chain.sh AAVE ADA … > runs/t2chain.nohup 2>&1 < /dev/null &
set -u
cd /root/freqtrade-ai || exit 1
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
PAIRS="$*"
LOG=runs/t2chain.log
log() { echo "[$(date -u +%d.%m\ %H:%M:%S)] $*" | tee -a "$LOG"; }
GEN="docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG /freqtrade/analytics/runs/_m2h_t2_gen.py"
LAB="docker run --rm --cpus=2 -v $B/analytics:/home/dev/trade/analytics -v $B/data:/home/dev/trade/user-data-ai/data -v $B/configs:/home/dev/trade/user-data-ai/configs -e PYTHONPATH=/home/dev/trade/analytics:/home/dev/trade:/home/dev/trade/analytics/runs -w /home/dev/trade/analytics"
log "=== t2chain: ожидание осей фазы 4 и добора t2bx (runs/t2p4all.done + runs/t2bx.done, бриф §13.2); пары: $PAIRS ==="
until [ -f runs/t2p4all.done ] && [ -f runs/t2bx.done ]; do sleep 120; done   # бриф §13.2: комбо — только после t2bx.done
log "оси и t2bx готовы → комбо"
GEN_ARGS="--pairs $PAIRS" WORKERS=5 bash runs/_m2h_t2_batch3.sh t2p4c p4c p4
ORCH=orchestrator_m2h_t2x.sh WORKERS=5 bash runs/_m2h_t2_batch3.sh t2p4cx - p4
log "комбо готовы → фаза 5: hold-out лаборатории ‖ база с теми же слоями"
mkdir -p runs/t2p5_fl
chmod -R a+rwX analytics/runs/m2h/t2 analytics/feature_lab/configs analytics/runs/feature_lab configs/pairs/m2h 2>/dev/null
$GEN --mode p5fl --pairs $PAIRS --write 2>&1 | grep -v Warning | tee -a "$LOG"
fl_one () {
  local yaml="$1" cross="$2" nm; nm=$(basename "$yaml" .yaml)
  ls analytics/runs/feature_lab/*_${nm}/selected_features.yaml >/dev/null 2>&1 && return
  $LAB -e MA_CROSS_PRIMARY="$cross" --entrypoint bash $IMG -c "pip install --user -q seaborn >/dev/null 2>&1; python -m feature_lab.cli run --config $yaml" \
    > "runs/t2p5_fl/fl_${nm}.log" 2>&1 || log "FL $nm ОШИБКА"
  ls analytics/runs/feature_lab/*_${nm}/selected_features.yaml >/dev/null 2>&1 || log "FL $nm: НЕТ набора"
}
(
  while IFS=$'\t' read -r pair yaml cross; do
    [ -z "$pair" ] && continue
    while [ "$(jobs -rp | wc -l)" -ge 2 ]; do sleep 5; done
    fl_one "$yaml" "$cross" &
  done < analytics/runs/m2h/t2/fl/fl_t2p5.tsv
  wait
  touch runs/t2p5fl.done
) &
FLPID=$!
GEN_ARGS="--pairs $PAIRS" WORKERS=7 bash runs/_m2h_t2_batch3.sh t2p5b p5b p5
wait $FLPID
log "hold-out лаборатории: $(ls runs/t2p5_fl/*.log 2>/dev/null | wc -l) логов; ошибок $(grep -c 'ОШИБКА\|НЕТ набора' $LOG)"
GEN_ARGS="--pairs $PAIRS" WORKERS=5 bash runs/_m2h_t2_batch3.sh t2p5h p5h p5
log "=== t2chain: завершено ==="
touch runs/t2chain.done
