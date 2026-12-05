# Feature Lab: pp_near_ch_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__body_to_range` | 0.03529 | 0.0000 |
| 2 | `ma_cross_context__di_ratio` | 0.03176 | 0.0176 |
| 3 | `ma_geometry__dist_pct` | 0.02427 | 0.0116 |
| 4 | `ma_geometry__bar_range` | 0.01614 | 0.0000 |
| 5 | `ma_cross_context__dist_low_m1` | 0.01301 | 0.0217 |
| 6 | `ma_cross_context__cusum_align_f_s` | 0.01096 | 0.0308 |
| 7 | `ma_cross_context__vol_x_adx` | 0.01083 | 0.0061 |
| 8 | `ma_geometry_ext__slope_rank_short_100` | 0.01047 | 0.0002 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00783 | 0.0458 |
| 10 | `ma_geometry_ext__curv_short_5` | 0.00742 | 0.0185 |
| 11 | `ma_cross_context__atr_ratio_7_28` | 0.00722 | 0.0101 |
| 12 | `ma_geometry_ext__dist_curv_10` | 0.00666 | 0.0006 |
| 13 | `ma_cross_context__di_plus` | 0.00666 | 0.0059 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00615 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 7.49 ⚠️ |
| `ma_cross_context__di_plus` | 4.96 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 4.88 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.97 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.33 ✅ |
| `ma_geometry__dist_pct` | 2.75 ✅ |
| `ma_geometry__bar_range` | 1.66 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.60 ✅ |
| `ma_cross_context__vol_x_adx` | 1.41 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.37 ✅ |
| `ma_cross_context__dist_low_m1` | 1.34 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.18 ✅ |
| `ma_geometry__body_to_range` | 1.16 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03529, top_mi=0.0458, max_vif=7.49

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

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_dist_pct](plots/joint_ma_geometry_dist_pct.png)
