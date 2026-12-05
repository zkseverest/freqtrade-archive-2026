# Feature Lab: exdT0_oos

**Target:** `extrema_smoothed` {'order': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20260101-20260623`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **204**
- After quality filter: **199**
- After correlation prune: **141**
- After MI top-N: **30**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__roc_20` | 0.06241 | 0.2237 |
| 2 | `multi_timeframe__1d_atr_pct` | 0.04360 | 0.2647 |
| 3 | `levels__dist_pdh` | 0.02562 | 0.1902 |
| 4 | `multi_timeframe__4h_rsi_14` | 0.02093 | 0.4675 |
| 5 | `volume__eom_14` | 0.01929 | 0.1543 |
| 6 | `time__hours_to_friday_8utc` | 0.01916 | 0.2643 |
| 7 | `levels__dist_pdl` | 0.01606 | 0.1973 |
| 8 | `returns__cum_ret_50` | 0.01212 | 0.1356 |
| 9 | `volume__mfi_28` | 0.01022 | 0.2076 |
| 10 | `swing_position__dist_to_low_24` | 0.00955 | 0.1672 |
| 11 | `volume__obv_change_10` | 0.00872 | 0.1375 |
| 12 | `swing_position__swing_pos_48` | 0.00848 | 0.1953 |
| 13 | `volume__mfi_14` | 0.00833 | 0.1802 |
| 14 | `volume__obv_zscore_100` | 0.00497 | 0.1177 |
| 15 | `momentum__rsi_21` | 0.00150 | 0.2033 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_21` | 16.82 ❌ |
| `swing_position__swing_pos_48` | 7.43 ⚠️ |
| `momentum__roc_20` | 4.49 ✅ |
| `returns__cum_ret_50` | 4.45 ✅ |
| `multi_timeframe__4h_rsi_14` | 4.34 ✅ |
| `levels__dist_pdl` | 4.26 ✅ |
| `volume__mfi_28` | 3.97 ✅ |
| `volume__mfi_14` | 3.86 ✅ |
| `swing_position__dist_to_low_24` | 3.67 ✅ |
| `levels__dist_pdh` | 3.52 ✅ |
| `volume__eom_14` | 3.45 ✅ |
| `volume__obv_zscore_100` | 3.09 ✅ |
| `time__hours_to_friday_8utc` | 1.10 ✅ |
| `volume__obv_change_10` | 1.06 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.05 ✅ |

## Decision

**REWORK** — final=15, top_perm=0.06241, top_mi=0.4675, max_vif=16.82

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

![joint_levels_dist_pdh](plots/joint_levels_dist_pdh.png)

![joint_momentum_roc_20](plots/joint_momentum_roc_20.png)

![joint_multi_timeframe_1d_atr_pct](plots/joint_multi_timeframe_1d_atr_pct.png)
