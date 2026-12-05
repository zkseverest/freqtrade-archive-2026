# Feature Lab: t3_1inch_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.04243 | 0.0184 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.00882 | 0.0002 |
| 3 | `ma_geometry__bar_range` | 0.00847 | 0.0000 |
| 4 | `ma_geometry__slope_short_streak` | 0.00823 | 0.0000 |
| 5 | `ma_geometry_ext__dist_curv_10` | 0.00568 | 0.0286 |
| 6 | `ma_geometry_ext__curv_short_5` | 0.00523 | 0.0093 |
| 7 | `ma_geometry__dist_pct` | 0.00502 | 0.0007 |
| 8 | `ma_cross_context__dist_high_w2` | 0.00494 | 0.0081 |
| 9 | `ma_cross_context__adx_rank_200` | 0.00486 | 0.0221 |
| 10 | `ma_cross_context__cusum_flips_96` | 0.00287 | 0.0222 |
| 11 | `ma_geometry__body_to_range` | 0.00284 | 0.0000 |
| 12 | `ma_cross_context__rvol_ratio_10_50` | 0.00269 | 0.0121 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00254 | 0.0000 |
| 14 | `ma_cross_context__gap_low_w1_m1` | 0.00252 | 0.0034 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 4.25 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.82 ✅ |
| `ma_geometry__dist_pct` | 2.25 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.71 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.69 ✅ |
| `ma_geometry__slope_short_streak` | 1.64 ✅ |
| `ma_cross_context__dist_low_w2` | 1.54 ✅ |
| `ma_cross_context__dist_high_w2` | 1.50 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.44 ✅ |
| `ma_geometry__bar_range` | 1.34 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.24 ✅ |
| `ma_geometry__body_to_range` | 1.17 ✅ |
| `ma_cross_context__adx_rank_200` | 1.10 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04243, top_mi=0.0286, max_vif=4.25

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
