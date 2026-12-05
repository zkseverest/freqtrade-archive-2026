# Feature Importance Analysis — v15 (все стратегии)

Проанализировано **10 стратегий**.
Все feature importance — из XGBoost `feature_importances_` (gain-based), сохранённые 
через `plot_feature_importances` в FreqAI как plotly HTML.
Значения усреднены по 31 паре × ~7 retrain итераций walk-forward.

## Сводка по стратегиям

| Strategy | Runs | Features | Top-1 | Top-2 | Top-3 |
|---|---:|---:|---|---|---|
| v16_ppr_fp_h24 | 127 | 14 | `%-1d_atr_pct` (0.086) | `%-ema_spread_50_200` (0.084) | `%-hurst_50` (0.082) |
| v16_ppr_fp_h8 | 135 | 14 | `%-realized_vol_60` (0.080) | `%-1d_atr_pct` (0.080) | `%-ema_spread_50_200` (0.078) |
| v16_ppr_ga_h24 | 96 | 22 | `%-vol_agg_max` (0.051) | `%-vol_agg_min` (0.049) | `%-vol_agg_range` (0.049) |
| v16_ppr_ga_h8 | 97 | 22 | `%-vol_agg_mean` (0.053) | `%-vol_agg_max` (0.052) | `%-vol_agg_min` (0.050) |
| v16_ppr_rc_h24 | 122 | 10 | `%-1d_atr_pct` (0.121) | `%-dom_sin` (0.115) | `%-obv_z100` (0.114) |
| v16_ppr_rc_h8 | 118 | 10 | `%-1d_atr_pct` (0.114) | `%-atr_ratio_200` (0.114) | `%-dom_sin` (0.108) |
| v16_ppr_re_h24 | 41 | 38 | `%-1d_atr_pct` (0.034) | `%-realized_vol_60` (0.031) | `%-autocorr_1_50` (0.030) |
| v16_ppr_re_h8 | 40 | 38 | `%-atr_ratio_200` (0.029) | `%-realized_vol_60` (0.028) | `%-1d_atr_pct` (0.026) |
| v16_pprob_ga_h24 | 106 | 24 | `%-vol_agg_range` (0.047) | `%-vol_agg_mean` (0.047) | `%-vol_agg_min` (0.046) |
| v16_pprob_ga_h8 | 108 | 24 | `%-vol_agg_mean` (0.048) | `%-vol_agg_range` (0.046) | `%-vol_agg_min` (0.045) |

## Универсальные фичи (top-5 в ≥5/10 стратегиях)

| Feature | Стратегий с top-5 | Средний FI там |
|---|---:|---:|
| `%-1d_atr_pct` | 6/10 | 0.0767 |

## Специфичные фичи (top-3 ровно в 1 стратегии)

| Feature | Уникальна для | FI |
|---|---|---:|
| `%-obv_z100` | v16_ppr_rc_h24 | 0.1138 |
| `%-hurst_50` | v16_ppr_fp_h24 | 0.0815 |
| `%-autocorr_1_50` | v16_ppr_re_h24 | 0.0298 |

## Mark колонки — насколько важны (sample_weight трюк)

| Feature | Среднее FI по стратегиям где есть | Стратегии |
|---|---:|---|
| `%-ob_long_mark` | 0.0193 | v16_pprob_ga_h24, v16_pprob_ga_h8 |
| `%-ob_short_mark` | 0.0185 | v16_pprob_ga_h24, v16_pprob_ga_h8 |
| `%-ppr_long_mark` | 0.0428 | v16_ppr_fp_h24, v16_ppr_fp_h8, v16_ppr_ga_h24, v16_ppr_ga_h8, v16_ppr_rc_h24 +5 more |
| `%-ppr_short_mark` | 0.0416 | v16_ppr_fp_h24, v16_ppr_fp_h8, v16_ppr_ga_h24, v16_ppr_ga_h8, v16_ppr_rc_h24 +5 more |

## Сравнение feature sets (rc / re / ga)

Топ-10 фич усреднённо по всем паттернам внутри каждого fset:
