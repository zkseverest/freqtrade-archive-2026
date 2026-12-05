# Feature Lab: pp_zec_khb_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_net_s` | 0.01733 | 0.0371 |
| 2 | `ma_cross_context__gap_high_w1_m1` | 0.01355 | 0.0351 |
| 3 | `ma_geometry__max_div_since_cross` | 0.01298 | 0.0415 |
| 4 | `ma_cross_context__adx_slope_5` | 0.01202 | 0.1036 |
| 5 | `ma_geometry__px_vs_long_pct` | 0.01109 | 0.0192 |
| 6 | `ma_cross_context__cusum_rate_96` | 0.00619 | 0.1198 |
| 7 | `ma_geometry__approach_gap` | 0.00599 | 0.0563 |
| 8 | `ma_cross_context__atr_change_10` | 0.00556 | 0.0352 |
| 9 | `ma_cross_context__bars_since_low_w1` | 0.00526 | 0.0664 |
| 10 | `ma_geometry__dist_min_20` | 0.00392 | 0.0000 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00387 | 0.0226 |
| 12 | `ma_cross_context__vol_rank_200` | 0.00347 | 0.0720 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00339 | 0.0443 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__px_vs_long_pct` | 2.75 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.38 ✅ |
| `ma_cross_context__vol_rank_200` | 2.37 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.36 ✅ |
| `ma_geometry__dist_min_20` | 2.14 ✅ |
| `ma_cross_context__cusum_net_s` | 1.65 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.56 ✅ |
| `ma_cross_context__atr_change_10` | 1.55 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.55 ✅ |
| `ma_geometry__approach_gap` | 1.54 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.53 ✅ |
| `ma_cross_context__adx_slope_5` | 1.46 ✅ |
| `ma_geometry__max_div_since_cross` | 1.44 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01733, top_mi=0.1198, max_vif=2.75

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

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_geometry_max_div_since_cross](plots/joint_ma_geometry_max_div_since_cross.png)
