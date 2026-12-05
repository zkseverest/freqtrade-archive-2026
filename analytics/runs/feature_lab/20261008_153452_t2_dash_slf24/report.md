# Feature Lab: t2_dash_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_fill_neg_f` | 0.03178 | 0.0216 |
| 2 | `ma_geometry__body` | 0.00908 | 0.0000 |
| 3 | `ma_cross_context__adx_slope_5` | 0.00890 | 0.0015 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.00754 | 0.0000 |
| 5 | `ma_geometry__dist_min_20` | 0.00565 | 0.0000 |
| 6 | `ma_cross_context__pos_in_m1` | 0.00506 | 0.0085 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00416 | 0.0000 |
| 8 | `ma_geometry__approach_gap` | 0.00400 | 0.0000 |
| 9 | `ma_cross_context__di_ratio` | 0.00382 | 0.0051 |
| 10 | `ma_geometry__upper_wick` | 0.00372 | 0.0229 |
| 11 | `ma_geometry__efficiency_20` | 0.00358 | 0.0089 |
| 12 | `ma_cross_context__cusum_align_f_s` | 0.00353 | 0.0441 |
| 13 | `ma_geometry__bar_range` | 0.00308 | 0.0098 |
| 14 | `ma_cross_context__cusum_net_f` | 0.00218 | 0.0130 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_fill_neg_f` | 4.67 ✅ |
| `ma_cross_context__cusum_net_f` | 4.40 ✅ |
| `ma_cross_context__di_ratio` | 2.12 ✅ |
| `ma_geometry__body` | 1.86 ✅ |
| `ma_geometry__dist_min_20` | 1.69 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.53 ✅ |
| `ma_cross_context__adx_slope_5` | 1.52 ✅ |
| `ma_geometry__bar_range` | 1.50 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.28 ✅ |
| `ma_geometry__approach_gap` | 1.27 ✅ |
| `ma_cross_context__pos_in_m1` | 1.24 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.22 ✅ |
| `ma_geometry__upper_wick` | 1.22 ✅ |
| `ma_geometry__efficiency_20` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03178, top_mi=0.0441, max_vif=4.67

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_cusum_fill_neg_f](plots/joint_ma_cross_context_cusum_fill_neg_f.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
