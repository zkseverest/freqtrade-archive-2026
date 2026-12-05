# Feature Lab: extrema_eth_combo_is

**Target:** `extrema_smoothed` {'order': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **70**
- After quality filter: **70**
- After correlation prune: **42**
- After MI top-N: **30**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum_agg_max` | 0.10852 | 0.1776 |
| 2 | `impulse_agg_std` | 0.02892 | 0.0798 |
| 3 | `smart_money_pca_pc2` | 0.01313 | 0.0324 |
| 4 | `returns_agg_min` | 0.01228 | 0.1462 |
| 5 | `swing_position_pca_pc1` | 0.01010 | 0.1604 |
| 6 | `regime_agg_min` | 0.00972 | 0.0652 |
| 7 | `returns_agg_max` | 0.00941 | 0.1403 |
| 8 | `impulse_agg_mean` | 0.00790 | 0.0771 |
| 9 | `regime_pca_pc2` | 0.00514 | 0.0441 |
| 10 | `macd_extended_pca_pc1` | 0.00433 | 0.0684 |
| 11 | `impulse_pca_pc1` | 0.00348 | 0.0699 |
| 12 | `regime_pca_pc1` | 0.00347 | 0.0343 |
| 13 | `levels_agg_min` | 0.00328 | 0.0347 |
| 14 | `impulse_pca_pc2` | 0.00265 | 0.0292 |
| 15 | `macd_extended_pca_pc2` | 0.00103 | 0.0606 |
| 16 | `returns_pca_pc2` | 0.00049 | 0.0389 |
| 17 | `levels_agg_max` | 0.00044 | 0.0249 |
| 18 | `levels_agg_mean` | 0.00012 | 0.0315 |
| 19 | `swing_position_pca_pc2` | 0.00002 | 0.0224 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position_pca_pc1` | 9.52 ⚠️ |
| `levels_agg_mean` | 8.31 ⚠️ |
| `impulse_pca_pc1` | 8.12 ⚠️ |
| `returns_agg_max` | 5.47 ⚠️ |
| `returns_agg_min` | 5.06 ⚠️ |
| `regime_pca_pc2` | 4.05 ✅ |
| `regime_pca_pc1` | 4.00 ✅ |
| `levels_agg_min` | 3.48 ✅ |
| `macd_extended_pca_pc1` | 3.40 ✅ |
| `swing_position_pca_pc2` | 3.21 ✅ |
| `levels_agg_max` | 2.57 ✅ |
| `macd_extended_pca_pc2` | 2.48 ✅ |
| `smart_money_pca_pc2` | 2.31 ✅ |
| `returns_pca_pc2` | 2.24 ✅ |
| `impulse_agg_mean` | 2.03 ✅ |
| `regime_agg_min` | 1.87 ✅ |
| `momentum_agg_max` | 1.31 ✅ |
| `impulse_agg_std` | 1.18 ✅ |
| `impulse_pca_pc2` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.10852, top_mi=0.1776, max_vif=9.52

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

![joint_impulse_agg_std](plots/joint_impulse_agg_std.png)

![joint_momentum_agg_max](plots/joint_momentum_agg_max.png)

![joint_smart_money_pca_pc2](plots/joint_smart_money_pca_pc2.png)
