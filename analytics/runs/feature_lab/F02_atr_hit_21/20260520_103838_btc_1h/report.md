# Feature Lab: atr_hit_21_btc

**Target:** `atr_hit_21` {'horizon': 12, 'TP_K': 2.0, 'SL_K': 1.0, 'atr_period': 14}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **56**
- After quality filter: **56**
- After correlation prune: **42**
- After MI top-N: **25**
- After permutation importance: **8**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend_agg_min` | 0.00431 | 0.0092 |
| 2 | `trend_pca_pc2` | 0.00293 | 0.0088 |
| 3 | `momentum_agg_max` | 0.00276 | 0.0186 |
| 4 | `regime_agg_range` | 0.00231 | 0.0083 |
| 5 | `returns_agg_std` | 0.00081 | 0.0133 |
| 6 | `volume_pca_pc1` | 0.00025 | 0.0212 |
| 7 | `regime_agg_mean` | 0.00023 | 0.0154 |
| 8 | `regime_pca_pc2` | 0.00000 | 0.0152 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_agg_range` | 7.85 ⚠️ |
| `regime_agg_mean` | 6.77 ⚠️ |
| `regime_pca_pc2` | 2.78 ✅ |
| `returns_agg_std` | 1.79 ✅ |
| `trend_agg_min` | 1.76 ✅ |
| `trend_pca_pc2` | 1.49 ✅ |
| `volume_pca_pc1` | 1.40 ✅ |
| `momentum_agg_max` | 1.37 ✅ |

## Decision

**REWORK** — final=8, top_perm=0.00431, top_mi=0.0212, max_vif=7.85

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

![joint_momentum_agg_max](plots/joint_momentum_agg_max.png)

![joint_trend_agg_min](plots/joint_trend_agg_min.png)

![joint_trend_pca_pc2](plots/joint_trend_pca_pc2.png)
