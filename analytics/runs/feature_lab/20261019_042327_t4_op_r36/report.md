# Feature Lab: t4_op_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.01987 | 0.0000 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.01719 | 0.0168 |
| 3 | `ma_cross_context__di_agree_dir` | 0.01408 | 0.0248 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.00771 | 0.0273 |
| 5 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00541 | 0.0454 |
| 6 | `ma_cross_context__cusum_rate_96` | 0.00489 | 0.1150 |
| 7 | `ma_geometry_ext__slope_short_std_20` | 0.00457 | 0.0287 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00401 | 0.0447 |
| 9 | `ma_cross_context__di_minus` | 0.00335 | 0.0296 |
| 10 | `ma_cross_context__gap_high_w1_m1` | 0.00328 | 0.0364 |
| 11 | `ma_cross_context__range_w1` | 0.00236 | 0.0296 |
| 12 | `ma_geometry__dist_max_20` | 0.00229 | 0.0614 |
| 13 | `ma_geometry_ext__mid_vs_long` | 0.00093 | 0.0197 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__mid_vs_long` | 6.76 ⚠️ |
| `ma_geometry__dist_max_20` | 5.73 ⚠️ |
| `ma_cross_context__gap_high_w1_m1` | 3.13 ✅ |
| `ma_cross_context__pos_in_m1` | 2.87 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.35 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.18 ✅ |
| `ma_cross_context__range_w1` | 1.85 ✅ |
| `ma_cross_context__di_minus` | 1.70 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.51 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.48 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.33 ✅ |
| `ma_geometry__upper_wick` | 1.13 ✅ |
| `ma_cross_context__di_agree_dir` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01987, top_mi=0.1150, max_vif=6.76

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

![joint_ma_cross_context_di_agree_dir](plots/joint_ma_cross_context_di_agree_dir.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
