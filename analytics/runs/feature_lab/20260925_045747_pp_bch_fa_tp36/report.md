# Feature Lab: pp_bch_fa_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.04164 | 0.0183 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01251 | 0.0138 |
| 3 | `ma_geometry__slope_long_10` | 0.00835 | 0.0031 |
| 4 | `ma_geometry_ext__mid_vs_long` | 0.00750 | 0.0095 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00657 | 0.0132 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00535 | 0.0027 |
| 7 | `ma_geometry__dist_lag1` | 0.00486 | 0.0085 |
| 8 | `ma_geometry__bar_range` | 0.00396 | 0.0033 |
| 9 | `ma_cross_context__bb_width_20` | 0.00347 | 0.0039 |
| 10 | `ma_geometry__dist_min_20` | 0.00317 | 0.0117 |
| 11 | `ma_geometry__dist_max_20` | 0.00304 | 0.0076 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00287 | 0.0154 |
| 13 | `ma_geometry_ext__ribbon_width` | 0.00283 | 0.0052 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.73 ⚠️ |
| `ma_geometry__slope_long_10` | 5.08 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.06 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.88 ✅ |
| `ma_cross_context__vol_rank_200` | 3.87 ✅ |
| `ma_cross_context__vol_x_adx` | 3.08 ✅ |
| `ma_geometry_ext__mid_vs_long` | 3.00 ✅ |
| `ma_geometry__dist_max_20` | 2.31 ✅ |
| `ma_geometry__dist_min_20` | 2.30 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.01 ✅ |
| `ma_geometry__dist_lag1` | 1.64 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.51 ✅ |
| `ma_geometry__bar_range` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.04164, top_mi=0.0183, max_vif=5.73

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_slope_long_10](plots/joint_ma_geometry_slope_long_10.png)
