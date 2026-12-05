# Feature Lab: t2_aave_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.01357 | 0.0897 |
| 2 | `ma_cross_context__range_m1_over_w1` | 0.01079 | 0.0007 |
| 3 | `ma_cross_context__adx_rank_200` | 0.00915 | 0.0564 |
| 4 | `ma_cross_context__gap_low_w1_m1` | 0.00676 | 0.0273 |
| 5 | `ma_cross_context__cusum_bars_since_s` | 0.00458 | 0.0205 |
| 6 | `ma_cross_context__dist_low_w2` | 0.00363 | 0.0447 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00361 | 0.0028 |
| 8 | `ma_geometry__slope_long_5` | 0.00357 | 0.0377 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00304 | 0.0034 |
| 10 | `ma_cross_context__bb_width_20` | 0.00273 | 0.1527 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00271 | 0.1048 |
| 12 | `ma_cross_context__dist_low_w1` | 0.00257 | 0.0066 |
| 13 | `ma_geometry__approach_gap` | 0.00236 | 0.0362 |
| 14 | `ma_geometry_ext__xlong_slope_20` | 0.00231 | 0.0095 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 6.83 ⚠️ |
| `ma_cross_context__adx_rank_200` | 4.31 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 4.05 ✅ |
| `ma_cross_context__vol_rank_200` | 3.61 ✅ |
| `ma_cross_context__dist_low_w1` | 3.03 ✅ |
| `ma_cross_context__dist_low_w2` | 2.95 ✅ |
| `ma_geometry__slope_long_5` | 2.46 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.25 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.15 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.79 ✅ |
| `ma_cross_context__bb_width_20` | 1.52 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.52 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.51 ✅ |
| `ma_geometry__approach_gap` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01357, top_mi=0.1527, max_vif=6.83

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

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
