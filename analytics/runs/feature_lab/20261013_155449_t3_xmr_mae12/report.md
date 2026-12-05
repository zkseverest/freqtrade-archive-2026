# Feature Lab: t3_xmr_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02248 | 0.0333 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01401 | 0.0063 |
| 3 | `ma_cross_context__atr_change_10` | 0.01090 | 0.0348 |
| 4 | `ma_geometry__bar_range` | 0.01054 | 0.0000 |
| 5 | `ma_geometry_ext__dist_reg_r2_10` | 0.01014 | 0.0132 |
| 6 | `ma_cross_context__dist_low_w2` | 0.00985 | 0.0103 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00758 | 0.0000 |
| 8 | `ma_cross_context__adx_14` | 0.00475 | 0.0000 |
| 9 | `ma_geometry__approach_gap` | 0.00466 | 0.0000 |
| 10 | `ma_geometry__dist_std_20` | 0.00455 | 0.0000 |
| 11 | `ma_geometry_ext__atr_vs_dist` | 0.00442 | 0.0325 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00430 | 0.0114 |
| 13 | `ma_cross_context__dist_low_w1` | 0.00403 | 0.0025 |
| 14 | `ma_cross_context__bars_since_high_w1` | 0.00366 | 0.0342 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 4.86 ✅ |
| `ma_cross_context__adx_14` | 3.44 ✅ |
| `ma_geometry__dist_pct_rank_200` | 3.32 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.96 ✅ |
| `ma_cross_context__vol_rank_200` | 2.57 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.33 ✅ |
| `ma_cross_context__dist_low_w1` | 2.18 ✅ |
| `ma_cross_context__dist_low_w2` | 2.14 ✅ |
| `ma_geometry__dist_std_20` | 1.59 ✅ |
| `ma_cross_context__atr_change_10` | 1.54 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.23 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.20 ✅ |
| `ma_geometry__approach_gap` | 1.18 ✅ |
| `ma_geometry__bar_range` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02248, top_mi=0.0348, max_vif=4.86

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
