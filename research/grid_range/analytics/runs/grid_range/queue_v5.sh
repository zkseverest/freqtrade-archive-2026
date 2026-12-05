#!/bin/bash
# Grid-Range V5: очередь пре-зарегистрированных узлов (журнал §3 «План прогонов V5–V6») на 36 парах, IS 2022–2025, части по 12 пар.
#   nohup bash runs/queue_v5.sh > runs/queue_v5.log 2>&1 &
# Перезапускаемо: готовые части пропускаются (run_chunks.sh). После каждого узла — сводка grid_report.py в out/<тег>_report.md.
set -u
R=${R:-/home/dev/research/grid_range}
cd $R
TR=${TR:-20220101-20260101}
run_node() {
  local TAG=$1; local G=$2
  echo "##### $TAG $G $(date -u +%FT%TZ)"
  bash runs/run_chunks.sh "$TAG" "$G" ALL "$TR"
  bash runs/run_py.sh analytics/runs/grid_range/grid_report.py --zips "backtest_results/grid/${TAG}_p*.zip" --title "$TAG" \
      --out analytics/runs/grid_range/out/${TAG}_report.md --years 2022 2023 2024 2025 --n-pairs 36 2>&1 | grep -v -i warning | head -14
}
run_node v5_base     '{}'
run_node v5_noadd    '{"max_adds": 0}'
run_node v5_nostate  '{"age_min": 0, "w_min": 0, "w_max": 0}'
run_node v5_hold     '{"aux_exit": "hold"}'
run_node v5_edge     '{"add_mode": "edge", "max_adds": 1}'
run_node v5_adx25    '{"adx_max": 25}'
run_node v5_er05     '{"er_max": 0.5}'
run_node v5_vol05    '{"vol_min": 0.5}'
run_node v5_wmax9    '{"w_max": 9}'
run_node v5_vexp12   '{"vexp_max": 1.2}'
run_node v5_slope10  '{"slope_max": 1.0}'
echo "##### очередь V5 завершена $(date -u +%FT%TZ)"
