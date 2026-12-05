# Feature Lab: ppr_h5_dow

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **99**
- After quality filter: **99**
- After correlation prune: **77**
- After MI top-N: **30**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__roc_20` | 0.03383 | 0.0166 |
| 2 | `returns__zscore_100` | 0.02736 | 0.0247 |
| 3 | `trend__adx_14` | 0.01962 | 0.0306 |
| 4 | `trend__dmn_28` | 0.01606 | 0.0312 |
| 5 | `returns__logret_lag_3` | 0.00886 | 0.0231 |
| 6 | `time__is_europe` | 0.00636 | 0.0530 |
| 7 | `time__dow_sin` | 0.00545 | 0.0661 |
| 8 | `momentum__roc_10` | 0.00506 | 0.0262 |
| 9 | `volatility__realized_vol_60` | 0.00371 | 0.0322 |
| 10 | `momentum__rsi_50` | 0.00357 | 0.0681 |
| 11 | `momentum__stoch_d_14` | 0.00357 | 0.0296 |
| 12 | `time__is_friday` | 0.00116 | 0.0201 |
| 13 | `regime__trend_strength_50` | 0.00101 | 0.0461 |
| 14 | `time__month_cos` | 0.00097 | 0.0304 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_50` | 9.56 ⚠️ |
| `returns__zscore_100` | 6.49 ⚠️ |
| `trend__dmn_28` | 5.41 ⚠️ |
| `regime__trend_strength_50` | 4.16 ✅ |
| `momentum__roc_20` | 2.82 ✅ |
| `momentum__roc_10` | 2.64 ✅ |
| `momentum__stoch_d_14` | 2.14 ✅ |
| `returns__logret_lag_3` | 1.18 ✅ |
| `time__is_friday` | 1.14 ✅ |
| `trend__adx_14` | 1.14 ✅ |
| `volatility__realized_vol_60` | 1.12 ✅ |
| `time__month_cos` | 1.12 ✅ |
| `time__dow_sin` | 1.11 ✅ |
| `time__is_europe` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03383, top_mi=0.0681, max_vif=9.56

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

![joint_momentum_roc_20](plots/joint_momentum_roc_20.png)

![joint_returns_zscore_100](plots/joint_returns_zscore_100.png)

![joint_trend_adx_14](plots/joint_trend_adx_14.png)
