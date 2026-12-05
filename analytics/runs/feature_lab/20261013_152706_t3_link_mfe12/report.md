# Feature Lab: t3_link_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_fill_neg_s` | 0.01884 | 0.0108 |
| 2 | `ma_geometry__body_to_range` | 0.01200 | 0.0000 |
| 3 | `ma_cross_context__dist_low_w2` | 0.01193 | 0.0229 |
| 4 | `ma_geometry__dist` | 0.00594 | 0.0365 |
| 5 | `ma_cross_context__dist_high_w1` | 0.00593 | 0.0042 |
| 6 | `ma_geometry_ext__ma_long_env_pos` | 0.00475 | 0.0417 |
| 7 | `ma_cross_context__cusum_flips_96` | 0.00471 | 0.0117 |
| 8 | `ma_geometry__approach_gap` | 0.00447 | 0.0000 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00401 | 0.0000 |
| 10 | `ma_cross_context__cusum_fill_pos_s` | 0.00392 | 0.0147 |
| 11 | `ma_cross_context__bars_since_low_w1` | 0.00390 | 0.0298 |
| 12 | `ma_cross_context__parkinson_20` | 0.00380 | 0.0045 |
| 13 | `ma_geometry__upper_wick` | 0.00333 | 0.0000 |
| 14 | `ma_cross_context__dist_low_m1` | 0.00331 | 0.0113 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 3.45 ✅ |
| `ma_geometry__dist` | 2.23 ✅ |
| `ma_cross_context__dist_low_w2` | 1.93 ✅ |
| `ma_cross_context__dist_high_w1` | 1.78 ✅ |
| `ma_cross_context__dist_low_m1` | 1.73 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.45 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.39 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.35 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.30 ✅ |
| `ma_geometry__upper_wick` | 1.25 ✅ |
| `ma_geometry__approach_gap` | 1.21 ✅ |
| `ma_geometry__body_to_range` | 1.20 ✅ |
| `ma_cross_context__parkinson_20` | 1.20 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01884, top_mi=0.0417, max_vif=3.45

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

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
