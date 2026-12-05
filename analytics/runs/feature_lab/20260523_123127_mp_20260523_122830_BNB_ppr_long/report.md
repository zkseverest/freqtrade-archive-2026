# Feature Lab: mp_20260523_122830_BNB_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BNB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **172**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns__dir_signature_8` | 0.02608 | 0.0499 |
| 2 | `regime__vol_regime` | 0.01942 | 0.0277 |
| 3 | `volume__eom_14` | 0.01042 | 0.0409 |
| 4 | `swing_position__dist_to_low_120` | 0.00908 | 0.0863 |
| 5 | `momentum__cci_21` | 0.00885 | 0.0781 |
| 6 | `volatility__bb_width_20` | 0.00832 | 0.0668 |
| 7 | `multi_timeframe__1d_atr_pct` | 0.00814 | 0.0542 |
| 8 | `returns__logret_lag_2` | 0.00711 | 0.0380 |
| 9 | `momentum__cci_28` | 0.00661 | 0.0717 |
| 10 | `time__dom_cos` | 0.00543 | 0.0353 |
| 11 | `multi_timeframe__4h_price_vs_ema200` | 0.00503 | 0.0462 |
| 12 | `volume__vol_zscore_100` | 0.00437 | 0.0268 |
| 13 | `sequence_patterns__inside_bar_density_10` | 0.00295 | 0.0518 |
| 14 | `returns__zscore_20` | 0.00295 | 0.0647 |
| 15 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00209 | 0.0442 |
| 16 | `sequence_patterns__range_expansion_10_50` | 0.00207 | 0.0370 |
| 17 | `swing_position__dist_to_low_8` | 0.00143 | 0.0464 |
| 18 | `regime__trend_strength_100` | 0.00089 | 0.0315 |
| 19 | `returns__logret_lag_5` | 0.00068 | 0.0504 |
| 20 | `macd_extended__divergence_10` | 0.00050 | 0.0557 |
| 21 | `regime__choppiness_28` | 0.00031 | 0.0754 |
| 22 | `swing_position__swing_pos_16` | 0.00023 | 0.0466 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_20` | 8.19 ⚠️ |
| `momentum__cci_28` | 7.48 ⚠️ |
| `swing_position__swing_pos_16` | 6.32 ⚠️ |
| `volatility__bb_width_20` | 5.51 ⚠️ |
| `momentum__cci_21` | 5.07 ⚠️ |
| `regime__vol_regime` | 4.30 ✅ |
| `sequence_patterns__range_expansion_10_50` | 3.82 ✅ |
| `multi_timeframe__1d_atr_pct` | 3.82 ✅ |
| `regime__trend_strength_100` | 3.26 ✅ |
| `regime__choppiness_28` | 3.24 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.24 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 3.14 ✅ |
| `volume__eom_14` | 2.61 ✅ |
| `swing_position__dist_to_low_8` | 2.39 ✅ |
| `swing_position__dist_to_low_120` | 1.95 ✅ |
| `returns__logret_lag_5` | 1.71 ✅ |
| `volume__vol_zscore_100` | 1.68 ✅ |
| `returns__logret_lag_2` | 1.48 ✅ |
| `sequence_patterns__dir_signature_8` | 1.23 ✅ |
| `time__dom_cos` | 1.21 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.16 ✅ |
| `macd_extended__divergence_10` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.02608, top_mi=0.0863, max_vif=8.19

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

![joint_regime_vol_regime](plots/joint_regime_vol_regime.png)

![joint_sequence_patterns_dir_signature_8](plots/joint_sequence_patterns_dir_signature_8.png)

![joint_volume_eom_14](plots/joint_volume_eom_14.png)
