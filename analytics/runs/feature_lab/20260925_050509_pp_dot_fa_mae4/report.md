# Feature Lab: pp_dot_fa_mae4

**Target:** `ma_cross_quality` {'horizon': 4, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__dist_high_w2` | 0.03480 | 0.0312 |
| 2 | `ma_cross_context__di_ratio` | 0.01696 | 0.0203 |
| 3 | `ma_cross_context__dist_low_w1` | 0.01114 | 0.0236 |
| 4 | `ma_geometry_ext__xlong_slope_20` | 0.00906 | 0.0090 |
| 5 | `ma_cross_context__pos_in_w1` | 0.00730 | 0.0179 |
| 6 | `ma_cross_context__di_agree_dir` | 0.00534 | 0.0049 |
| 7 | `ma_geometry__upper_wick` | 0.00521 | 0.0184 |
| 8 | `ma_geometry__body_to_range` | 0.00443 | 0.0021 |
| 9 | `ma_geometry__lower_wick` | 0.00442 | 0.0062 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00418 | 0.0090 |
| 11 | `ma_geometry__slope_long_20` | 0.00376 | 0.0496 |
| 12 | `ma_cross_context__cusum_align_f_s` | 0.00376 | 0.0126 |
| 13 | `ma_geometry__dist_lag3` | 0.00358 | 0.0000 |
| 14 | `ma_geometry__body` | 0.00353 | 0.0264 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 8.75 ⚠️ |
| `ma_geometry__slope_long_20` | 7.56 ⚠️ |
| `ma_cross_context__pos_in_w1` | 5.97 ⚠️ |
| `ma_cross_context__di_ratio` | 3.48 ✅ |
| `ma_geometry__body` | 2.65 ✅ |
| `ma_cross_context__dist_low_w1` | 2.48 ✅ |
| `ma_cross_context__dist_high_w2` | 2.48 ✅ |
| `ma_geometry__dist_lag3` | 1.79 ✅ |
| `ma_geometry__body_to_range` | 1.64 ✅ |
| `ma_geometry__lower_wick` | 1.49 ✅ |
| `ma_geometry__upper_wick` | 1.39 ✅ |
| `ma_cross_context__di_agree_dir` | 1.21 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.09 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03480, top_mi=0.0496, max_vif=8.75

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)
