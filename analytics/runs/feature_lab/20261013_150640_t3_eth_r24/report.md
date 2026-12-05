# Feature Lab: t3_eth_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__bar_range` | 0.01098 | 0.0318 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.01070 | 0.0132 |
| 3 | `ma_geometry__dist_std_20` | 0.01013 | 0.0272 |
| 4 | `ma_cross_context__parkinson_20` | 0.00889 | 0.2571 |
| 5 | `ma_cross_context__gap_low_w1_m1` | 0.00771 | 0.0017 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00557 | 0.0421 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00522 | 0.0555 |
| 8 | `ma_geometry_ext__xlong_slope_20` | 0.00425 | 0.0047 |
| 9 | `ma_cross_context__bb_width_20` | 0.00345 | 0.2700 |
| 10 | `ma_geometry_ext__ribbon_width` | 0.00287 | 0.0027 |
| 11 | `ma_geometry__slope_long_5` | 0.00245 | 0.0000 |
| 12 | `ma_cross_context__cusum_bars_since_f` | 0.00216 | 0.0350 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00196 | 0.1189 |
| 14 | `ma_cross_context__bb_width_rank_200` | 0.00171 | 0.0833 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 9.33 ⚠️ |
| `ma_cross_context__parkinson_20` | 7.60 ⚠️ |
| `ma_cross_context__bb_width_rank_200` | 4.38 ✅ |
| `ma_cross_context__vol_rank_200` | 3.32 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.46 ✅ |
| `ma_geometry__dist_std_20` | 2.38 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.35 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.04 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.02 ✅ |
| `ma_geometry__slope_long_5` | 1.60 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.33 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.27 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.26 ✅ |
| `ma_geometry__bar_range` | 1.23 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01098, top_mi=0.2700, max_vif=9.33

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
