# Feature Lab: t3_eth_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__slope_short_r2_10` | 0.02604 | 0.0603 |
| 2 | `ma_cross_context__bars_since_high_w1` | 0.01564 | 0.0190 |
| 3 | `ma_geometry__bar_range` | 0.01369 | 0.0422 |
| 4 | `ma_cross_context__parkinson_20` | 0.01225 | 0.3619 |
| 5 | `ma_geometry__dist_z_50` | 0.01207 | 0.0304 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00928 | 0.0571 |
| 7 | `ma_geometry__dist_lag5` | 0.00719 | 0.0257 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00709 | 0.0039 |
| 9 | `ma_geometry_ext__ribbon_width` | 0.00585 | 0.0137 |
| 10 | `ma_cross_context__dist_low_w1` | 0.00556 | 0.0148 |
| 11 | `ma_cross_context__cusum_fill_neg_s` | 0.00270 | 0.0302 |
| 12 | `ma_geometry_ext__bars_to_cross_est` | 0.00243 | 0.0174 |
| 13 | `ma_geometry__slope_long_20` | 0.00241 | 0.0426 |
| 14 | `ma_cross_context__dist_low_w2` | 0.00221 | 0.0124 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 4.85 ✅ |
| `ma_geometry__dist_z_50` | 3.40 ✅ |
| `ma_geometry__dist_lag5` | 2.99 ✅ |
| `ma_cross_context__dist_low_w2` | 2.31 ✅ |
| `ma_cross_context__dist_low_w1` | 2.27 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.72 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.58 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.57 ✅ |
| `ma_cross_context__parkinson_20` | 1.45 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.43 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.18 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.16 ✅ |
| `ma_geometry__bar_range` | 1.11 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02604, top_mi=0.3619, max_vif=4.85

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
