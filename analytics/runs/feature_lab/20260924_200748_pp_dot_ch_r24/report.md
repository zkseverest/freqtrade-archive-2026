# Feature Lab: pp_dot_ch_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__adx_slope_5` | 0.03332 | 0.0223 |
| 2 | `ma_geometry__body_to_range` | 0.00823 | 0.0436 |
| 3 | `ma_geometry__body` | 0.00749 | 0.0000 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.00739 | 0.0000 |
| 5 | `ma_geometry_ext__bars_to_cross_est` | 0.00709 | 0.0241 |
| 6 | `ma_cross_context__dist_low_w2` | 0.00701 | 0.0222 |
| 7 | `ma_cross_context__cusum_align_f_s` | 0.00645 | 0.0251 |
| 8 | `ma_cross_context__dist_low_m1` | 0.00603 | 0.0093 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00460 | 0.0146 |
| 10 | `ma_geometry__dist_min_20` | 0.00457 | 0.0000 |
| 11 | `ma_geometry_ext__dist_reg_r2_10` | 0.00453 | 0.0395 |
| 12 | `ma_cross_context__range_m1_over_w1` | 0.00430 | 0.0248 |
| 13 | `ma_geometry__dist_acc` | 0.00342 | 0.0179 |
| 14 | `ma_cross_context__pos_in_w2` | 0.00323 | 0.0092 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 2.81 ✅ |
| `ma_cross_context__dist_low_w2` | 2.75 ✅ |
| `ma_geometry__body` | 2.68 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 2.47 ✅ |
| `ma_geometry__slope_short_r2_10` | 2.40 ✅ |
| `ma_geometry__dist_acc` | 2.38 ✅ |
| `ma_cross_context__dist_low_m1` | 2.05 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.54 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.41 ✅ |
| `ma_geometry__dist_min_20` | 1.41 ✅ |
| `ma_cross_context__adx_slope_5` | 1.23 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.18 ✅ |
| `ma_geometry__body_to_range` | 1.05 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03332, top_mi=0.0436, max_vif=2.81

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

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
