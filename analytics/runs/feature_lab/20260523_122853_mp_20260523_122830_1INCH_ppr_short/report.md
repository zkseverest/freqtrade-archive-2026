# Feature Lab: mp_20260523_122830_1INCH_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1INCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **184**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__is_sunday` | 0.01650 | 0.0571 |
| 2 | `volatility__atr_ratio_200` | 0.01480 | 0.0661 |
| 3 | `swing_position__dist_to_high_24` | 0.01207 | 0.0717 |
| 4 | `ichimoku__chikou_vs_cloud_bot_26` | 0.01177 | 0.0553 |
| 5 | `returns__ret_lag_3` | 0.01010 | 0.0223 |
| 6 | `multi_timeframe__4h_adx` | 0.00866 | 0.0375 |
| 7 | `macd_extended__bars_since_hist_flip` | 0.00854 | 0.0722 |
| 8 | `regime__vol_regime` | 0.00733 | 0.0336 |
| 9 | `macd_extended__price_macd_corr_20` | 0.00617 | 0.0199 |
| 10 | `macd_extended__signal_zscore_50` | 0.00490 | 0.0221 |
| 11 | `returns__logret_lag_8` | 0.00452 | 0.0167 |
| 12 | `momentum__willr_28` | 0.00387 | 0.0630 |
| 13 | `sequence_patterns__trend_structure_20` | 0.00366 | 0.0762 |
| 14 | `multi_timeframe__1d_ema_dist_20` | 0.00289 | 0.0504 |
| 15 | `trend__ema_spread_50_200` | 0.00201 | 0.0389 |
| 16 | `sequence_patterns__dir_signature_4` | 0.00200 | 0.0218 |
| 17 | `sequence_patterns__hh_count_5` | 0.00188 | 0.0819 |
| 18 | `momentum__roc_20` | 0.00187 | 0.0643 |
| 19 | `sequence_patterns__same_dir_count_3` | 0.00158 | 0.0902 |
| 20 | `volume__vol_zscore_100` | 0.00087 | 0.0277 |
| 21 | `regime__is_strong_trend` | 0.00036 | 0.0528 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__ema_spread_50_200` | 8.89 ⚠️ |
| `multi_timeframe__1d_ema_dist_20` | 7.92 ⚠️ |
| `momentum__willr_28` | 5.06 ⚠️ |
| `swing_position__dist_to_high_24` | 4.16 ✅ |
| `macd_extended__signal_zscore_50` | 3.76 ✅ |
| `momentum__roc_20` | 3.45 ✅ |
| `sequence_patterns__trend_structure_20` | 3.39 ✅ |
| `ichimoku__chikou_vs_cloud_bot_26` | 2.95 ✅ |
| `sequence_patterns__dir_signature_4` | 2.72 ✅ |
| `volatility__atr_ratio_200` | 2.72 ✅ |
| `returns__ret_lag_3` | 2.14 ✅ |
| `regime__vol_regime` | 1.93 ✅ |
| `sequence_patterns__hh_count_5` | 1.71 ✅ |
| `multi_timeframe__4h_adx` | 1.61 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.61 ✅ |
| `regime__is_strong_trend` | 1.40 ✅ |
| `volume__vol_zscore_100` | 1.32 ✅ |
| `macd_extended__price_macd_corr_20` | 1.20 ✅ |
| `time__is_sunday` | 1.17 ✅ |
| `returns__logret_lag_8` | 1.16 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01650, top_mi=0.0902, max_vif=8.89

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

![joint_swing_position_dist_to_high_24](plots/joint_swing_position_dist_to_high_24.png)

![joint_time_is_sunday](plots/joint_time_is_sunday.png)

![joint_volatility_atr_ratio_200](plots/joint_volatility_atr_ratio_200.png)
