# Feature Lab: t4_op_fe48

**Target:** `ma_cross_path` {'horizon': 48, 'mode': 'fwd_eff', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **12**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_minus` | 0.02875 | 0.0361 |
| 2 | `ma_geometry__dist_min_20` | 0.02804 | 0.0589 |
| 3 | `ma_geometry__approach_gap` | 0.01870 | 0.0000 |
| 4 | `ma_cross_context__di_plus` | 0.01378 | 0.0000 |
| 5 | `ma_cross_context__pos_in_w1` | 0.01197 | 0.0279 |
| 6 | `ma_cross_context__atr_ratio_7_28` | 0.01149 | 0.0393 |
| 7 | `ma_geometry__dist_max_20` | 0.00888 | 0.0247 |
| 8 | `ma_cross_context__dist_low_w1` | 0.00871 | 0.0328 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00844 | 0.0358 |
| 10 | `ma_geometry_ext__px_above_short_frac_20` | 0.00766 | 0.0745 |
| 11 | `ma_cross_context__bars_since_low_w1` | 0.00750 | 0.0131 |
| 12 | `ma_geometry__lower_wick` | 0.00514 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 5.41 ⚠️ |
| `ma_cross_context__dist_low_w1` | 5.18 ⚠️ |
| `ma_geometry__dist_min_20` | 3.62 ✅ |
| `ma_cross_context__di_plus` | 2.86 ✅ |
| `ma_cross_context__di_minus` | 2.69 ✅ |
| `ma_geometry__dist_max_20` | 2.43 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.92 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.67 ✅ |
| `ma_geometry__lower_wick` | 1.35 ✅ |
| `ma_geometry__approach_gap` | 1.28 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.26 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=12, top_perm=0.02875, top_mi=0.0745, max_vif=5.41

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

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)

![joint_ma_geometry_dist_min_20](plots/joint_ma_geometry_dist_min_20.png)
