# Feature Lab: pp_iota_khb_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__atr_change_10` | 0.02112 | 0.0519 |
| 2 | `ma_geometry__dist_max_20` | 0.01949 | 0.0112 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.01443 | 0.0800 |
| 4 | `ma_geometry_ext__bars_since_px_cross_long` | 0.01359 | 0.0024 |
| 5 | `ma_cross_context__parkinson_20` | 0.01228 | 0.0236 |
| 6 | `ma_geometry_ext__dist_curv_10` | 0.01211 | 0.0809 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00990 | 0.0355 |
| 8 | `ma_geometry_ext__px_above_short_frac_20` | 0.00791 | 0.0368 |
| 9 | `ma_cross_context__dist_low_w2` | 0.00746 | 0.0628 |
| 10 | `ma_geometry_ext__px_vs_xlong` | 0.00665 | 0.0009 |
| 11 | `ma_geometry__max_div_since_cross` | 0.00636 | 0.0000 |
| 12 | `ma_cross_context__dist_low_w1` | 0.00561 | 0.1132 |
| 13 | `ma_geometry__slope_long_20` | 0.00554 | 0.0834 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 6.87 ⚠️ |
| `ma_geometry_ext__px_above_short_frac_20` | 4.95 ✅ |
| `ma_geometry__dist_max_20` | 4.65 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.40 ✅ |
| `ma_cross_context__dist_low_w2` | 3.25 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.23 ✅ |
| `ma_geometry__slope_long_20` | 2.34 ✅ |
| `ma_cross_context__atr_change_10` | 2.10 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.99 ✅ |
| `ma_cross_context__parkinson_20` | 1.49 ✅ |
| `ma_geometry__max_div_since_cross` | 1.47 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.42 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.41 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02112, top_mi=0.1132, max_vif=6.87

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
