# Feature Lab: t3_atom_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__dist_reg_r2_10` | 0.01028 | 0.0000 |
| 2 | `ma_geometry__upper_wick` | 0.00976 | 0.0000 |
| 3 | `ma_geometry__dist_std_20` | 0.00622 | 0.0047 |
| 4 | `ma_cross_context__gap_low_w1_m1` | 0.00576 | 0.0447 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.00560 | 0.0233 |
| 6 | `ma_cross_context__adx_slope_5` | 0.00558 | 0.0426 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00519 | 0.0091 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00386 | 0.0418 |
| 9 | `ma_cross_context__expansion_age` | 0.00373 | 0.0024 |
| 10 | `ma_geometry__dist_lag5` | 0.00370 | 0.0000 |
| 11 | `ma_geometry__n_cross_100` | 0.00363 | 0.0000 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00341 | 0.0271 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00291 | 0.0280 |
| 14 | `ma_geometry_ext__slope_short_std_20` | 0.00247 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_std_20` | 2.25 ✅ |
| `ma_geometry__dist_lag5` | 2.03 ✅ |
| `ma_cross_context__dist_high_w1` | 1.65 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.60 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.58 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.43 ✅ |
| `ma_cross_context__adx_slope_5` | 1.43 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.37 ✅ |
| `ma_cross_context__expansion_age` | 1.31 ✅ |
| `ma_geometry__upper_wick` | 1.29 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.20 ✅ |
| `ma_geometry__n_cross_100` | 1.13 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.09 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01028, top_mi=0.0447, max_vif=2.25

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

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
