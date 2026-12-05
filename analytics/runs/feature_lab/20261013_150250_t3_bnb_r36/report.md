# Feature Lab: t3_bnb_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__bar_range` | 0.02123 | 0.0179 |
| 2 | `ma_geometry__lower_wick` | 0.00891 | 0.0098 |
| 3 | `ma_geometry__slope_short_streak` | 0.00714 | 0.0318 |
| 4 | `ma_geometry__dist_z_50` | 0.00588 | 0.0324 |
| 5 | `ma_cross_context__di_plus` | 0.00577 | 0.0577 |
| 6 | `ma_cross_context__range_m1_over_w1` | 0.00543 | 0.0543 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.00523 | 0.0518 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00212 | 0.0414 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00181 | 0.0487 |
| 10 | `ma_cross_context__atr_change_10` | 0.00168 | 0.0496 |
| 11 | `ma_cross_context__cusum_rate_96` | 0.00163 | 0.0632 |
| 12 | `ma_geometry_ext__px_above_short_frac_20` | 0.00129 | 0.0128 |
| 13 | `ma_cross_context__bb_width_20` | 0.00119 | 0.3869 |
| 14 | `ma_geometry__n_cross_50` | 0.00105 | 0.0154 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_bars_since_s` | 2.40 ✅ |
| `ma_geometry__dist_z_50` | 2.04 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 2.01 ✅ |
| `ma_cross_context__di_plus` | 1.97 ✅ |
| `ma_geometry__slope_short_streak` | 1.80 ✅ |
| `ma_geometry__bar_range` | 1.64 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.58 ✅ |
| `ma_geometry__lower_wick` | 1.51 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.46 ✅ |
| `ma_cross_context__bb_width_20` | 1.39 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.28 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.21 ✅ |
| `ma_cross_context__atr_change_10` | 1.20 ✅ |
| `ma_geometry__n_cross_50` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02123, top_mi=0.3869, max_vif=2.40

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_slope_short_streak](plots/joint_ma_geometry_slope_short_streak.png)
