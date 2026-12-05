# Feature Lab: pp_dot_fa_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__bb_width_rank_200` | 0.02651 | 0.0551 |
| 2 | `ma_cross_context__di_ratio` | 0.00775 | 0.0403 |
| 3 | `ma_cross_context__dist_low_w1` | 0.00696 | 0.0006 |
| 4 | `ma_cross_context__cusum_fill_neg_s` | 0.00461 | 0.0163 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.00411 | 0.0499 |
| 6 | `ma_geometry_ext__dist_reg_r2_10` | 0.00407 | 0.0323 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00403 | 0.0484 |
| 8 | `ma_geometry_ext__px_vs_xlong` | 0.00349 | 0.0191 |
| 9 | `ma_geometry__upper_wick` | 0.00328 | 0.0033 |
| 10 | `ma_geometry__body` | 0.00263 | 0.0128 |
| 11 | `ma_geometry_ext__px_above_short_frac_20` | 0.00163 | 0.0037 |
| 12 | `ma_cross_context__pos_in_w2` | 0.00149 | 0.0311 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00112 | 0.0291 |
| 14 | `ma_cross_context__range_m1_over_w1` | 0.00112 | 0.0297 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 7.93 ⚠️ |
| `ma_geometry__body` | 5.18 ⚠️ |
| `ma_cross_context__di_ratio` | 3.83 ✅ |
| `ma_geometry__close_pos_in_bar` | 3.47 ✅ |
| `ma_cross_context__pos_in_w2` | 2.40 ✅ |
| `ma_cross_context__dist_low_w1` | 2.12 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.45 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.44 ✅ |
| `ma_geometry__upper_wick` | 1.42 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.40 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.38 ✅ |
| `ma_cross_context__adx_slope_5` | 1.30 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.27 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02651, top_mi=0.0551, max_vif=7.93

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)
