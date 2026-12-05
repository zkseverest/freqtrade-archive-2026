# Feature Lab: t4_op_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__bar_range` | 0.00980 | 0.0101 |
| 2 | `ma_geometry__upper_wick` | 0.00738 | 0.0000 |
| 3 | `ma_geometry_ext__short_vs_mid` | 0.00680 | 0.0179 |
| 4 | `ma_cross_context__di_minus` | 0.00451 | 0.0118 |
| 5 | `ma_geometry_ext__ribbon_width` | 0.00311 | 0.0211 |
| 6 | `ma_cross_context__cusum_rate_96` | 0.00309 | 0.1365 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00267 | 0.0878 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00255 | 0.0550 |
| 9 | `ma_cross_context__di_agree_dir` | 0.00254 | 0.0193 |
| 10 | `ma_cross_context__dist_low_w1` | 0.00224 | 0.0131 |
| 11 | `ma_geometry__n_cross_50` | 0.00204 | 0.0279 |
| 12 | `ma_cross_context__parkinson_20` | 0.00187 | 0.0936 |
| 13 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00173 | 0.0477 |
| 14 | `ma_geometry__dist_z_50` | 0.00150 | 0.0277 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 4.64 ✅ |
| `ma_geometry__dist_z_50` | 3.20 ✅ |
| `ma_cross_context__dist_low_w1` | 2.50 ✅ |
| `ma_cross_context__di_minus` | 2.45 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.94 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.62 ✅ |
| `ma_cross_context__parkinson_20` | 1.55 ✅ |
| `ma_geometry__n_cross_50` | 1.53 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.44 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.41 ✅ |
| `ma_geometry__bar_range` | 1.36 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.34 ✅ |
| `ma_geometry__upper_wick` | 1.19 ✅ |
| `ma_cross_context__di_agree_dir` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00980, top_mi=0.1365, max_vif=4.64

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

![joint_ma_geometry_ext_short_vs_mid](plots/joint_ma_geometry_ext_short_vs_mid.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
