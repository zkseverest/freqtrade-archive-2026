# Feature Lab: mp_20260523_122830_HBAR_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `HBAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **174**
- After MI top-N: **60**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended__bars_since_hist_flip` | 0.03285 | 0.0333 |
| 2 | `returns__ret_lag_13` | 0.02212 | 0.0496 |
| 3 | `volume__obv` | 0.02191 | 0.0836 |
| 4 | `ichimoku__price_vs_tenkan` | 0.01083 | 0.0356 |
| 5 | `microstructure__cvd_change_50` | 0.01042 | 0.0295 |
| 6 | `volume__obv_change_10` | 0.01038 | 0.0252 |
| 7 | `swing_position__dist_to_high_24` | 0.01025 | 0.1112 |
| 8 | `momentum__willr_14` | 0.00978 | 0.0868 |
| 9 | `trend__dmp_28` | 0.00860 | 0.0285 |
| 10 | `swing_position__dist_to_low_240` | 0.00856 | 0.0226 |
| 11 | `multi_timeframe__1d_ema_dist_20` | 0.00794 | 0.0284 |
| 12 | `ichimoku__price_to_cloud_bot` | 0.00545 | 0.0255 |
| 13 | `multi_timeframe__1d_atr_pct` | 0.00491 | 0.0525 |
| 14 | `sequence_patterns__dir_signature_8` | 0.00488 | 0.0612 |
| 15 | `momentum__cci_21` | 0.00412 | 0.1049 |
| 16 | `macd_extended__price_macd_corr_20` | 0.00394 | 0.0365 |
| 17 | `macd_extended__hist_persistence` | 0.00376 | 0.0539 |
| 18 | `multi_timeframe__4h_atr_pct` | 0.00344 | 0.0806 |
| 19 | `swing_position__dist_to_high_16` | 0.00338 | 0.0563 |
| 20 | `regime__choppiness_14` | 0.00336 | 0.0825 |
| 21 | `volatility__realized_vol_10` | 0.00131 | 0.0316 |
| 22 | `microstructure__cvd_rel_20` | 0.00117 | 0.0488 |
| 23 | `sequence_patterns__is_wr7` | 0.00088 | 0.0352 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__dist_to_high_16` | 9.79 ⚠️ |
| `momentum__willr_14` | 9.28 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 5.51 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 5.03 ⚠️ |
| `ichimoku__price_vs_tenkan` | 4.24 ✅ |
| `swing_position__dist_to_high_24` | 4.24 ✅ |
| `momentum__cci_21` | 2.74 ✅ |
| `ichimoku__price_to_cloud_bot` | 2.70 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 2.59 ✅ |
| `microstructure__cvd_rel_20` | 2.46 ✅ |
| `volatility__realized_vol_10` | 2.34 ✅ |
| `macd_extended__bars_since_hist_flip` | 2.19 ✅ |
| `macd_extended__hist_persistence` | 2.16 ✅ |
| `microstructure__cvd_change_50` | 1.96 ✅ |
| `macd_extended__price_macd_corr_20` | 1.94 ✅ |
| `regime__choppiness_14` | 1.92 ✅ |
| `trend__dmp_28` | 1.62 ✅ |
| `swing_position__dist_to_low_240` | 1.55 ✅ |
| `sequence_patterns__dir_signature_8` | 1.40 ✅ |
| `volume__obv` | 1.36 ✅ |
| `returns__ret_lag_13` | 1.21 ✅ |
| `sequence_patterns__is_wr7` | 1.19 ✅ |
| `volume__obv_change_10` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.03285, top_mi=0.1112, max_vif=9.79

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

![joint_macd_extended_bars_since_hist_flip](plots/joint_macd_extended_bars_since_hist_flip.png)

![joint_returns_ret_lag_13](plots/joint_returns_ret_lag_13.png)

![joint_volume_obv](plots/joint_volume_obv.png)
