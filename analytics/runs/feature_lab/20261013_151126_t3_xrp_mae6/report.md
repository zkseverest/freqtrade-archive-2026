# Feature Lab: t3_xrp_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_std_20` | 0.02673 | 0.0000 |
| 2 | `ma_cross_context__bb_width_20` | 0.02492 | 0.0299 |
| 3 | `ma_cross_context__parkinson_20` | 0.01488 | 0.0273 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.01054 | 0.0000 |
| 5 | `ma_geometry__dist` | 0.01053 | 0.0639 |
| 6 | `ma_geometry__dist_lag5` | 0.01035 | 0.0237 |
| 7 | `ma_cross_context__gap_high_w1_m1` | 0.00743 | 0.0063 |
| 8 | `ma_geometry__bar_range` | 0.00580 | 0.0310 |
| 9 | `ma_cross_context__pos_in_w2` | 0.00546 | 0.0165 |
| 10 | `ma_cross_context__di_minus` | 0.00480 | 0.0076 |
| 11 | `ma_geometry__dist_z_50` | 0.00458 | 0.0321 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00438 | 0.0638 |
| 13 | `ma_geometry__efficiency_20` | 0.00366 | 0.0271 |
| 14 | `ma_cross_context__dist_high_w2` | 0.00320 | 0.0281 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.75 ✅ |
| `ma_cross_context__parkinson_20` | 4.61 ✅ |
| `ma_cross_context__pos_in_w2` | 3.12 ✅ |
| `ma_geometry__dist` | 3.03 ✅ |
| `ma_cross_context__dist_high_w2` | 2.81 ✅ |
| `ma_geometry__dist_z_50` | 2.66 ✅ |
| `ma_geometry__dist_lag5` | 2.21 ✅ |
| `ma_cross_context__di_minus` | 1.70 ✅ |
| `ma_geometry__dist_std_20` | 1.62 ✅ |
| `ma_geometry__bar_range` | 1.37 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.37 ✅ |
| `ma_geometry__efficiency_20` | 1.35 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.22 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02673, top_mi=0.0639, max_vif=4.75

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
