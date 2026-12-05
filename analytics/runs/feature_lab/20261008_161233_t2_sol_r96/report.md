# Feature Lab: t2_sol_r96

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_w2` | 0.01501 | 0.0269 |
| 2 | `ma_cross_context__dist_low_w1` | 0.01184 | 0.0179 |
| 3 | `ma_geometry__body` | 0.01034 | 0.0250 |
| 4 | `ma_cross_context__pos_in_w2` | 0.00714 | 0.0017 |
| 5 | `ma_geometry__bar_range` | 0.00602 | 0.0109 |
| 6 | `ma_geometry__dist_pct_rank_200` | 0.00561 | 0.0259 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00550 | 0.0352 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00475 | 0.0043 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00472 | 0.0054 |
| 10 | `ma_geometry__n_cross_100` | 0.00431 | 0.0355 |
| 11 | `ma_cross_context__parkinson_20` | 0.00400 | 0.1501 |
| 12 | `ma_geometry_ext__curv_short_5` | 0.00380 | 0.0067 |
| 13 | `ma_geometry_ext__px_vs_mid` | 0.00338 | 0.0458 |
| 14 | `ma_cross_context__di_agree_dir` | 0.00267 | 0.0024 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 7.87 ⚠️ |
| `ma_cross_context__dist_low_w1` | 3.80 ✅ |
| `ma_cross_context__pos_in_w2` | 3.19 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.08 ✅ |
| `ma_geometry__body` | 2.97 ✅ |
| `ma_cross_context__dist_high_w2` | 2.75 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.22 ✅ |
| `ma_geometry__bar_range` | 1.19 ✅ |
| `ma_cross_context__adx_slope_5` | 1.18 ✅ |
| `ma_geometry__n_cross_100` | 1.18 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.11 ✅ |
| `ma_cross_context__parkinson_20` | 1.10 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |
| `ma_cross_context__di_agree_dir` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01501, top_mi=0.1501, max_vif=7.87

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
