#!/bin/bash
# MACross-2H §27.19.4 — три варианта детектора состояния S (решение пользователя 14.09.2026 «доделай до конца»):
#   ac  H36, обучение на всех барах, калибровка порога по доле флагов СРЕДИ КРЕСТОВ (исправление §27.19.3)
#   cc  H36, обучение только на барах креста, калибровка по крестам
#   h72 H72, обучение на всех барах, калибровка по крестам (признаки отобраны драйвером для H=72)
# Запуск на VPS-2: bash analytics/runs/_zec_state_variants.sh [ac|cc|h72]
set -u
cd /root/freqtrade-ai || exit 1
IMG=freqtrade-ai-freqtrade-freqai:latest
DOCKER="docker run --rm --cpus=2
  -v /root/freqtrade-ai/analytics:/home/dev/trade/analytics
  -v /root/freqtrade-ai/data:/home/dev/trade/user-data-ai/data
  -v /root/freqtrade-ai/configs:/home/dev/trade/user-data-ai/configs
  -e PYTHONPATH=/home/dev/trade/analytics:/home/dev/trade:/home/dev/trade/analytics/runs
  -e MA_CROSS_PRIMARY=5/20/ema -w /home/dev/trade/analytics --entrypoint python"

run_variant() {
  local tag=$1; shift
  echo "########## вариант $tag"
  $DOCKER $IMG runs/_m2h_state_detector.py --pair ZEC --target class_s --tag "$tag" --placebo 3 "$@" 2>&1 |
    grep -v Warning | tee "runs/zec_chop/detector_${tag}.log" |
    grep -E "^===|обучений|^20[0-9][0-9]:|^пороги|^  порог|CSV зап|дерево без" | cut -c1-400
}

case "${1:-all}" in
  ac)  run_variant ac  --horizon 36 --calib cross ;;
  cc)  run_variant cc  --horizon 36 --calib cross --train-on cross --min-class 30 ;;
  h72) run_variant h72 --horizon 72 --calib cross \
         --selected /home/dev/trade/analytics/runs/m2h/zec_state_h72/class_s_selected.json ;;
  all) run_variant ac  --horizon 36 --calib cross
       run_variant cc  --horizon 36 --calib cross --train-on cross --min-class 30 ;;
esac
