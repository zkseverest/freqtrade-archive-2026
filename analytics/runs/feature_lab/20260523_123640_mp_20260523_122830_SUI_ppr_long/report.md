# Feature Lab: mp_20260523_122830_SUI_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **169**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended__hist_acceleration` | 0.02861 | 0.0591 |
| 2 | `multi_timeframe__4h_ema_dist_50` | 0.01710 | 0.0670 |
| 3 | `returns__zscore_20` | 0.01646 | 0.0384 |
| 4 | `trend__adx_14` | 0.01552 | 0.0323 |
| 5 | `returns__ret_lag_5` | 0.00963 | 0.0405 |
| 6 | `volume__mfi_28` | 0.00761 | 0.0792 |
| 7 | `volume__cmf_20` | 0.00727 | 0.0190 |
| 8 | `volume__mfi_14` | 0.00693 | 0.0217 |
| 9 | `returns__autocorr_1_50` | 0.00517 | 0.0424 |
| 10 | `macd_extended__bars_since_hist_flip` | 0.00436 | 0.0378 |
| 11 | `macd_extended__bars_since_macd_zero_cross` | 0.00382 | 0.0361 |
| 12 | `swing_position__dist_to_low_12` | 0.00365 | 0.0867 |
| 13 | `trend__macd_signal` | 0.00353 | 0.0336 |
| 14 | `sequence_patterns__ll_count_10` | 0.00138 | 0.1073 |
| 15 | `macd_extended__divergence_5` | 0.00120 | 0.0676 |
| 16 | `trend__adx_28` | 0.00117 | 0.0460 |
| 17 | `regime__is_trending` | 0.00112 | 0.0521 |
| 18 | `multi_timeframe__4h_atr_pct` | 0.00065 | 0.0660 |
| 19 | `volume__obv` | 0.00062 | 0.0214 |
| 20 | `sequence_patterns__same_dir_count_5` | 0.00040 | 0.0384 |
| 21 | `swing_position__dist_to_high_16` | 0.00010 | 0.0311 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_20` | 5.14 ⚠️ |
| `trend__adx_14` | 5.13 ⚠️ |
| `swing_position__dist_to_high_16` | 5.02 ⚠️ |
| `trend__macd_signal` | 4.22 ✅ |
| `volume__mfi_14` | 3.47 ✅ |
| `multi_timeframe__4h_ema_dist_50` | 3.40 ✅ |
| `volume__mfi_28` | 3.39 ✅ |
| `trend__adx_28` | 3.38 ✅ |
| `swing_position__dist_to_low_12` | 3.09 ✅ |
| `regime__is_trending` | 2.86 ✅ |
| `multi_timeframe__4h_atr_pct` | 2.34 ✅ |
| `volume__obv` | 2.08 ✅ |
| `volume__cmf_20` | 1.99 ✅ |
| `sequence_patterns__ll_count_10` | 1.93 ✅ |
| `macd_extended__hist_acceleration` | 1.69 ✅ |
| `sequence_patterns__same_dir_count_5` | 1.50 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.42 ✅ |
| `returns__ret_lag_5` | 1.32 ✅ |
| `macd_extended__divergence_5` | 1.21 ✅ |
| `returns__autocorr_1_50` | 1.13 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.02861, top_mi=0.1073, max_vif=5.14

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

![joint_macd_extended_hist_acceleration](plots/joint_macd_extended_hist_acceleration.png)

![joint_multi_timeframe_4h_ema_dist_50](plots/joint_multi_timeframe_4h_ema_dist_50.png)

![joint_returns_zscore_20](plots/joint_returns_zscore_20.png)
