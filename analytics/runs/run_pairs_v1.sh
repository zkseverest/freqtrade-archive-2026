#!/usr/bin/env bash
# Раннер этапа V1 мульти-парного исследования MACross (23 пары × 3 креста, без ML).
# Журнал: user-data-ai/strategies/MACross_MultiPair_Research.md §2 V1, §5.0.
# Локальный запуск (решение пользователя 2026-08-18: V1–V2 локально, money — VPS-2).
#
# Идемпотентность: конфиг пропускается, если в логе уже есть "TOTAL" (сводка бэктеста).
# 2 воркера (свободной RAM ~2GB, лимит контейнера 2g). Прямой docker run (Ч2 §3.2 п.3),
# БЕЗ --user (Ч2 §3.2 п.4).
set -u

CFG_DIR=/home/dev/trade/user-data-ai/configs/pairs/v1
LOG_DIR=/home/dev/trade/analytics/runs/macross_pairs_v1
IMG=user-data-ai-freqtrade-freqai:latest
WORKERS=${WORKERS:-2}

mkdir -p "$LOG_DIR"

run_one() {
    local cfg="$1"
    local name
    name=$(basename "$cfg" .json)
    local log="$LOG_DIR/${name}.txt"
    if [ -f "$log" ] && grep -q "TOTAL" "$log"; then
        echo "[skip] $name"
        return 0
    fi
    echo "[run ] $name"
    docker run --rm --memory=2g \
        -v /home/dev/trade/user-data-ai:/freqtrade/user_data \
        "$IMG" backtesting \
        --config "/freqtrade/user_data/configs/pairs/v1/${name}.json" \
        --strategy MACrossBaseline_4h \
        --strategy-path /freqtrade/user_data/strategies_macross \
        --timerange 20230101- \
        --cache none \
        --export trades \
        --export-filename "/freqtrade/user_data/backtest_results/pairs_v1/${name}.json" \
        > "$log" 2>&1
    local rc=$?
    if [ $rc -ne 0 ]; then
        echo "[FAIL] $name rc=$rc (лог: $log)"
    else
        echo "[done] $name"
    fi
}

export -f run_one
export CFG_DIR LOG_DIR IMG

ls "$CFG_DIR"/*.json | xargs -n1 -P "$WORKERS" -I{} bash -c 'run_one "$@"' _ {}
echo "V1 батч завершён: $(grep -l TOTAL "$LOG_DIR"/*.txt 2>/dev/null | wc -l) логов со сводкой из $(ls "$CFG_DIR"/*.json | wc -l)"
