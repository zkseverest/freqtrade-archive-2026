# Feature Lab: t3_xrp_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.05796 | 0.0882 |
| 2 | `ma_cross_context__bb_width_20` | 0.01469 | 0.0244 |
| 3 | `ma_geometry__dist_pct` | 0.01243 | 0.0252 |
| 4 | `ma_geometry__efficiency_20` | 0.01180 | 0.0232 |
| 5 | `ma_cross_context__cusum_fill_pos_f` | 0.01090 | 0.0388 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00772 | 0.0654 |
| 7 | `ma_geometry__lower_wick` | 0.00612 | 0.0182 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00358 | 0.0151 |
| 9 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00325 | 0.0252 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00307 | 0.0548 |
| 11 | `ma_geometry__dist_acc` | 0.00288 | 0.0306 |
| 12 | `ma_cross_context__dist_low_m1` | 0.00279 | 0.0178 |
| 13 | `ma_geometry__dist_z_50` | 0.00272 | 0.0235 |
| 14 | `ma_cross_context__range_w1` | 0.00248 | 0.0224 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__parkinson_20` | 4.93 ✅ |
| `ma_cross_context__bb_width_20` | 4.92 ✅ |
| `ma_geometry__dist_z_50` | 2.28 ✅ |
| `ma_cross_context__dist_high_w2` | 2.09 ✅ |
| `ma_geometry__dist_pct` | 1.93 ✅ |
| `ma_cross_context__vol_rank_200` | 1.88 ✅ |
| `ma_cross_context__range_w1` | 1.50 ✅ |
| `ma_cross_context__dist_low_m1` | 1.48 ✅ |
| `ma_geometry__dist_acc` | 1.32 ✅ |
| `ma_cross_context__adx_slope_5` | 1.25 ✅ |
| `ma_geometry__efficiency_20` | 1.17 ✅ |
| `ma_geometry__lower_wick` | 1.13 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.11 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05796, top_mi=0.0882, max_vif=4.93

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

![joint_ma_geometry_dist_pct](plots/joint_ma_geometry_dist_pct.png)
