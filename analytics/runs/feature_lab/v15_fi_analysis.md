# Feature Importance Analysis — v15 (все стратегии)

Проанализировано **20 стратегий**.
Все feature importance — из XGBoost `feature_importances_` (gain-based), сохранённые 
через `plot_feature_importances` в FreqAI как plotly HTML.
Значения усреднены по 31 паре × ~7 retrain итераций walk-forward.

## Сводка по стратегиям

| Strategy | Runs | Features | Top-1 | Top-2 | Top-3 |
|---|---:|---:|---|---|---|
| v15_all_ga | 127 | 26 | `%-vol_agg_mean` (0.044) | `%-vol_agg_range` (0.044) | `%-vol_agg_max` (0.044) |
| v15_all_rc | 114 | 14 | `%-1d_atr_pct` (0.090) | `%-dom_sin` (0.087) | `%-atr_ratio_200` (0.085) |
| v15_all_re | 46 | 41 | `%-1d_atr_pct` (0.031) | `%-realized_vol_60` (0.029) | `%-hurst_50` (0.026) |
| v15_compact | 35 | 10 | `%-1d_atr_pct` (0.117) | `%-dom_sin` (0.114) | `%-atr_ratio_200` (0.112) |
| v15_ml_ga | 100 | 20 | `%-vol_agg_mean` (0.056) | `%-vol_agg_min` (0.055) | `%-vol_agg_range` (0.054) |
| v15_ml_rc | 119 | 8 | `%-dom_sin` (0.143) | `%-1d_atr_pct` (0.143) | `%-atr_ratio_200` (0.134) |
| v15_ml_re | 42 | 35 | `%-dmn_28` (0.032) | `%-hurst_50` (0.031) | `%-1d_atr_pct` (0.031) |
| v15_pin_ga | 103 | 22 | `%-vol_agg_max` (0.052) | `%-vol_agg_range` (0.050) | `%-vol_agg_mean` (0.050) |
| v15_pin_rc | 117 | 10 | `%-1d_atr_pct` (0.119) | `%-dom_sin` (0.114) | `%-atr_ratio_200` (0.112) |
| v15_pin_re | 49 | 38 | `%-ema_spread_50_200` (0.032) | `%-hurst_50` (0.030) | `%-1d_atr_pct` (0.028) |
| v15_ppr_ga | 104 | 22 | `%-vol_agg_max` (0.051) | `%-vol_agg_mean` (0.050) | `%-vol_agg_min` (0.050) |
| v15_ppr_rc | 111 | 10 | `%-1d_atr_pct` (0.118) | `%-dom_sin` (0.114) | `%-atr_ratio_200` (0.111) |
| v15_ppr_re | 47 | 38 | `%-realized_vol_60` (0.029) | `%-ema_spread_50_200` (0.028) | `%-1d_atr_pct` (0.027) |
| v15_pprob_ga | 114 | 24 | `%-vol_agg_range` (0.047) | `%-vol_agg_max` (0.047) | `%-vol_agg_mean` (0.046) |
| v15_pprob_rc | 130 | 12 | `%-1d_atr_pct` (0.101) | `%-dom_sin` (0.098) | `%-atr_ratio_200` (0.096) |
| v15_pprob_re | 58 | 39 | `%-ema_spread_50_200` (0.028) | `%-realized_vol_60` (0.028) | `%-1d_atr_pct` (0.027) |
| v15_pprpin_ga | 99 | 24 | `%-vol_agg_range` (0.048) | `%-vol_agg_mean` (0.048) | `%-vol_agg_max` (0.047) |
| v15_pprpin_rc | 107 | 12 | `%-1d_atr_pct` (0.103) | `%-dom_sin` (0.100) | `%-atr_ratio_200` (0.098) |
| v15_pprpin_re | 42 | 40 | `%-hurst_50` (0.030) | `%-1d_atr_pct` (0.029) | `%-realized_vol_60` (0.028) |
| v15_wide | 4 | 90 | `PC29` (0.007) | `PC0` (0.006) | `PC2` (0.005) |

## Универсальные фичи (top-5 в ≥10/20 стратегиях)

| Feature | Стратегий с top-5 | Средний FI там |
|---|---:|---:|
| `%-1d_atr_pct` | 13/20 | 0.0742 |
| `%-atr_ratio_200` | 11/20 | 0.0697 |

## Специфичные фичи (top-3 ровно в 1 стратегии)

| Feature | Уникальна для | FI |
|---|---|---:|
| `%-dmn_28` | v15_ml_re | 0.0320 |
| `PC29` | v15_wide | 0.0072 |
| `PC0` | v15_wide | 0.0061 |
| `PC2` | v15_wide | 0.0051 |

## Mark колонки — насколько важны (sample_weight трюк)

| Feature | Среднее FI по стратегиям где есть | Стратегии |
|---|---:|---|
| `%-ob_long_mark` | 0.0275 | v15_all_ga, v15_all_rc, v15_all_re, v15_pprob_ga, v15_pprob_rc +1 more |
| `%-ob_short_mark` | 0.0279 | v15_all_ga, v15_all_rc, v15_all_re, v15_pprob_ga, v15_pprob_rc +1 more |
| `%-pinbar_long_mark` | 0.0321 | v15_all_ga, v15_all_rc, v15_all_re, v15_pin_ga, v15_pin_rc +4 more |
| `%-pinbar_short_mark` | 0.0330 | v15_all_ga, v15_all_rc, v15_all_re, v15_pin_ga, v15_pin_rc +4 more |
| `%-ppr_long_mark` | 0.0371 | v15_all_ga, v15_all_rc, v15_all_re, v15_compact, v15_ppr_ga +8 more |
| `%-ppr_short_mark` | 0.0355 | v15_all_ga, v15_all_rc, v15_all_re, v15_compact, v15_ppr_ga +8 more |

## Сравнение feature sets (rc / re / ga)

Топ-10 фич усреднённо по всем паттернам внутри каждого fset:

### RC (6 стратегий: v15_all_rc, v15_ml_rc, v15_pin_rc, v15_ppr_rc, v15_pprob_rc, v15_pprpin_rc)

| Feature | Avg FI |
|---|---:|
| `%-1d_atr_pct` | 0.1123 |
| `%-dom_sin` | 0.1094 |
| `%-atr_ratio_200` | 0.1060 |
| `%-obv_z100` | 0.1022 |
| `%-autocorr_1_50` | 0.1020 |
| `%-ema_dist_10` | 0.0886 |
| `%-dist_to_high_8` | 0.0871 |
| `%-1d_trend` | 0.0804 |
| `%-ppr_long_mark` | 0.0487 |
| `%-ppr_short_mark` | 0.0475 |

### RE (6 стратегий: v15_all_re, v15_ml_re, v15_pin_re, v15_ppr_re, v15_pprob_re, v15_pprpin_re)

| Feature | Avg FI |
|---|---:|
| `%-1d_atr_pct` | 0.0288 |
| `%-realized_vol_60` | 0.0287 |
| `%-ema_spread_50_200` | 0.0283 |
| `%-hurst_50` | 0.0279 |
| `%-atr_ratio_200` | 0.0264 |
| `%-dmn_28` | 0.0261 |
| `%-dom_sin` | 0.0247 |
| `%-macd_z50` | 0.0242 |
| `%-bb_width_50` | 0.0234 |
| `%-bars_since_macd_zero_cross` | 0.0227 |

### GA (6 стратегий: v15_all_ga, v15_ml_ga, v15_pin_ga, v15_ppr_ga, v15_pprob_ga, v15_pprpin_ga)

| Feature | Avg FI |
|---|---:|
| `%-vol_agg_mean` | 0.0491 |
| `%-vol_agg_max` | 0.0491 |
| `%-vol_agg_range` | 0.0489 |
| `%-vol_agg_min` | 0.0481 |
| `%-vol_agg_std` | 0.0470 |
| `%-ret_agg_std` | 0.0450 |
| `%-ret_agg_min` | 0.0448 |
| `%-ret_agg_mean` | 0.0447 |
| `%-ret_agg_range` | 0.0437 |
| `%-ret_agg_max` | 0.0436 |
