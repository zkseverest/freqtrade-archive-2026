# Feature Lab: pp_near_fa_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__cusum_flips_96` | 0.01258 | 0.0217 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01178 | 0.0373 |
| 3 | `ma_geometry__upper_wick` | 0.00736 | 0.0013 |
| 4 | `ma_cross_context__pos_in_m1` | 0.00674 | 0.0055 |
| 5 | `ma_cross_context__cusum_rate_96` | 0.00634 | 0.0029 |
| 6 | `ma_cross_context__bb_pos_20` | 0.00535 | 0.0054 |
| 7 | `ma_cross_context__range_w1` | 0.00507 | 0.0011 |
| 8 | `ma_cross_context__dist_high_m1` | 0.00400 | 0.0103 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00368 | 0.0054 |
| 10 | `ma_geometry_ext__dist_curv_10` | 0.00346 | 0.0033 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00335 | 0.0164 |
| 12 | `ma_cross_context__cusum_fill_neg_f` | 0.00311 | 0.0171 |
| 13 | `ma_geometry__dist_z_50` | 0.00308 | 0.0000 |
| 14 | `ma_cross_context__cusum_fill_neg_s` | 0.00242 | 0.0087 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 9.66 ⚠️ |
| `ma_cross_context__dist_high_m1` | 5.23 ⚠️ |
| `ma_cross_context__gap_low_w1_m1` | 2.69 ✅ |
| `ma_cross_context__bb_pos_20` | 2.50 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.36 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.08 ✅ |
| `ma_geometry__dist_z_50` | 2.06 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.99 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.85 ✅ |
| `ma_cross_context__vol_rank_200` | 1.71 ✅ |
| `ma_cross_context__range_w1` | 1.35 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.24 ✅ |
| `ma_geometry__upper_wick` | 1.04 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01258, top_mi=0.0373, max_vif=9.66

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

![joint_ma_cross_context_cusum_flips_96](plots/joint_ma_cross_context_cusum_flips_96.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
