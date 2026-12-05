# Feature Lab: mp_20260523_122830_1INCH_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1INCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **180**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__autocorr_1_50` | 0.02599 | 0.0350 |
| 2 | `ichimoku__tk_spread` | 0.02428 | 0.0835 |
| 3 | `sequence_patterns__range_expansion_10_50` | 0.01757 | 0.0638 |
| 4 | `volatility__bb_width_20` | 0.01620 | 0.0365 |
| 5 | `multi_timeframe__1d_ema_dist_20` | 0.01306 | 0.0320 |
| 6 | `momentum__willr_14` | 0.01265 | 0.0338 |
| 7 | `volatility__bb_width_50` | 0.01011 | 0.0551 |
| 8 | `macd_extended__bars_since_macd_zero_cross` | 0.00926 | 0.0307 |
| 9 | `sequence_patterns__trend_structure_10` | 0.00624 | 0.0424 |
| 10 | `regime__trend_strength_50` | 0.00442 | 0.0607 |
| 11 | `volume__cmf_50` | 0.00302 | 0.0515 |
| 12 | `ichimoku__chikou_dist` | 0.00294 | 0.0720 |
| 13 | `returns__zscore_100` | 0.00281 | 0.0483 |
| 14 | `momentum__cci_14` | 0.00189 | 0.0284 |
| 15 | `multi_timeframe__4h_atr_pct` | 0.00179 | 0.0898 |
| 16 | `returns__logret_lag_2` | 0.00157 | 0.1010 |
| 17 | `sequence_patterns__trend_structure_5` | 0.00091 | 0.0331 |
| 18 | `momentum__roc_10` | 0.00071 | 0.0643 |
| 19 | `regime__choppiness_14` | 0.00060 | 0.0795 |
| 20 | `time__is_us` | 0.00006 | 0.0518 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku__chikou_dist` | 6.53 ⚠️ |
| `regime__trend_strength_50` | 6.02 ⚠️ |
| `returns__zscore_100` | 5.53 ⚠️ |
| `ichimoku__tk_spread` | 4.84 ✅ |
| `volatility__bb_width_20` | 4.23 ✅ |
| `volatility__bb_width_50` | 3.72 ✅ |
| `multi_timeframe__4h_atr_pct` | 3.39 ✅ |
| `momentum__cci_14` | 3.33 ✅ |
| `momentum__willr_14` | 3.27 ✅ |
| `sequence_patterns__trend_structure_10` | 3.27 ✅ |
| `momentum__roc_10` | 3.03 ✅ |
| `regime__choppiness_14` | 2.94 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 2.39 ✅ |
| `sequence_patterns__trend_structure_5` | 1.96 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.95 ✅ |
| `returns__logret_lag_2` | 1.84 ✅ |
| `volume__cmf_50` | 1.82 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.53 ✅ |
| `returns__autocorr_1_50` | 1.31 ✅ |
| `time__is_us` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02599, top_mi=0.1010, max_vif=6.53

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

![joint_ichimoku_tk_spread](plots/joint_ichimoku_tk_spread.png)

![joint_returns_autocorr_1_50](plots/joint_returns_autocorr_1_50.png)

![joint_sequence_patterns_range_expansion_10_50](plots/joint_sequence_patterns_range_expansion_10_50.png)
