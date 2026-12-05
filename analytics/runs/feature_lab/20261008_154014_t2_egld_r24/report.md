# Feature Lab: t2_egld_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__adx_14` | 0.01473 | 0.0230 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.00869 | 0.0076 |
| 3 | `ma_cross_context__cusum_fill_pos_s` | 0.00748 | 0.0590 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00718 | 0.0101 |
| 5 | `ma_geometry__dist_std_20` | 0.00666 | 0.0080 |
| 6 | `ma_geometry__slope_short_10` | 0.00603 | 0.0547 |
| 7 | `ma_cross_context__dist_low_w1` | 0.00492 | 0.0043 |
| 8 | `ma_geometry_ext__dist_curv_10` | 0.00465 | 0.0295 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00452 | 0.0130 |
| 10 | `ma_cross_context__pos_in_m1` | 0.00443 | 0.0127 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00428 | 0.0240 |
| 12 | `ma_cross_context__range_m1_over_w1` | 0.00412 | 0.0154 |
| 13 | `ma_cross_context__gap_low_w1_m1` | 0.00410 | 0.0191 |
| 14 | `ma_cross_context__adx_rank_200` | 0.00365 | 0.0160 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 5.66 ⚠️ |
| `ma_cross_context__gap_low_w1_m1` | 4.59 ✅ |
| `ma_cross_context__adx_14` | 3.75 ✅ |
| `ma_cross_context__adx_rank_200` | 2.87 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.84 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.68 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.57 ✅ |
| `ma_cross_context__dist_high_w2` | 2.47 ✅ |
| `ma_geometry__dist_std_20` | 2.35 ✅ |
| `ma_cross_context__dist_low_w1` | 2.21 ✅ |
| `ma_cross_context__adx_slope_5` | 1.66 ✅ |
| `ma_geometry__slope_short_10` | 1.57 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.50 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01473, top_mi=0.0590, max_vif=5.66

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
