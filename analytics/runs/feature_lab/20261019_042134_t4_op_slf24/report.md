# Feature Lab: t4_op_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02097 | 0.0122 |
| 2 | `ma_cross_context__dist_high_w2` | 0.01528 | 0.0277 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.01450 | 0.0000 |
| 4 | `ma_cross_context__cusum_rate_96` | 0.01008 | 0.0040 |
| 5 | `ma_geometry__slope_long_10` | 0.00945 | 0.0000 |
| 6 | `ma_geometry_ext__mid_vs_long` | 0.00817 | 0.0272 |
| 7 | `ma_geometry__dist_std_20` | 0.00518 | 0.0014 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00514 | 0.0178 |
| 9 | `ma_geometry_ext__px_above_short_frac_20` | 0.00404 | 0.0536 |
| 10 | `ma_cross_context__pos_in_w2` | 0.00351 | 0.0083 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00299 | 0.0000 |
| 12 | `ma_geometry__body_to_range` | 0.00244 | 0.0023 |
| 13 | `ma_geometry__body` | 0.00118 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 3.80 ✅ |
| `ma_cross_context__pos_in_w2` | 3.33 ✅ |
| `ma_cross_context__dist_high_w2` | 2.81 ✅ |
| `ma_geometry__body` | 2.61 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 2.11 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.73 ✅ |
| `ma_geometry__slope_long_10` | 1.58 ✅ |
| `ma_geometry__dist_std_20` | 1.45 ✅ |
| `ma_cross_context__parkinson_20` | 1.42 ✅ |
| `ma_cross_context__vol_x_adx` | 1.35 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.35 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_geometry__body_to_range` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02097, top_mi=0.0536, max_vif=3.80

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
