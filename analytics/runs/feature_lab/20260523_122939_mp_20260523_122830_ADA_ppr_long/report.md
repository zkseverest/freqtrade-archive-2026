# Feature Lab: mp_20260523_122830_ADA_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ADA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **178**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend__dmn_28` | 0.03335 | 0.0345 |
| 2 | `volume__cmf_20` | 0.02598 | 0.0320 |
| 3 | `sequence_patterns__outside_bar_density_20` | 0.02244 | 0.0806 |
| 4 | `returns__logret_lag_13` | 0.01534 | 0.0333 |
| 5 | `multi_timeframe__4h_atr_pct` | 0.01370 | 0.0769 |
| 6 | `regime__vol_regime` | 0.01306 | 0.0825 |
| 7 | `regime__choppiness_28` | 0.00656 | 0.0574 |
| 8 | `multi_timeframe__1d_trend` | 0.00614 | 0.0301 |
| 9 | `volatility__bb_width_50` | 0.00540 | 0.0654 |
| 10 | `ichimoku__price_to_cloud_top` | 0.00346 | 0.0428 |
| 11 | `multi_timeframe__1d_atr_pct` | 0.00290 | 0.0982 |
| 12 | `time__hours_to_friday_8utc` | 0.00268 | 0.0357 |
| 13 | `volume__obv_change_10` | 0.00251 | 0.0418 |
| 14 | `volume__vol_zscore_50` | 0.00249 | 0.0551 |
| 15 | `macd_extended__hist_velocity` | 0.00228 | 0.0484 |
| 16 | `time__hour_sin` | 0.00211 | 0.0726 |
| 17 | `momentum__willr_14` | 0.00207 | 0.0297 |
| 18 | `momentum__roc_20` | 0.00186 | 0.0356 |
| 19 | `trend__ema_spread_50_200` | 0.00184 | 0.0446 |
| 20 | `returns__logret_lag_3` | 0.00157 | 0.1341 |
| 21 | `sequence_patterns__lh_count_10` | 0.00140 | 0.0701 |
| 22 | `volume__obv` | 0.00136 | 0.0386 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_atr_pct` | 8.99 ⚠️ |
| `momentum__roc_20` | 5.31 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 5.23 ⚠️ |
| `volatility__bb_width_50` | 5.13 ⚠️ |
| `trend__dmn_28` | 4.87 ✅ |
| `multi_timeframe__1d_trend` | 3.78 ✅ |
| `macd_extended__hist_velocity` | 3.59 ✅ |
| `trend__ema_spread_50_200` | 3.10 ✅ |
| `ichimoku__price_to_cloud_top` | 3.06 ✅ |
| `momentum__willr_14` | 2.67 ✅ |
| `sequence_patterns__lh_count_10` | 2.25 ✅ |
| `volume__cmf_20` | 2.16 ✅ |
| `volume__obv` | 1.97 ✅ |
| `volume__vol_zscore_50` | 1.81 ✅ |
| `volume__obv_change_10` | 1.79 ✅ |
| `regime__vol_regime` | 1.57 ✅ |
| `regime__choppiness_28` | 1.42 ✅ |
| `returns__logret_lag_3` | 1.36 ✅ |
| `returns__logret_lag_13` | 1.29 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.24 ✅ |
| `time__hour_sin` | 1.15 ✅ |
| `time__hours_to_friday_8utc` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.03335, top_mi=0.1341, max_vif=8.99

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

![joint_sequence_patterns_outside_bar_density_20](plots/joint_sequence_patterns_outside_bar_density_20.png)

![joint_trend_dmn_28](plots/joint_trend_dmn_28.png)

![joint_volume_cmf_20](plots/joint_volume_cmf_20.png)
