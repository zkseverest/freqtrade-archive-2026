# Feature Lab: t2_aave_r24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_w2` | 0.01381 | 0.0055 |
| 2 | `ma_geometry_ext__slope_rank_short_100` | 0.01213 | 0.0281 |
| 3 | `ma_cross_context__bars_since_high_w1` | 0.01179 | 0.0343 |
| 4 | `ma_geometry__dist_pct_rank_200` | 0.01009 | 0.0466 |
| 5 | `ma_cross_context__dist_low_w2` | 0.00943 | 0.0259 |
| 6 | `ma_geometry__dist` | 0.00824 | 0.0000 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00758 | 0.0584 |
| 8 | `ma_cross_context__bb_width_20` | 0.00671 | 0.1213 |
| 9 | `ma_cross_context__cusum_net_s` | 0.00270 | 0.0562 |
| 10 | `ma_cross_context__pos_in_m1` | 0.00172 | 0.0258 |
| 11 | `ma_cross_context__di_minus` | 0.00159 | 0.0539 |
| 12 | `ma_cross_context__bars_since_low_w1` | 0.00143 | 0.0167 |
| 13 | `ma_geometry__dist_std_20` | 0.00080 | 0.0296 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00079 | 0.0080 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 3.85 ✅ |
| `ma_geometry__dist` | 3.19 ✅ |
| `ma_cross_context__dist_high_w1` | 2.47 ✅ |
| `ma_cross_context__di_minus` | 2.25 ✅ |
| `ma_geometry__dist_std_20` | 2.06 ✅ |
| `ma_cross_context__dist_high_w2` | 1.97 ✅ |
| `ma_cross_context__pos_in_m1` | 1.91 ✅ |
| `ma_cross_context__cusum_net_s` | 1.83 ✅ |
| `ma_cross_context__dist_low_w2` | 1.71 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.52 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.50 ✅ |
| `ma_cross_context__bb_width_20` | 1.37 ✅ |
| `ma_cross_context__adx_rank_200` | 1.26 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01381, top_mi=0.1213, max_vif=3.85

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_ext_slope_rank_short_100](plots/joint_ma_geometry_ext_slope_rank_short_100.png)
