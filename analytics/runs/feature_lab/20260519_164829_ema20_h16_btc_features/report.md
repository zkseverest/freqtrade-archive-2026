# Feature Lab: ema20_h16_btc_features

**Target:** `ema_distance` {'ema_period': 20, 'horizon': 16}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20240101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **56**
- After quality filter: **56**
- After correlation prune: **40**
- After MI top-N: **30**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend_agg_min` | 0.02811 | 0.0213 |
| 2 | `regime_pca_pc1` | 0.02468 | 0.0168 |
| 3 | `momentum_agg_max` | 0.01952 | 0.0340 |
| 4 | `trend_agg_mean` | 0.01828 | 0.0274 |
| 5 | `momentum_agg_min` | 0.01618 | 0.0212 |
| 6 | `microstructure_agg_min` | 0.01554 | 0.0216 |
| 7 | `volatility_pca_pc1` | 0.01410 | 0.0294 |
| 8 | `microstructure_agg_range` | 0.01299 | 0.0198 |
| 9 | `volume_agg_max` | 0.01123 | 0.0121 |
| 10 | `regime_agg_mean` | 0.01023 | 0.0158 |
| 11 | `volume_pca_pc2` | 0.00680 | 0.0161 |
| 12 | `trend_pca_pc1` | 0.00564 | 0.0272 |
| 13 | `regime_agg_min` | 0.00405 | 0.0320 |
| 14 | `momentum_pca_pc1` | 0.00372 | 0.0177 |
| 15 | `regime_agg_max` | 0.00321 | 0.0113 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend_pca_pc1` | 15.16 ❌ |
| `trend_agg_mean` | 13.16 ❌ |
| `trend_agg_min` | 8.80 ⚠️ |
| `regime_agg_mean` | 7.18 ⚠️ |
| `regime_agg_max` | 7.14 ⚠️ |
| `regime_pca_pc1` | 6.66 ⚠️ |
| `momentum_pca_pc1` | 5.62 ⚠️ |
| `volume_pca_pc2` | 5.36 ⚠️ |
| `microstructure_agg_min` | 3.74 ✅ |
| `microstructure_agg_range` | 3.21 ✅ |
| `volume_agg_max` | 2.36 ✅ |
| `volatility_pca_pc1` | 2.26 ✅ |
| `momentum_agg_max` | 1.60 ✅ |
| `regime_agg_min` | 1.45 ✅ |
| `momentum_agg_min` | 1.09 ✅ |

## Decision

**REWORK** — final=15, top_perm=0.02811, top_mi=0.0340, max_vif=15.16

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

![joint_regime_pca_pc1](plots/joint_regime_pca_pc1.png)

![joint_trend_agg_min](plots/joint_trend_agg_min.png)
