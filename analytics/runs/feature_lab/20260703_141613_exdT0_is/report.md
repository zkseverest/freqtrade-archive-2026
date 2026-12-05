# Feature Lab: exdT0_is

**Target:** `extrema_smoothed` {'order': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **204**
- After quality filter: **203**
- After correlation prune: **143**
- After MI top-N: **30**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_rsi_14` | 0.05853 | 0.4267 |
| 2 | `momentum__roc_20` | 0.04201 | 0.1856 |
| 3 | `levels__dist_pdl` | 0.03349 | 0.1868 |
| 4 | `levels__dist_pdh` | 0.03236 | 0.1726 |
| 5 | `swing_position__dist_to_low_16` | 0.01900 | 0.1019 |
| 6 | `multi_timeframe__4h_atr_pct` | 0.01851 | 0.3451 |
| 7 | `swing_position__dist_to_high_120` | 0.01115 | 0.1161 |
| 8 | `volume__obv_zscore_100` | 0.01109 | 0.1127 |
| 9 | `returns__cum_ret_50` | 0.00918 | 0.1105 |
| 10 | `volatility__realized_vol_60` | 0.00817 | 0.1186 |
| 11 | `multi_timeframe__1d_atr_pct` | 0.00816 | 0.2380 |
| 12 | `swing_position__dist_to_low_48` | 0.00594 | 0.1617 |
| 13 | `swing_position__swing_pos_48` | 0.00353 | 0.1770 |
| 14 | `swing_position__swing_pos_120` | 0.00289 | 0.1284 |
| 15 | `volume__eom_14` | 0.00232 | 0.1460 |
| 16 | `swing_position__dist_to_low_120` | 0.00169 | 0.1031 |
| 17 | `volume__mfi_28` | 0.00164 | 0.1769 |
| 18 | `swing_position__dist_to_high_24` | 0.00085 | 0.1405 |
| 19 | `momentum__willr_28` | 0.00061 | 0.1568 |
| 20 | `swing_position__dist_to_low_24` | 0.00046 | 0.1602 |
| 21 | `swing_position__dist_to_high_16` | 0.00019 | 0.0887 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__swing_pos_120` | 15.23 ❌ |
| `momentum__willr_28` | 14.24 ❌ |
| `swing_position__swing_pos_48` | 10.79 ❌ |
| `multi_timeframe__4h_atr_pct` | 8.38 ⚠️ |
| `swing_position__dist_to_low_24` | 7.70 ⚠️ |
| `swing_position__dist_to_high_24` | 7.20 ⚠️ |
| `volatility__realized_vol_60` | 6.58 ⚠️ |
| `multi_timeframe__4h_rsi_14` | 6.50 ⚠️ |
| `swing_position__dist_to_low_48` | 6.37 ⚠️ |
| `swing_position__dist_to_low_120` | 5.59 ⚠️ |
| `swing_position__dist_to_high_120` | 5.02 ⚠️ |
| `levels__dist_pdl` | 4.74 ✅ |
| `momentum__roc_20` | 4.65 ✅ |
| `levels__dist_pdh` | 4.61 ✅ |
| `swing_position__dist_to_low_16` | 4.46 ✅ |
| `swing_position__dist_to_high_16` | 4.34 ✅ |
| `returns__cum_ret_50` | 4.18 ✅ |
| `volume__mfi_28` | 3.85 ✅ |
| `volume__obv_zscore_100` | 3.20 ✅ |
| `volume__eom_14` | 2.37 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.34 ✅ |

## Decision

**REWORK** — final=21, top_perm=0.05853, top_mi=0.4267, max_vif=15.23

**Next steps:**
- Добавить группу фич (microstructure / regime / derivatives)
- Снизить corr_threshold до 0.90 для большего разнообразия
- Увеличить mi_top_n до 50
- Попробовать use_reduced=false (сырые фичи без PCA)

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

![joint_levels_dist_pdl](plots/joint_levels_dist_pdl.png)

![joint_momentum_roc_20](plots/joint_momentum_roc_20.png)

![joint_multi_timeframe_4h_rsi_14](plots/joint_multi_timeframe_4h_rsi_14.png)
