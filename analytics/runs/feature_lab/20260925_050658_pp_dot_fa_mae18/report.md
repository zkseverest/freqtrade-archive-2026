# Feature Lab: pp_dot_fa_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01870 | 0.0058 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.01766 | 0.0478 |
| 3 | `ma_geometry_ext__px_vs_xlong` | 0.00945 | 0.0301 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00475 | 0.0352 |
| 5 | `ma_geometry_ext__bars_to_cross_est` | 0.00436 | 0.0063 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00401 | 0.0237 |
| 7 | `ma_cross_context__cusum_rate_96` | 0.00398 | 0.0384 |
| 8 | `ma_cross_context__di_ratio` | 0.00387 | 0.0091 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00281 | 0.0000 |
| 10 | `ma_geometry__body` | 0.00246 | 0.0050 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00232 | 0.0308 |
| 12 | `ma_cross_context__dist_low_w1` | 0.00199 | 0.0056 |
| 13 | `ma_cross_context__dist_low_w2` | 0.00171 | 0.0154 |
| 14 | `ma_geometry_ext__dist_reg_r2_10` | 0.00149 | 0.0053 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 6.72 ⚠️ |
| `ma_geometry__body` | 3.80 ✅ |
| `ma_cross_context__di_ratio` | 3.53 ✅ |
| `ma_cross_context__dist_low_w1` | 3.13 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.62 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.60 ✅ |
| `ma_cross_context__dist_low_w2` | 2.32 ✅ |
| `ma_cross_context__bb_width_20` | 2.09 ✅ |
| `ma_geometry__dist_pct_rank_200` | 2.07 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.77 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.48 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.28 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.24 ✅ |
| `ma_cross_context__adx_slope_5` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01870, top_mi=0.0478, max_vif=6.72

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_ext_px_vs_xlong](plots/joint_ma_geometry_ext_px_vs_xlong.png)
