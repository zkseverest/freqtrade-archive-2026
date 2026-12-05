# Feature Lab: t3_eth_r72

**Target:** `ma_cross_outcome` {'horizon': 72, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'wma'}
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
| 1 | `ma_cross_context__bars_since_high_w1` | 0.02170 | 0.0362 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.02102 | 0.0677 |
| 3 | `ma_geometry__bar_range` | 0.01046 | 0.0067 |
| 4 | `ma_geometry_ext__curv_short_5` | 0.00721 | 0.0219 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00624 | 0.0200 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00527 | 0.0866 |
| 7 | `ma_geometry__slope_long_20` | 0.00513 | 0.0231 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00427 | 0.0016 |
| 9 | `ma_geometry__prev_state_len` | 0.00417 | 0.0228 |
| 10 | `ma_cross_context__parkinson_20` | 0.00363 | 0.4669 |
| 11 | `ma_geometry_ext__slope_rank_short_100` | 0.00338 | 0.0218 |
| 12 | `ma_geometry__dist_z_50` | 0.00288 | 0.0342 |
| 13 | `ma_cross_context__atr_ratio_7_28` | 0.00263 | 0.0098 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00159 | 0.0129 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 5.85 ⚠️ |
| `ma_geometry_ext__curv_short_5` | 3.85 ✅ |
| `ma_geometry__slope_long_20` | 3.55 ✅ |
| `ma_geometry__dist_z_50` | 2.92 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.72 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.71 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.61 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.50 ✅ |
| `ma_cross_context__parkinson_20` | 1.47 ✅ |
| `ma_geometry__prev_state_len` | 1.41 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.36 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.35 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.29 ✅ |
| `ma_geometry__bar_range` | 1.26 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02170, top_mi=0.4669, max_vif=5.85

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
