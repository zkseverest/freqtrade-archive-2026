# Feature Lab: ma2h_ada_own

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 2.5, 'tp_mult': 6.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **87**
- After MI top-N: **60**
- After permutation importance: **27**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bars_since_high_w1` | 0.06506 | 0.0570 |
| 2 | `ma_cross_context__pos_in_w2` | 0.02064 | 0.0153 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.01574 | 0.0069 |
| 4 | `ma_geometry__slope_long_20` | 0.01243 | 0.0392 |
| 5 | `ma_geometry__dist_std_20` | 0.01155 | 0.0198 |
| 6 | `ma_cross_context__bb_width_20` | 0.01080 | 0.0501 |
| 7 | `ma_cross_context__range_w1` | 0.01057 | 0.0006 |
| 8 | `ma_geometry__bar_range` | 0.00789 | 0.0212 |
| 9 | `ma_geometry__body` | 0.00685 | 0.0660 |
| 10 | `ma_geometry__upper_wick` | 0.00565 | 0.0000 |
| 11 | `ma_cross_context__dist_high_m1` | 0.00555 | 0.0099 |
| 12 | `ma_geometry__px_vs_long_pct` | 0.00495 | 0.0501 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00406 | 0.0040 |
| 14 | `ma_cross_context__vol_rank_200` | 0.00376 | 0.0705 |
| 15 | `ma_cross_context__rvol_20` | 0.00296 | 0.0808 |
| 16 | `ma_cross_context__bars_since_low_w1` | 0.00265 | 0.0058 |
| 17 | `ma_cross_context__expansion_age` | 0.00252 | 0.0267 |
| 18 | `ma_geometry__n_cross_100` | 0.00189 | 0.0000 |
| 19 | `ma_cross_context__cusum_rate_96` | 0.00174 | 0.0411 |
| 20 | `ma_cross_context__squeeze_age` | 0.00174 | 0.0510 |
| 21 | `ma_geometry_ext__ribbon_order` | 0.00138 | 0.0382 |
| 22 | `ma_geometry__dist_min_20` | 0.00123 | 0.0635 |
| 23 | `ma_cross_context__bb_width_rank_200` | 0.00106 | 0.0224 |
| 24 | `ma_cross_context__break_w1_x_dir` | 0.00099 | 0.0426 |
| 25 | `ma_geometry_ext__px_above_short_frac_20` | 0.00088 | 0.0239 |
| 26 | `ma_cross_context__cusum_fill_neg_f` | 0.00034 | 0.0265 |
| 27 | `ma_cross_context__di_agree_dir` | 0.00000 | 0.0080 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 9.48 ⚠️ |
| `ma_cross_context__bb_width_20` | 8.90 ⚠️ |
| `ma_geometry_ext__px_above_short_frac_20` | 7.08 ⚠️ |
| `ma_cross_context__rvol_20` | 6.52 ⚠️ |
| `ma_geometry__px_vs_long_pct` | 6.31 ⚠️ |
| `ma_cross_context__pos_in_w2` | 5.42 ⚠️ |
| `ma_cross_context__bb_width_rank_200` | 5.07 ⚠️ |
| `ma_geometry__dist_std_20` | 3.88 ✅ |
| `ma_cross_context__vol_rank_200` | 2.84 ✅ |
| `ma_geometry__slope_long_20` | 2.53 ✅ |
| `ma_cross_context__bars_since_high_w1` | 2.33 ✅ |
| `ma_geometry__bar_range` | 2.33 ✅ |
| `ma_geometry__body` | 2.26 ✅ |
| `ma_cross_context__range_w1` | 2.23 ✅ |
| `ma_cross_context__expansion_age` | 2.12 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 2.07 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.89 ✅ |
| `ma_cross_context__break_w1_x_dir` | 1.88 ✅ |
| `ma_cross_context__dist_high_m1` | 1.82 ✅ |
| `ma_cross_context__squeeze_age` | 1.78 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.73 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.71 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.67 ✅ |
| `ma_geometry__upper_wick` | 1.66 ✅ |
| `ma_geometry__n_cross_100` | 1.31 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.29 ✅ |
| `ma_cross_context__di_agree_dir` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=27, top_perm=0.06506, top_mi=0.0808, max_vif=9.48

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)
