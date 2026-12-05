# Feature Lab: t2_aave_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_cross_context__dist_high_w2` | 0.01067 | 0.0226 |
| 2 | `ma_geometry__body_to_range` | 0.00940 | 0.0060 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00737 | 0.0000 |
| 4 | `ma_cross_context__cusum_align_f_s` | 0.00688 | 0.0305 |
| 5 | `ma_geometry__dist_min_20` | 0.00399 | 0.0392 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00381 | 0.0194 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00236 | 0.0000 |
| 8 | `ma_geometry__slope_long_5` | 0.00229 | 0.0012 |
| 9 | `ma_cross_context__pos_in_w2` | 0.00114 | 0.0224 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00098 | 0.0058 |
| 11 | `ma_geometry__upper_wick` | 0.00096 | 0.0000 |
| 12 | `ma_cross_context__range_m1_over_w1` | 0.00068 | 0.0013 |
| 13 | `ma_cross_context__di_minus` | 0.00058 | 0.0061 |
| 14 | `ma_geometry__slope_short_r2_10` | 0.00049 | 0.0088 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_5` | 3.32 ✅ |
| `ma_cross_context__pos_in_w2` | 3.31 ✅ |
| `ma_geometry__dist_min_20` | 2.93 ✅ |
| `ma_cross_context__dist_high_w2` | 2.62 ✅ |
| `ma_cross_context__di_minus` | 1.64 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.53 ✅ |
| `ma_geometry__upper_wick` | 1.46 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.45 ✅ |
| `ma_cross_context__vol_x_adx` | 1.37 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.34 ✅ |
| `ma_geometry__body_to_range` | 1.21 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.20 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.15 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01067, top_mi=0.0392, max_vif=3.32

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
