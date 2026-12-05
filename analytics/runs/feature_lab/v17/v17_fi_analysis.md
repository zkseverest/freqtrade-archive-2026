# Feature Importance Analysis — v15 (все стратегии)

Проанализировано **5 стратегий**.
Все feature importance — из XGBoost `feature_importances_` (gain-based), сохранённые 
через `plot_feature_importances` в FreqAI как plotly HTML.
Значения усреднены по 31 паре × ~7 retrain итераций walk-forward.

## Сводка по стратегиям

| Strategy | Runs | Features | Top-1 | Top-2 | Top-3 |
|---|---:|---:|---|---|---|
| v17_re_h24_t180 | 10 | 36 | `%-ema_spread_50_200` (0.033) | `%-dom_sin` (0.032) | `%-hurst_50` (0.031) |
| v17_re_h24_t30 | 12 | 37 | `%-ema_spread_50_200` (0.034) | `%-1d_atr_pct` (0.033) | `%-dom_sin` (0.030) |
| v17_re_h24_t365 | 8 | 31 | `%-dom_sin` (0.033) | `%-ema_spread_50_200` (0.032) | `%-hours_to_friday_8utc` (0.031) |
| v17_re_h24_t60 | 22 | 38 | `%-1d_atr_pct` (0.034) | `%-ema_spread_50_200` (0.033) | `%-realized_vol_60` (0.030) |
| v17_re_h24_t90 | 10 | 35 | `%-ema_spread_50_200` (0.030) | `%-macd_z50` (0.029) | `%-1d_atr_pct` (0.029) |

## Универсальные фичи (top-5 в ≥2/5 стратегиях)

| Feature | Стратегий с top-5 | Средний FI там |
|---|---:|---:|
| `%-ema_spread_50_200` | 5/5 | 0.0323 |
| `%-1d_atr_pct` | 5/5 | 0.0305 |
| `%-dom_sin` | 4/5 | 0.0297 |
| `%-hurst_50` | 3/5 | 0.0274 |
| `%-realized_vol_60` | 3/5 | 0.0275 |

## Специфичные фичи (top-3 ровно в 1 стратегии)

| Feature | Уникальна для | FI |
|---|---|---:|
| `%-hours_to_friday_8utc` | v17_re_h24_t365 | 0.0308 |
| `%-hurst_50` | v17_re_h24_t180 | 0.0306 |
| `%-realized_vol_60` | v17_re_h24_t60 | 0.0303 |
| `%-macd_z50` | v17_re_h24_t90 | 0.0293 |

## Mark колонки — насколько важны (sample_weight трюк)

| Feature | Среднее FI по стратегиям где есть | Стратегии |
|---|---:|---|
| `%-ppr_long_mark` | 0.0093 | v17_re_h24_t180, v17_re_h24_t30, v17_re_h24_t365, v17_re_h24_t60, v17_re_h24_t90 |
| `%-ppr_short_mark` | 0.0053 | v17_re_h24_t180, v17_re_h24_t30, v17_re_h24_t365, v17_re_h24_t60, v17_re_h24_t90 |

## Сравнение feature sets (rc / re / ga)

Топ-10 фич усреднённо по всем паттернам внутри каждого fset:
