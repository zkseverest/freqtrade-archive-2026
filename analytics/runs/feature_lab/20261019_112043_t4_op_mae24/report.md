# Feature Lab: t4_op_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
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
| 1 | `ma_cross_context__dist_high_w2` | 0.02312 | 0.0527 |
| 2 | `ma_geometry__dist_std_20` | 0.02251 | 0.0000 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.01816 | 0.0257 |
| 4 | `ma_geometry__n_cross_100` | 0.01647 | 0.0648 |
| 5 | `ma_cross_context__atr_change_10` | 0.01422 | 0.0160 |
| 6 | `ma_cross_context__adx_fast_slow` | 0.01193 | 0.0426 |
| 7 | `ma_geometry__lower_wick` | 0.01128 | 0.0486 |
| 8 | `ma_cross_context__pos_in_w1` | 0.00858 | 0.0170 |
| 9 | `ma_cross_context__di_minus` | 0.00844 | 0.0414 |
| 10 | `ma_geometry__n_cross_50` | 0.00681 | 0.0063 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00662 | 0.0000 |
| 12 | `ma_cross_context__parkinson_20` | 0.00543 | 0.0244 |
| 13 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00521 | 0.0389 |
| 14 | `ma_geometry__body` | 0.00467 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 2.82 ✅ |
| `ma_geometry__n_cross_50` | 2.72 ✅ |
| `ma_geometry__n_cross_100` | 2.69 ✅ |
| `ma_cross_context__di_minus` | 2.33 ✅ |
| `ma_geometry__body` | 2.24 ✅ |
| `ma_geometry__dist_std_20` | 1.77 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.59 ✅ |
| `ma_cross_context__dist_high_w2` | 1.53 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.51 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.51 ✅ |
| `ma_cross_context__atr_change_10` | 1.51 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.41 ✅ |
| `ma_geometry__lower_wick` | 1.28 ✅ |
| `ma_cross_context__parkinson_20` | 1.24 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02312, top_mi=0.0648, max_vif=2.82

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

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
