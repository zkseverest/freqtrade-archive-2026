# Feature Lab: atr_hit_21_btc_1h_ppr_pinbar

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **82**
- After quality filter: **82**
- After correlation prune: **61**
- After MI top-N: **30**
- After permutation importance: **8**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__roc_20` | 0.03571 | 0.0169 |
| 2 | `momentum__stoch_d_14` | 0.01168 | 0.0244 |
| 3 | `returns__logret_lag_5` | 0.00697 | 0.0161 |
| 4 | `trend__dmn_14` | 0.00562 | 0.0119 |
| 5 | `returns__cum_ret_5` | 0.00309 | 0.0177 |
| 6 | `momentum__roc_10` | 0.00150 | 0.0438 |
| 7 | `returns__autocorr_1_20` | 0.00067 | 0.0286 |
| 8 | `regime__trend_strength_50` | 0.00039 | 0.0355 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__dmn_14` | 3.07 ✅ |
| `momentum__roc_10` | 3.05 ✅ |
| `momentum__roc_20` | 2.75 ✅ |
| `momentum__stoch_d_14` | 2.28 ✅ |
| `regime__trend_strength_50` | 1.81 ✅ |
| `returns__cum_ret_5` | 1.80 ✅ |
| `returns__logret_lag_5` | 1.26 ✅ |
| `returns__autocorr_1_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=8, top_perm=0.03571, top_mi=0.0438, max_vif=3.07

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

![joint_momentum_stoch_d_14](plots/joint_momentum_stoch_d_14.png)

![joint_returns_logret_lag_5](plots/joint_returns_logret_lag_5.png)
