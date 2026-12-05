# Feature Lab: jks_eth_15m_nomv

**Target:** `atr_hit_21` {'horizon': 96, 'TP_K': 2.0, 'SL_K': 3.0, 'atr_period': 14}
**Pair:** `ETH/USDT:USDT` | **TF:** `15m` | **Range:** `20230701-20250101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **42**
- After quality filter: **42**
- After correlation prune: **27**
- After MI top-N: **27**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_max` | 0.02179 | 0.0159 |
| 2 | `returns_pca_pc2` | 0.00950 | 0.0195 |
| 3 | `returns_pca_pc1` | 0.00804 | 0.0170 |
| 4 | `trend_agg_range` | 0.00750 | 0.0508 |
| 5 | `time_agg_range` | 0.00306 | 0.0141 |
| 6 | `returns_agg_std` | 0.00302 | 0.0190 |
| 7 | `momentum_agg_min` | 0.00287 | 0.0000 |
| 8 | `volatility_agg_mean` | 0.00215 | 0.0000 |
| 9 | `time_pca_pc1` | 0.00122 | 0.0748 |
| 10 | `returns_agg_max` | 0.00113 | 0.0100 |
| 11 | `time_agg_min` | 0.00111 | 0.0000 |
| 12 | `volatility_agg_max` | 0.00106 | 0.0102 |
| 13 | `regime_pca_pc1` | 0.00098 | 0.0450 |
| 14 | `trend_agg_min` | 0.00044 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_agg_mean` | 11.51 ❌ |
| `returns_pca_pc1` | 11.47 ❌ |
| `returns_agg_max` | 11.31 ❌ |
| `momentum_agg_min` | 8.07 ⚠️ |
| `volatility_agg_max` | 6.38 ⚠️ |
| `returns_agg_std` | 3.56 ✅ |
| `regime_pca_pc1` | 3.03 ✅ |
| `trend_agg_range` | 2.44 ✅ |
| `trend_agg_min` | 2.31 ✅ |
| `regime_agg_max` | 2.09 ✅ |
| `returns_pca_pc2` | 1.75 ✅ |
| `time_pca_pc1` | 1.28 ✅ |
| `time_agg_range` | 1.09 ✅ |
| `time_agg_min` | 1.07 ✅ |

## Decision

**REWORK** — final=14, top_perm=0.02179, top_mi=0.0748, max_vif=11.51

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

![joint_regime_agg_max](plots/joint_regime_agg_max.png)

![joint_returns_pca_pc1](plots/joint_returns_pca_pc1.png)

![joint_returns_pca_pc2](plots/joint_returns_pca_pc2.png)
