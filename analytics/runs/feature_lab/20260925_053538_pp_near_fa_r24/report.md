# Feature Lab: pp_near_fa_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__body_to_range` | 0.00884 | 0.0077 |
| 2 | `ma_geometry_ext__px_above_short_frac_20` | 0.00884 | 0.0426 |
| 3 | `ma_cross_context__dist_high_w1` | 0.00855 | 0.0197 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.00586 | 0.0445 |
| 5 | `ma_geometry__slope_long_20` | 0.00377 | 0.0059 |
| 6 | `ma_geometry_ext__px_above_long_frac_50` | 0.00371 | 0.0050 |
| 7 | `ma_geometry__slope_short_streak` | 0.00291 | 0.0080 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00281 | 0.0585 |
| 9 | `ma_cross_context__di_minus` | 0.00185 | 0.0074 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00183 | 0.0164 |
| 11 | `ma_cross_context__range_w1` | 0.00172 | 0.0223 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00052 | 0.0173 |
| 13 | `ma_cross_context__pos_in_m1` | 0.00046 | 0.0316 |
| 14 | `ma_cross_context__cusum_last_sign_s` | 0.00040 | 0.0306 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 6.54 ⚠️ |
| `ma_geometry__slope_long_20` | 4.06 ✅ |
| `ma_cross_context__range_w1` | 3.30 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.63 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 2.42 ✅ |
| `ma_cross_context__di_minus` | 2.00 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.80 ✅ |
| `ma_cross_context__pos_in_m1` | 1.71 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.64 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.60 ✅ |
| `ma_geometry__slope_short_streak` | 1.27 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.26 ✅ |
| `ma_geometry__body_to_range` | 1.03 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00884, top_mi=0.0585, max_vif=6.54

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)
