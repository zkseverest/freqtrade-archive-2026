# Feature Lab: pp_dot_fa_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__bb_width_rank_200` | 0.01505 | 0.0046 |
| 2 | `ma_cross_context__di_minus` | 0.00795 | 0.0048 |
| 3 | `ma_geometry_ext__dist_reg_r2_10` | 0.00784 | 0.0069 |
| 4 | `ma_cross_context__adx_14` | 0.00709 | 0.0110 |
| 5 | `ma_cross_context__bars_since_low_w1` | 0.00549 | 0.0283 |
| 6 | `ma_geometry__upper_wick` | 0.00497 | 0.0015 |
| 7 | `ma_geometry__dist_lag3` | 0.00418 | 0.0000 |
| 8 | `ma_cross_context__di_agree_dir` | 0.00330 | 0.0103 |
| 9 | `ma_cross_context__dist_low_w1` | 0.00296 | 0.0036 |
| 10 | `ma_cross_context__parkinson_20` | 0.00234 | 0.0149 |
| 11 | `ma_cross_context__cusum_fill_neg_s` | 0.00226 | 0.0163 |
| 12 | `ma_geometry_ext__px_above_short_frac_20` | 0.00190 | 0.0119 |
| 13 | `ma_geometry__bar_above_long` | 0.00165 | 0.0016 |
| 14 | `ma_geometry__body` | 0.00163 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_above_long` | 3.83 ✅ |
| `ma_geometry__dist_lag3` | 3.21 ✅ |
| `ma_cross_context__bars_since_low_w1` | 2.04 ✅ |
| `ma_cross_context__di_minus` | 2.01 ✅ |
| `ma_geometry__body` | 1.92 ✅ |
| `ma_cross_context__dist_low_w1` | 1.80 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.78 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.59 ✅ |
| `ma_cross_context__adx_14` | 1.44 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.36 ✅ |
| `ma_cross_context__parkinson_20` | 1.34 ✅ |
| `ma_cross_context__di_agree_dir` | 1.31 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.20 ✅ |
| `ma_geometry__upper_wick` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01505, top_mi=0.0283, max_vif=3.83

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

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)
