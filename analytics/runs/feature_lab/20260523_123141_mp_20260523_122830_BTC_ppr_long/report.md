# Feature Lab: mp_20260523_122830_BTC_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **172**
- After MI top-N: **60**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure__cvd_rel_20` | 0.04089 | 0.0451 |
| 2 | `trend__dmn_28` | 0.01729 | 0.0184 |
| 3 | `volume__obv` | 0.01433 | 0.0759 |
| 4 | `macd_extended__bars_since_hist_flip` | 0.01059 | 0.0612 |
| 5 | `macd_extended__hist_acceleration` | 0.01050 | 0.0342 |
| 6 | `momentum__cci_21` | 0.00952 | 0.0173 |
| 7 | `volatility__realized_vol_30` | 0.00893 | 0.0660 |
| 8 | `volatility__realized_vol_10` | 0.00843 | 0.0163 |
| 9 | `microstructure__cvd_change_50` | 0.00618 | 0.0658 |
| 10 | `momentum__cci_14` | 0.00483 | 0.0429 |
| 11 | `ichimoku__chikou_vs_cloud_bot_26` | 0.00461 | 0.0238 |
| 12 | `swing_position__swing_pos_48` | 0.00438 | 0.0195 |
| 13 | `microstructure__body_ratio` | 0.00379 | 0.0141 |
| 14 | `momentum__willr_28` | 0.00348 | 0.0681 |
| 15 | `multi_timeframe__1d_atr_pct` | 0.00333 | 0.0469 |
| 16 | `multi_timeframe__4h_price_vs_ema200` | 0.00315 | 0.0833 |
| 17 | `sequence_patterns__is_wr4` | 0.00290 | 0.0130 |
| 18 | `sequence_patterns__same_dir_count_3` | 0.00193 | 0.0557 |
| 19 | `sequence_patterns__outside_bar_density_20` | 0.00147 | 0.0255 |
| 20 | `multi_timeframe__4h_atr_pct` | 0.00090 | 0.0324 |
| 21 | `time__hour_sin` | 0.00051 | 0.0300 |
| 22 | `time__is_us` | 0.00042 | 0.0370 |
| 23 | `returns__logret_lag_8` | 0.00033 | 0.0280 |
| 24 | `time__month_sin` | 0.00017 | 0.0569 |
| 25 | `sequence_patterns__lh_count_5` | 0.00015 | 0.1020 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_atr_pct` | 8.97 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 8.33 ⚠️ |
| `swing_position__swing_pos_48` | 6.38 ⚠️ |
| `volatility__realized_vol_30` | 6.22 ⚠️ |
| `momentum__willr_28` | 5.53 ⚠️ |
| `momentum__cci_21` | 5.46 ⚠️ |
| `multi_timeframe__4h_price_vs_ema200` | 5.01 ⚠️ |
| `volatility__realized_vol_10` | 4.86 ✅ |
| `trend__dmn_28` | 4.83 ✅ |
| `momentum__cci_14` | 4.77 ✅ |
| `ichimoku__chikou_vs_cloud_bot_26` | 3.56 ✅ |
| `time__is_us` | 3.39 ✅ |
| `time__month_sin` | 3.34 ✅ |
| `time__hour_sin` | 3.31 ✅ |
| `macd_extended__hist_acceleration` | 3.10 ✅ |
| `microstructure__cvd_change_50` | 2.67 ✅ |
| `microstructure__cvd_rel_20` | 2.63 ✅ |
| `volume__obv` | 2.63 ✅ |
| `microstructure__body_ratio` | 1.49 ✅ |
| `sequence_patterns__lh_count_5` | 1.43 ✅ |
| `sequence_patterns__is_wr4` | 1.33 ✅ |
| `returns__logret_lag_8` | 1.29 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.21 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.20 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.04089, top_mi=0.1020, max_vif=8.97

**Next steps:**
- Передать selected_features.yaml в Model Lab
- Зафиксировать список фич и таргет в FreqAI стратегии
- Запустить walk-forward валидацию

## Visualizations

### Funnel
![Funnel](plots/01_funnel.png)

### Group survival
![Group survival](plots/02_group_survival.png)

### Correlation before pruning
![Correlation before pruning](plots/03_corr_before.png)

### Correlation after pruning
![Correlation after pruning](plots/04_corr_after.png)

### Cluster map (multicollinearity)
![Cluster map (multicollinearity)](plots/05_clustermap.png)

### PCA projection
![PCA projection](plots/06_pca.png)

### Mutual Information top-30
![Mutual Information top-30](plots/07_mi_top.png)

### Permutation importance top-30
![Permutation importance top-30](plots/08_perm_top.png)

### MI vs Permutation
![MI vs Permutation](plots/09_mi_vs_perm.png)

### VIF
![VIF](plots/10_vif.png)

### Features time series
![Features time series](plots/11_features_timeseries.png)

### Feature vs Target (hexbin)

![joint_microstructure_cvd_rel_20](plots/joint_microstructure_cvd_rel_20.png)

![joint_trend_dmn_28](plots/joint_trend_dmn_28.png)

![joint_volume_obv](plots/joint_volume_obv.png)
